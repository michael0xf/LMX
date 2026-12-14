# Matrices and linear systems — 1

Matrices and linear systems — the cglm library.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math.linear`.

Matrix dimensions are explicit. In cglm names, `matCxR` means C columns and R rows; `mat4` is a 4 × 4 matrix. Matrix multiplication respects the inner dimension and factor order; transposition exchanges rows and columns.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lm2) · [Example](../../docs/core_catalog/bindings/help/extras_cglm.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8826) | Vectors, matrices, quaternions and graphics transforms. |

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

- [`math.linear\mat2_copy`](../../docs/core_catalog/bindings/math.lm2#L12085)

  Copy mat2 (mat) to mat2 (dest).

  **Call shape [`glm_mat2_copy`](../../docs/core_catalog/bindings/math.lm2#L12085):**

  ```lm2
  math.linear\cglm\mat2_copy(input_mat input_dest)
  ```

  **Implementation in header:** [mat2.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-82) · [LMX adapter: math.lm2:12061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12061)

  Source: [mat2.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-74) · [LMX adapter: math.lm2:12061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12061) · [mat2.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-82) · [LMX adapter: math.lm2:12061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12061)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6f3ba3187ad62da8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat2_det`](../../docs/core_catalog/bindings/math.lm2#L12014)

  Returns mat2 determinant.

  **Result:** [out] mat2 determinant (float)

  **Call shape [`glm_mat2_det`](../../docs/core_catalog/bindings/math.lm2#L12014):**

  ```lm2
  math.linear\cglm\mat2_det(input_m)
  ```

  <a id="worked-capi_fc312f325503e453"></a>
  **LMX example · `glm_mat2_det`**

  Measure how far the result of `mat2_det` lies from `reference`.

  ```lm2
  float: observed := math.linear\cglm\mat2_det(m), difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **Implementation in header:** [mat2.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-321) · [LMX adapter: math.lm2:11997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11997)

  Source: [mat2.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-312) · [LMX adapter: math.lm2:11997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11997) · [mat2.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-321) · [LMX adapter: math.lm2:11997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11997)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fc312f325503e453).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat2_identity`](../../docs/core_catalog/bindings/math.lm2#L12045)

  Copy a mat2 identity to mat2 (m), or makes mat2 (m) an identity.

  **Upstream example:**

  ```c
  glm_mat2_copy(GLM_MAT2_IDENTITY, mat); // C only

  // or
  mat2 mat = GLM_MAT2_IDENTITY_INIT;
  ```

  **Call shape [`glm_mat2_identity`](../../docs/core_catalog/bindings/math.lm2#L12045):**

  ```lm2
  math.linear\cglm\mat2_identity(input_m)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The same thing may be achieved with either of bellow methods,
  but it is more easy to do that with this func especially for members
  e.g. glm_mat2_identity(aStruct->aMatrix);

  </details>

  **Implementation in header:** [mat2.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-104) · [LMX adapter: math.lm2:12025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12025)

  Source: [mat2.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-86) · [LMX adapter: math.lm2:12025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12025) · [mat2.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-104) · [LMX adapter: math.lm2:12025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12025)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9c3f3e38929f839a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat2_identity_array`](../../docs/core_catalog/bindings/math.lm2#L15969)

  Given an array of mat2’s (mats) make each matrix an identity matrix.

  **Call shape [`glm_mat2_identity_array`](../../docs/core_catalog/bindings/math.lm2#L15969):**

  ```lm2
  math.linear\cglm\mat2_identity_array(input_mats input_count)
  ```

  **Implementation in header:** [mat2.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-117) · [LMX adapter: math.lm2:15956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15956)

  Source: [mat2.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-109) · [LMX adapter: math.lm2:15956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15956) · [mat2.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-117) · [LMX adapter: math.lm2:15956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15956)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b2324c107c4a6d6c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat2_inv`](../../docs/core_catalog/bindings/math.lm2#L12092)

  Inverse mat2 (mat) and store in mat2 (dest).

  **Call shape [`glm_mat2_inv`](../../docs/core_catalog/bindings/math.lm2#L12092):**

  ```lm2
  math.linear\cglm\mat2_inv(input_mat input_dest)
  ```

  **Implementation in header:** [mat2.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-255) · [LMX adapter: math.lm2:12061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12061)

  Source: [mat2.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-247) · [LMX adapter: math.lm2:12061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12061) · [mat2.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-255) · [LMX adapter: math.lm2:12061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12061)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dddcf16b32c43759).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat2_make`](../../docs/core_catalog/bindings/math.lm2#L13394)

  Create mat2 (dest) from pointer (src).

  **Call shape [`glm_mat2_make`](../../docs/core_catalog/bindings/math.lm2#L13394):**

  ```lm2
  math.linear\cglm\mat2_make(input_src input_dest)
  ```

  **Implementation in header:** [mat2.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-67) · [LMX adapter: math.lm2:13381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13381)

  Source: [mat2.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-59) · [LMX adapter: math.lm2:13381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13381) · [mat2.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-67) · [LMX adapter: math.lm2:13381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f99e2c1c4d89a026).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat2_mul`](../../docs/core_catalog/bindings/math.lm2#L11993)

  Multiply mat2 (m1) by mat2 (m2) and store in mat2 (dest).

  **Upstream example:**

  ```c
  mat2 m = GLM_MAT2_IDENTITY_INIT;
  glm_mat2_mul(m, m, m);
  ```

  **Call shape [`glm_mat2_mul`](../../docs/core_catalog/bindings/math.lm2#L11993):**

  ```lm2
  math.linear\cglm\mat2_mul(input_m1 input_m2 input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  m1, m2 and dest matrices can be same matrix, it is possible to write this:

  </details>

  **Implementation in header:** [mat2.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-154) · [LMX adapter: math.lm2:11979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11979)

  Source: [mat2.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-138) · [LMX adapter: math.lm2:11979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11979) · [mat2.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-154) · [LMX adapter: math.lm2:11979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11979)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4a8802fe7ec36935).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat2_mulv`](../../docs/core_catalog/bindings/math.lm2#L15989)

  Multiply mat2 (m) by vec2 (v) and store in vec2 (dest).

  **Call shape [`glm_mat2_mulv`](../../docs/core_catalog/bindings/math.lm2#L15989):**

  ```lm2
  math.linear\cglm\mat2_mulv(input_m input_v input_dest)
  ```

  **Implementation in header:** [mat2.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-183) · [LMX adapter: math.lm2:15974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15974)

  Source: [mat2.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-174) · [LMX adapter: math.lm2:15974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15974) · [mat2.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-183) · [LMX adapter: math.lm2:15974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15974)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_58911dee7d4762f3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat2_print`](../../docs/core_catalog/bindings/math.lm2#L15894)

  **Call shape [`glm_mat2_print`](../../docs/core_catalog/bindings/math.lm2#L15894):**

  ```lm2
  math.linear\cglm\mat2_print(input_matrix input_ostream)
  ```

  **Implementation in header:** [io.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-205) · [LMX adapter: math.lm2:15888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15888)

  Source: [io.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-205) · [LMX adapter: math.lm2:15888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15888) · [io.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-205) · [LMX adapter: math.lm2:15888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15888)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c614710fd9d2732c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat2_rmc`](../../docs/core_catalog/bindings/math.lm2#L20289)

  Helper for R (row vector) * M (matrix) * C (column vector)

  **Result:** [out] Scalar value (float, 1x1)

  **Call shape [`glm_mat2_rmc`](../../docs/core_catalog/bindings/math.lm2#L20289):**

  ```lm2
  math.linear\cglm\mat2_rmc(input_r input_m input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  rmc stands for Row * Matrix * Column

  the result is scalar because M * C = ResC (1x2, column vector),
  then if you take the dot_product(R (2x1), ResC (1x2)) = scalar value.

  </details>

  **Implementation in header:** [mat2.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-357) · [LMX adapter: math.lm2:20271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20271)

  Source: [mat2.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-341) · [LMX adapter: math.lm2:20271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20271) · [mat2.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-357) · [LMX adapter: math.lm2:20271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20271)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_634e72baf195f76a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat2_scale`](../../docs/core_catalog/bindings/math.lm2#L15912)

  Multiply mat2 (m) by scalar constant (s).

  **Call shape [`glm_mat2_scale`](../../docs/core_catalog/bindings/math.lm2#L15912):**

  ```lm2
  math.linear\cglm\mat2_scale(input_m input_s)
  ```

  **Implementation in header:** [mat2.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-231) · [LMX adapter: math.lm2:15899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15899)

  Source: [mat2.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-223) · [LMX adapter: math.lm2:15899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15899) · [mat2.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-231) · [LMX adapter: math.lm2:15899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15899)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_91ebbcd728aceeef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat2_swap_col`](../../docs/core_catalog/bindings/math.lm2#L15932)

  Swap two columns in mat2 (mat) and store in same matrix.

  **Call shape [`glm_mat2_swap_col`](../../docs/core_catalog/bindings/math.lm2#L15932):**

  ```lm2
  math.linear\cglm\mat2_swap_col(input_mat input_col1 input_col2)
  ```

  **Implementation in header:** [mat2.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-277) · [LMX adapter: math.lm2:15917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15917)

  Source: [mat2.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-268) · [LMX adapter: math.lm2:15917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15917) · [mat2.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-277) · [LMX adapter: math.lm2:15917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15917)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_50e23d03ca4ba551).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat2_swap_row`](../../docs/core_catalog/bindings/math.lm2#L15951)

  Swap two rows in mat2 (mat) and store in same matrix.

  **Call shape [`glm_mat2_swap_row`](../../docs/core_catalog/bindings/math.lm2#L15951):**

  ```lm2
  math.linear\cglm\mat2_swap_row(input_mat input_row1 input_row2)
  ```

  **Implementation in header:** [mat2.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-299) · [LMX adapter: math.lm2:15936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15936)

  Source: [mat2.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-290) · [LMX adapter: math.lm2:15936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15936) · [mat2.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-299) · [LMX adapter: math.lm2:15936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15936)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a9f63c908e34a042).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat2_trace`](../../docs/core_catalog/bindings/math.lm2#L12021)

  Returns trace of matrix. Which is:

  **Result:** [out] mat2 trace (float)

  **Call shape [`glm_mat2_trace`](../../docs/core_catalog/bindings/math.lm2#L12021):**

  ```lm2
  math.linear\cglm\mat2_trace(input_m)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The sum of the elements on the main diagonal from
  upper left corner to the bottom right corner.

  </details>

  **Implementation in header:** [mat2.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-337) · [LMX adapter: math.lm2:11997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11997)

  Source: [mat2.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-325) · [LMX adapter: math.lm2:11997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11997) · [mat2.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-337) · [LMX adapter: math.lm2:11997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11997)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_93825e947b21246f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat2_transpose`](../../docs/core_catalog/bindings/math.lm2#L12051)

  Transpose mat2 (m) and store result in the same matrix.

  **Call shape [`glm_mat2_transpose`](../../docs/core_catalog/bindings/math.lm2#L12051):**

  ```lm2
  math.linear\cglm\mat2_transpose(input_m)
  ```

  **Implementation in header:** [mat2.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-216) · [LMX adapter: math.lm2:12025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12025)

  Source: [mat2.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-209) · [LMX adapter: math.lm2:12025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12025) · [mat2.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-216) · [LMX adapter: math.lm2:12025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12025)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_417a4aa4f556ebce).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat2_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L12099)

  Transpose mat2 (mat) and store in mat2 (dest).

  **Call shape [`glm_mat2_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L12099):**

  ```lm2
  math.linear\cglm\mat2_transpose_to(input_mat input_dest)
  ```

  **Implementation in header:** [mat2.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-196) · [LMX adapter: math.lm2:12061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12061)

  Source: [mat2.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-188) · [LMX adapter: math.lm2:12061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12061) · [mat2.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-196) · [LMX adapter: math.lm2:12061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12061)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6da6653c48598bc3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat2_zero`](../../docs/core_catalog/bindings/math.lm2#L12057)

  Zero out the mat2 (m).

  **Call shape [`glm_mat2_zero`](../../docs/core_catalog/bindings/math.lm2#L12057):**

  ```lm2
  math.linear\cglm\mat2_zero(input_m)
  ```

  **Implementation in header:** [mat2.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-133) · [LMX adapter: math.lm2:12025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12025)

  Source: [mat2.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-126) · [LMX adapter: math.lm2:12025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12025) · [mat2.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-133) · [LMX adapter: math.lm2:12025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12025)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e4f19bf58330250b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat2_copy`](../../docs/core_catalog/bindings/math.lm2#L12066)

  **Call shape [`glmc_mat2_copy`](../../docs/core_catalog/bindings/math.lm2#L12066):**

  ```lm2
  math.linear\cglm\glmc_mat2_copy(input_mat input_dest)
  ```

  **C implementation:** [mat2.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-19)

  Source: [mat2.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=en#line-22) · [LMX adapter: math.lm2:12061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12061) · [mat2.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b7bd561aa40736ac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat2_det`](../../docs/core_catalog/bindings/math.lm2#L12002)

  **Call shape [`glmc_mat2_det`](../../docs/core_catalog/bindings/math.lm2#L12002):**

  ```lm2
  math.linear\cglm\glmc_mat2_det(input_m)
  ```

  **C implementation:** [mat2.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-91)

  Source: [mat2.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=en#line-74) · [LMX adapter: math.lm2:11997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11997) · [mat2.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-91)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_af4afefffc387157).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat2_identity`](../../docs/core_catalog/bindings/math.lm2#L12029)

  **Call shape [`glmc_mat2_identity`](../../docs/core_catalog/bindings/math.lm2#L12029):**

  ```lm2
  math.linear\cglm\glmc_mat2_identity(input_m)
  ```

  **C implementation:** [mat2.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-25)

  Source: [mat2.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=en#line-26) · [LMX adapter: math.lm2:12025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12025) · [mat2.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_adeac3dd48300e22).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat2_identity_array`](../../docs/core_catalog/bindings/math.lm2#L15962)

  **Call shape [`glmc_mat2_identity_array`](../../docs/core_catalog/bindings/math.lm2#L15962):**

  ```lm2
  math.linear\cglm\glmc_mat2_identity_array(input_mats input_count)
  ```

  **C implementation:** [mat2.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-31)

  Source: [mat2.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=en#line-30) · [LMX adapter: math.lm2:15956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15956) · [mat2.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_83f9238c645af402).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat2_inv`](../../docs/core_catalog/bindings/math.lm2#L12072)

  **Call shape [`glmc_mat2_inv`](../../docs/core_catalog/bindings/math.lm2#L12072):**

  ```lm2
  math.linear\cglm\glmc_mat2_inv(input_mat input_dest)
  ```

  **C implementation:** [mat2.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-73)

  Source: [mat2.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=en#line-58) · [LMX adapter: math.lm2:12061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12061) · [mat2.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-73)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_874ac504dc20b2d7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat2_make`](../../docs/core_catalog/bindings/math.lm2#L13387)

  **Call shape [`glmc_mat2_make`](../../docs/core_catalog/bindings/math.lm2#L13387):**

  ```lm2
  math.linear\cglm\glmc_mat2_make(input_src input_dest)
  ```

  **C implementation:** [mat2.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-13)

  Source: [mat2.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=en#line-18) · [LMX adapter: math.lm2:13381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13381) · [mat2.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a3a5e692150c5595).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat2_mul`](../../docs/core_catalog/bindings/math.lm2#L11985)

  **Call shape [`glmc_mat2_mul`](../../docs/core_catalog/bindings/math.lm2#L11985):**

  ```lm2
  math.linear\cglm\glmc_mat2_mul(input_m1 input_m2 input_dest)
  ```

  **C implementation:** [mat2.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-43)

  Source: [mat2.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=en#line-38) · [LMX adapter: math.lm2:11979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11979) · [mat2.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_438a6c54540ced63).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat2_mulv`](../../docs/core_catalog/bindings/math.lm2#L15981)

  **Call shape [`glmc_mat2_mulv`](../../docs/core_catalog/bindings/math.lm2#L15981):**

  ```lm2
  math.linear\cglm\glmc_mat2_mulv(input_m input_v input_dest)
  ```

  **C implementation:** [mat2.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-49)

  Source: [mat2.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=en#line-42) · [LMX adapter: math.lm2:15974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15974) · [mat2.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_93990afef9a656a3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat2_rmc`](../../docs/core_catalog/bindings/math.lm2#L20280)

  **Call shape [`glmc_mat2_rmc`](../../docs/core_catalog/bindings/math.lm2#L20280):**

  ```lm2
  math.linear\cglm\glmc_mat2_rmc(input_r input_m input_c)
  ```

  **C implementation:** [mat2.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-103)

  Source: [mat2.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=en#line-78) · [LMX adapter: math.lm2:20271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20271) · [mat2.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-103)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9be60d9dea4dafb3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat2_scale`](../../docs/core_catalog/bindings/math.lm2#L15905)

  **Call shape [`glmc_mat2_scale`](../../docs/core_catalog/bindings/math.lm2#L15905):**

  ```lm2
  math.linear\cglm\glmc_mat2_scale(input_m input_s)
  ```

  **C implementation:** [mat2.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-67)

  Source: [mat2.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=en#line-54) · [LMX adapter: math.lm2:15899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15899) · [mat2.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-67)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0eaec5229288133e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat2_swap_col`](../../docs/core_catalog/bindings/math.lm2#L15924)

  **Call shape [`glmc_mat2_swap_col`](../../docs/core_catalog/bindings/math.lm2#L15924):**

  ```lm2
  math.linear\cglm\glmc_mat2_swap_col(input_mat input_col1 input_col2)
  ```

  **C implementation:** [mat2.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-79)

  Source: [mat2.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=en#line-62) · [LMX adapter: math.lm2:15917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15917) · [mat2.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-79)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_36b586c2af6f5616).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat2_swap_row`](../../docs/core_catalog/bindings/math.lm2#L15943)

  **Call shape [`glmc_mat2_swap_row`](../../docs/core_catalog/bindings/math.lm2#L15943):**

  ```lm2
  math.linear\cglm\glmc_mat2_swap_row(input_mat input_row1 input_row2)
  ```

  **C implementation:** [mat2.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-85)

  Source: [mat2.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=en#line-66) · [LMX adapter: math.lm2:15936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15936) · [mat2.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-85)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a52d6324415fd947).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat2_trace`](../../docs/core_catalog/bindings/math.lm2#L12007)

  **Call shape [`glmc_mat2_trace`](../../docs/core_catalog/bindings/math.lm2#L12007):**

  ```lm2
  math.linear\cglm\glmc_mat2_trace(input_m)
  ```

  **C implementation:** [mat2.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-97)

  Source: [mat2.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=en#line-70) · [LMX adapter: math.lm2:11997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11997) · [mat2.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-97)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9aefa6e6f419d2bf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat2_transpose`](../../docs/core_catalog/bindings/math.lm2#L12034)

  **Call shape [`glmc_mat2_transpose`](../../docs/core_catalog/bindings/math.lm2#L12034):**

  ```lm2
  math.linear\cglm\glmc_mat2_transpose(input_m)
  ```

  **C implementation:** [mat2.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-61)

  Source: [mat2.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=en#line-50) · [LMX adapter: math.lm2:12025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12025) · [mat2.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-61)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0494805f5214cfd3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat2_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L12078)

  **Call shape [`glmc_mat2_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L12078):**

  ```lm2
  math.linear\cglm\glmc_mat2_transpose_to(input_mat input_dest)
  ```

  **C implementation:** [mat2.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-55)

  Source: [mat2.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=en#line-46) · [LMX adapter: math.lm2:12061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12061) · [mat2.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-55)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8d1a203f86ec8e9d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat2_zero`](../../docs/core_catalog/bindings/math.lm2#L12039)

  **Call shape [`glmc_mat2_zero`](../../docs/core_catalog/bindings/math.lm2#L12039):**

  ```lm2
  math.linear\cglm\glmc_mat2_zero(input_m)
  ```

  **C implementation:** [mat2.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-37)

  Source: [mat2.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=en#line-34) · [LMX adapter: math.lm2:12025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12025) · [mat2.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_25fefc31a227158f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat2_`](../../docs/core_catalog/bindings/math.lm2#L11962)

  Returns mat2s (r) from pointer (src).

  **Result:** [out] r   constructed mat2s from raw pointer

  **Call shape [`glms_mat2_`](../../docs/core_catalog/bindings/math.lm2#L11962):**

  ```lm2
  math.linear\cglm\glms_mat2_(input_arg1)
  ```

  <details>
  <summary>Implementation in header — source variants (14)</summary>

  - [mat2.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-57) · [LMX adapter: math.lm2:11954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11954)
  - [mat2.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-81) · [LMX adapter: math.lm2:11954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11954)
  - [mat2.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-95) · [LMX adapter: math.lm2:11954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11954)
  - [mat2.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-111) · [LMX adapter: math.lm2:11954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11954)
  - [mat2.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-133) · [LMX adapter: math.lm2:11954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11954)
  - [mat2.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-148) · [LMX adapter: math.lm2:11954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11954)
  - [mat2.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-162) · [LMX adapter: math.lm2:11954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11954)
  - [mat2.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-176) · [LMX adapter: math.lm2:11954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11954)
  - [mat2.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-189) · [LMX adapter: math.lm2:11954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11954)
  - [mat2.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-205) · [LMX adapter: math.lm2:11954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11954)
  - [mat2.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-220) · [LMX adapter: math.lm2:11954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11954)
  - [mat2.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-234) · [LMX adapter: math.lm2:11954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11954)
  - [mat2.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-250) · [LMX adapter: math.lm2:11954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11954)
  - [mat2.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-270) · [LMX adapter: math.lm2:11954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11954)

  </details>

  Source: [mat2.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-49) · [LMX adapter: math.lm2:11954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11954) · [mat2.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-57) · [LMX adapter: math.lm2:11954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11954)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b59347749de576ef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat2_det`](../../docs/core_catalog/bindings/math.lm2#L12145)

  **Call shape [`glms_mat2_det`](../../docs/core_catalog/bindings/math.lm2#L12145):**

  ```lm2
  math.linear\cglm\glms_mat2_det(input_m)
  ```

  **Implementation in header:** [mat2.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-234) · [LMX adapter: math.lm2:12140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12140)

  Source: [mat2.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-234) · [LMX adapter: math.lm2:12140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12140) · [mat2.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-228) · [LMX adapter: math.lm2:12140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12140)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c0cfff768c4a8079).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat2_identity`](../../docs/core_catalog/bindings/math.lm2#L24405)

  **Call shape [`glms_mat2_identity`](../../docs/core_catalog/bindings/math.lm2#L24405):**

  ```lm2
  math.linear\cglm\glms_mat2_identity()
  ```

  **Implementation in header:** [mat2.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-81) · [LMX adapter: math.lm2:24400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24400)

  Source: [mat2.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-81) · [LMX adapter: math.lm2:24400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24400)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0942bffae92199d7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat2_identity_array`](../../docs/core_catalog/bindings/math.lm2#L16039)

  **Call shape [`glms_mat2_identity_array`](../../docs/core_catalog/bindings/math.lm2#L16039):**

  ```lm2
  math.linear\cglm\glms_mat2_identity_array(input_mats input_count)
  ```

  **Implementation in header:** [mat2.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-95) · [LMX adapter: math.lm2:16031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16031)

  Source: [mat2.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-95) · [LMX adapter: math.lm2:16031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16031) · [mat2.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-91) · [LMX adapter: math.lm2:16031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16031)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b80bc6bdb72d3021).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat2_inv`](../../docs/core_catalog/bindings/math.lm2#L12121)

  **Call shape [`glms_mat2_inv`](../../docs/core_catalog/bindings/math.lm2#L12121):**

  ```lm2
  math.linear\cglm\glms_mat2_inv(input_m)
  ```

  **Implementation in header:** [mat2.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-189) · [LMX adapter: math.lm2:12116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12116)

  Source: [mat2.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-189) · [LMX adapter: math.lm2:12116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12116) · [mat2.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-184) · [LMX adapter: math.lm2:12116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12116)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f10b30359ae66aa1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat2_make`](../../docs/core_catalog/bindings/math.lm2#L8908)

  **Call shape [`glms_mat2_make`](../../docs/core_catalog/bindings/math.lm2#L8908):**

  ```lm2
  math.linear\cglm\glms_mat2_make(input_src)
  ```

  **Implementation in header:** [mat2.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-57) · [LMX adapter: math.lm2:8902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8902)

  Source: [mat2.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-57) · [LMX adapter: math.lm2:8902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8902) · [mat2.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-52) · [LMX adapter: math.lm2:8902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8902)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a8ccfbc01c91d9ac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat2_mul`](../../docs/core_catalog/bindings/math.lm2#L12136)

  **Call shape [`glms_mat2_mul`](../../docs/core_catalog/bindings/math.lm2#L12136):**

  ```lm2
  math.linear\cglm\glms_mat2_mul(input_m1 input_m2)
  ```

  **Implementation in header:** [mat2.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-133) · [LMX adapter: math.lm2:12130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12130)

  Source: [mat2.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-133) · [LMX adapter: math.lm2:12130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12130) · [mat2.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-127) · [LMX adapter: math.lm2:12130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12130)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c79adfab5cd4d3f2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat2_mulv`](../../docs/core_catalog/bindings/math.lm2#L16052)

  **Call shape [`glms_mat2_mulv`](../../docs/core_catalog/bindings/math.lm2#L16052):**

  ```lm2
  math.linear\cglm\glms_mat2_mulv(input_m input_v)
  ```

  **Implementation in header:** [mat2.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-148) · [LMX adapter: math.lm2:16044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16044)

  Source: [mat2.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-148) · [LMX adapter: math.lm2:16044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16044) · [mat2.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-142) · [LMX adapter: math.lm2:16044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16044)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9aeb644e7b519a05).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat2_rmc`](../../docs/core_catalog/bindings/math.lm2#L20548)

  **Call shape [`glms_mat2_rmc`](../../docs/core_catalog/bindings/math.lm2#L20548):**

  ```lm2
  math.linear\cglm\glms_mat2_rmc(input_r input_m input_c)
  ```

  **Implementation in header:** [mat2.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-270) · [LMX adapter: math.lm2:20537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20537)

  Source: [mat2.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-270) · [LMX adapter: math.lm2:20537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20537) · [mat2.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-264) · [LMX adapter: math.lm2:20537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20537)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_aef56ae6006b93bb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat2_scale`](../../docs/core_catalog/bindings/math.lm2#L16001)

  **Call shape [`glms_mat2_scale`](../../docs/core_catalog/bindings/math.lm2#L16001):**

  ```lm2
  math.linear\cglm\glms_mat2_scale(input_m input_s)
  ```

  **Implementation in header:** [mat2.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-176) · [LMX adapter: math.lm2:15994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15994)

  Source: [mat2.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-176) · [LMX adapter: math.lm2:15994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15994) · [mat2.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-170) · [LMX adapter: math.lm2:15994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15994)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f3e496a98d01c783).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat2_swap_col`](../../docs/core_catalog/bindings/math.lm2#L16014)

  **Call shape [`glms_mat2_swap_col`](../../docs/core_catalog/bindings/math.lm2#L16014):**

  ```lm2
  math.linear\cglm\glms_mat2_swap_col(input_mat input_col1 input_col2)
  ```

  **Implementation in header:** [mat2.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-205) · [LMX adapter: math.lm2:16006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16006)

  Source: [mat2.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-205) · [LMX adapter: math.lm2:16006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16006) · [mat2.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-199) · [LMX adapter: math.lm2:16006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16006)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f62c04dd8d9e8721).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat2_swap_row`](../../docs/core_catalog/bindings/math.lm2#L16026)

  **Call shape [`glms_mat2_swap_row`](../../docs/core_catalog/bindings/math.lm2#L16026):**

  ```lm2
  math.linear\cglm\glms_mat2_swap_row(input_mat input_row1 input_row2)
  ```

  **Implementation in header:** [mat2.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-220) · [LMX adapter: math.lm2:16018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16018)

  Source: [mat2.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-220) · [LMX adapter: math.lm2:16018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16018) · [mat2.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-213) · [LMX adapter: math.lm2:16018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16018)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5fbf08b23d9bcb94).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat2_trace`](../../docs/core_catalog/bindings/math.lm2#L12150)

  **Call shape [`glms_mat2_trace`](../../docs/core_catalog/bindings/math.lm2#L12150):**

  ```lm2
  math.linear\cglm\glms_mat2_trace(input_m)
  ```

  **Implementation in header:** [mat2.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-250) · [LMX adapter: math.lm2:12140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12140)

  Source: [mat2.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-250) · [LMX adapter: math.lm2:12140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12140) · [mat2.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-244) · [LMX adapter: math.lm2:12140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12140)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b1f48a405ab94c12).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat2_transpose`](../../docs/core_catalog/bindings/math.lm2#L12126)

  **Call shape [`glms_mat2_transpose`](../../docs/core_catalog/bindings/math.lm2#L12126):**

  ```lm2
  math.linear\cglm\glms_mat2_transpose(input_m)
  ```

  **Implementation in header:** [mat2.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-162) · [LMX adapter: math.lm2:12116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12116)

  Source: [mat2.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-162) · [LMX adapter: math.lm2:12116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12116) · [mat2.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-157) · [LMX adapter: math.lm2:12116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12116)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7f60f74d1b29d98d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat2_zero`](../../docs/core_catalog/bindings/math.lm2#L24410)

  **Call shape [`glms_mat2_zero`](../../docs/core_catalog/bindings/math.lm2#L24410):**

  ```lm2
  math.linear\cglm\glms_mat2_zero()
  ```

  **Implementation in header:** [mat2.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-111) · [LMX adapter: math.lm2:24400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24400)

  Source: [mat2.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-111) · [LMX adapter: math.lm2:24400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24400)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bd7873c62219cc3e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

<a id="family-rectangular"></a>
### Rectangular matrices

| Arguments | Meaning and use |
| --- | --- |
| `m`, `src`, `m1`, `m2` | cglm matrices store columns: `matCxR` contains C columns of R elements. For `m1 × m2`, the first matrix’s column count equals the second matrix’s row count. |
| `dest` | Storage of the appropriate result size. `glms_*` returns a matrix structure by value; transposition without a separate destination modifies the input square matrix. |
| `v`, `s` | `v` is the input vector, `s` the scale; `last` supplies the fourth component when multiplying a vec3 by a mat4. |

- [`math.linear\mat2x3_copy`](../../docs/core_catalog/bindings/math.lm2#L12193)

  Copy mat2x3 (src) to mat2x3 (dest).

  **Call shape [`glm_mat2x3_copy`](../../docs/core_catalog/bindings/math.lm2#L12193):**

  ```lm2
  math.linear\cglm\mat2x3_copy(input_src input_dest)
  ```

  **Implementation in header:** [mat2x3.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=en#line-41) · [LMX adapter: math.lm2:12181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12181)

  Source: [mat2x3.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=en#line-33) · [LMX adapter: math.lm2:12181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12181) · [mat2x3.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=en#line-41) · [LMX adapter: math.lm2:12181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12181)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7cc26f4f38d5d23d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat2x3_make`](../../docs/core_catalog/bindings/math.lm2#L13412)

  Create mat2x3 (dest) from pointer (src).

  **Call shape [`glm_mat2x3_make`](../../docs/core_catalog/bindings/math.lm2#L13412):**

  ```lm2
  math.linear\cglm\mat2x3_make(input_src input_dest)
  ```

  **Implementation in header:** [mat2x3.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=en#line-66) · [LMX adapter: math.lm2:13399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13399)

  Source: [mat2x3.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=en#line-58) · [LMX adapter: math.lm2:13399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13399) · [mat2x3.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=en#line-66) · [LMX adapter: math.lm2:13399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13399)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_00d63175fe8b9701).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat2x3_mul`](../../docs/core_catalog/bindings/math.lm2#L16109)

  Multiply mat2x3 (m1) by mat3x2 (m2) and store in mat3 (dest).

  **Upstream example:**

  ```c
  glm_mat2x3_mul(mat2x3, mat3x2, mat3);
  ```

  **Call shape [`glm_mat2x3_mul`](../../docs/core_catalog/bindings/math.lm2#L16109):**

  ```lm2
  math.linear\cglm\mat2x3_mul(input_m1 input_m2 input_dest)
  ```

  **Implementation in header:** [mat2x3.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=en#line-89) · [LMX adapter: math.lm2:16093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16093)

  Source: [mat2x3.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=en#line-76) · [LMX adapter: math.lm2:16093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16093) · [mat2x3.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=en#line-89) · [LMX adapter: math.lm2:16093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16093)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0fab656baeaa16c6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat2x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L16130)

  Multiply mat2x3 (m) by vec2 (v) and store in vec3 (dest).

  **Call shape [`glm_mat2x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L16130):**

  ```lm2
  math.linear\cglm\mat2x3_mulv(input_m input_v input_dest)
  ```

  **Implementation in header:** [mat2x3.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=en#line-119) · [LMX adapter: math.lm2:16114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16114)

  Source: [mat2x3.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=en#line-110) · [LMX adapter: math.lm2:16114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16114) · [mat2x3.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=en#line-119) · [LMX adapter: math.lm2:16114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16114)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b7fbd0e718f30184).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat2x3_scale`](../../docs/core_catalog/bindings/math.lm2#L16070)

  Multiply mat2x3 (m) by scalar constant (s).

  **Call shape [`glm_mat2x3_scale`](../../docs/core_catalog/bindings/math.lm2#L16070):**

  ```lm2
  math.linear\cglm\mat2x3_scale(input_m input_s)
  ```

  **Implementation in header:** [mat2x3.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=en#line-149) · [LMX adapter: math.lm2:16057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16057)

  Source: [mat2x3.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=en#line-141) · [LMX adapter: math.lm2:16057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16057) · [mat2x3.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=en#line-149) · [LMX adapter: math.lm2:16057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16057)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c86efd9320dfe1ed).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat2x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L16088)

  Transpose mat2x3 (src) and store in mat3x2 (dest).

  **Call shape [`glm_mat2x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L16088):**

  ```lm2
  math.linear\cglm\mat2x3_transpose(input_src input_dest)
  ```

  **Implementation in header:** [mat2x3.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=en#line-135) · [LMX adapter: math.lm2:16075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16075)

  Source: [mat2x3.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=en#line-127) · [LMX adapter: math.lm2:16075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16075) · [mat2x3.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=en#line-135) · [LMX adapter: math.lm2:16075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16075)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_aacbab178783b73e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat2x3_zero`](../../docs/core_catalog/bindings/math.lm2#L12177)

  Zero out the mat2x3 (m).

  **Call shape [`glm_mat2x3_zero`](../../docs/core_catalog/bindings/math.lm2#L12177):**

  ```lm2
  math.linear\cglm\mat2x3_zero(input_m)
  ```

  **Implementation in header:** [mat2x3.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=en#line-53) · [LMX adapter: math.lm2:12167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12167)

  Source: [mat2x3.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=en#line-46) · [LMX adapter: math.lm2:12167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12167) · [mat2x3.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=en#line-53) · [LMX adapter: math.lm2:12167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12167)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_395fc787ae547083).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat2x4_copy`](../../docs/core_catalog/bindings/math.lm2#L12258)

  Copy mat2x4 (src) to mat2x4 (dest).

  **Call shape [`glm_mat2x4_copy`](../../docs/core_catalog/bindings/math.lm2#L12258):**

  ```lm2
  math.linear\cglm\mat2x4_copy(input_src input_dest)
  ```

  **Implementation in header:** [mat2x4.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=en#line-42) · [LMX adapter: math.lm2:12246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12246)

  Source: [mat2x4.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=en#line-34) · [LMX adapter: math.lm2:12246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12246) · [mat2x4.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=en#line-42) · [LMX adapter: math.lm2:12246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12246)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_869965dbef194194).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat2x4_make`](../../docs/core_catalog/bindings/math.lm2#L13430)

  Create mat2x4 (dest) from pointer (src).

  **Call shape [`glm_mat2x4_make`](../../docs/core_catalog/bindings/math.lm2#L13430):**

  ```lm2
  math.linear\cglm\mat2x4_make(input_src input_dest)
  ```

  **Implementation in header:** [mat2x4.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=en#line-67) · [LMX adapter: math.lm2:13417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13417)

  Source: [mat2x4.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=en#line-59) · [LMX adapter: math.lm2:13417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13417) · [mat2x4.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=en#line-67) · [LMX adapter: math.lm2:13417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13417)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_63e37dea0c3b288f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat2x4_mul`](../../docs/core_catalog/bindings/math.lm2#L16227)

  Multiply mat2x4 (m1) by mat4x2 (m2) and store in mat4 (dest).

  **Upstream example:**

  ```c
  glm_mat2x4_mul(mat2x4, mat4x2, mat4);
  ```

  **Call shape [`glm_mat2x4_mul`](../../docs/core_catalog/bindings/math.lm2#L16227):**

  ```lm2
  math.linear\cglm\mat2x4_mul(input_m1 input_m2 input_dest)
  ```

  **Implementation in header:** [mat2x4.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=en#line-92) · [LMX adapter: math.lm2:16211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16211)

  Source: [mat2x4.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=en#line-79) · [LMX adapter: math.lm2:16211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16211) · [mat2x4.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=en#line-92) · [LMX adapter: math.lm2:16211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16211)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1cef7bab150ea43c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat2x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L16248)

  Multiply mat2x4 (m) by vec2 (v) and store in vec4 (dest).

  **Call shape [`glm_mat2x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L16248):**

  ```lm2
  math.linear\cglm\mat2x4_mulv(input_m input_v input_dest)
  ```

  **Implementation in header:** [mat2x4.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=en#line-131) · [LMX adapter: math.lm2:16232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16232)

  Source: [mat2x4.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=en#line-122) · [LMX adapter: math.lm2:16232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16232) · [mat2x4.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=en#line-131) · [LMX adapter: math.lm2:16232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16232)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c8cdf0a3cc5a8a11).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat2x4_scale`](../../docs/core_catalog/bindings/math.lm2#L16188)

  Multiply mat2x4 (m) by scalar constant (s).

  **Call shape [`glm_mat2x4_scale`](../../docs/core_catalog/bindings/math.lm2#L16188):**

  ```lm2
  math.linear\cglm\mat2x4_scale(input_m input_s)
  ```

  **Implementation in header:** [mat2x4.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=en#line-163) · [LMX adapter: math.lm2:16175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16175)

  Source: [mat2x4.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=en#line-155) · [LMX adapter: math.lm2:16175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16175) · [mat2x4.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=en#line-163) · [LMX adapter: math.lm2:16175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16175)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0a8b65f7a27230f0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat2x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L16206)

  Transpose mat2x4 (src) and store in mat4x2 (dest).

  **Call shape [`glm_mat2x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L16206):**

  ```lm2
  math.linear\cglm\mat2x4_transpose(input_src input_dest)
  ```

  **Implementation in header:** [mat2x4.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=en#line-148) · [LMX adapter: math.lm2:16193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16193)

  Source: [mat2x4.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=en#line-140) · [LMX adapter: math.lm2:16193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16193) · [mat2x4.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=en#line-148) · [LMX adapter: math.lm2:16193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16193)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2e832cbec0397df7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat2x4_zero`](../../docs/core_catalog/bindings/math.lm2#L12242)

  Zero out the mat2x4 (m).

  **Call shape [`glm_mat2x4_zero`](../../docs/core_catalog/bindings/math.lm2#L12242):**

  ```lm2
  math.linear\cglm\mat2x4_zero(input_m)
  ```

  **Implementation in header:** [mat2x4.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=en#line-54) · [LMX adapter: math.lm2:12232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12232)

  Source: [mat2x4.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=en#line-47) · [LMX adapter: math.lm2:12232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12232) · [mat2x4.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=en#line-54) · [LMX adapter: math.lm2:12232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12232)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a45618ea874ad5ea).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat3x2_copy`](../../docs/core_catalog/bindings/math.lm2#L12555)

  Copy mat3x2 (src) to mat3x2 (dest).

  **Call shape [`glm_mat3x2_copy`](../../docs/core_catalog/bindings/math.lm2#L12555):**

  ```lm2
  math.linear\cglm\mat3x2_copy(input_src input_dest)
  ```

  **Implementation in header:** [mat3x2.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=en#line-41) · [LMX adapter: math.lm2:12543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12543)

  Source: [mat3x2.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=en#line-33) · [LMX adapter: math.lm2:12543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12543) · [mat3x2.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=en#line-41) · [LMX adapter: math.lm2:12543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12543)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c15e5a293fd5fea9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat3x2_make`](../../docs/core_catalog/bindings/math.lm2#L13466)

  Create mat3x2 (dest) from pointer (src).

  **Call shape [`glm_mat3x2_make`](../../docs/core_catalog/bindings/math.lm2#L13466):**

  ```lm2
  math.linear\cglm\mat3x2_make(input_src input_dest)
  ```

  **Implementation in header:** [mat3x2.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=en#line-67) · [LMX adapter: math.lm2:13453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13453)

  Source: [mat3x2.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=en#line-59) · [LMX adapter: math.lm2:13453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13453) · [mat3x2.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=en#line-67) · [LMX adapter: math.lm2:13453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13453)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fd2ca841b95b3ad1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat3x2_mul`](../../docs/core_catalog/bindings/math.lm2#L16919)

  Multiply mat3x2 (m1) by mat2x3 (m2) and store in mat2 (dest).

  **Upstream example:**

  ```c
  glm_mat3x2_mul(mat3x2, mat2x3, mat2);
  ```

  **Call shape [`glm_mat3x2_mul`](../../docs/core_catalog/bindings/math.lm2#L16919):**

  ```lm2
  math.linear\cglm\mat3x2_mul(input_m1 input_m2 input_dest)
  ```

  **Implementation in header:** [mat3x2.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=en#line-91) · [LMX adapter: math.lm2:16903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16903)

  Source: [mat3x2.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=en#line-78) · [LMX adapter: math.lm2:16903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16903) · [mat3x2.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=en#line-91) · [LMX adapter: math.lm2:16903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16903)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4e42a53e227ec464).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat3x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L16940)

  Multiply mat3x2 (m) by vec3 (v) and store in vec2 (dest).

  **Call shape [`glm_mat3x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L16940):**

  ```lm2
  math.linear\cglm\mat3x2_mulv(input_m input_v input_dest)
  ```

  **Implementation in header:** [mat3x2.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=en#line-115) · [LMX adapter: math.lm2:16924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16924)

  Source: [mat3x2.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=en#line-106) · [LMX adapter: math.lm2:16924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16924) · [mat3x2.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=en#line-115) · [LMX adapter: math.lm2:16924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16924)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3eaa33fd789add7c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat3x2_scale`](../../docs/core_catalog/bindings/math.lm2#L16880)

  Multiply mat3x2 (m) by scalar constant (s).

  **Call shape [`glm_mat3x2_scale`](../../docs/core_catalog/bindings/math.lm2#L16880):**

  ```lm2
  math.linear\cglm\mat3x2_scale(input_m input_s)
  ```

  **Implementation in header:** [mat3x2.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=en#line-143) · [LMX adapter: math.lm2:16867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16867)

  Source: [mat3x2.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=en#line-135) · [LMX adapter: math.lm2:16867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16867) · [mat3x2.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=en#line-143) · [LMX adapter: math.lm2:16867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16867)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_18c603244b1e8e81).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat3x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L16898)

  Transpose mat3x2 (src) and store in mat2x3 (dest).

  **Call shape [`glm_mat3x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L16898):**

  ```lm2
  math.linear\cglm\mat3x2_transpose(input_src input_dest)
  ```

  **Implementation in header:** [mat3x2.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=en#line-130) · [LMX adapter: math.lm2:16885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16885)

  Source: [mat3x2.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=en#line-122) · [LMX adapter: math.lm2:16885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16885) · [mat3x2.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=en#line-130) · [LMX adapter: math.lm2:16885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16885)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_91ebee91f687a369).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat3x2_zero`](../../docs/core_catalog/bindings/math.lm2#L12539)

  Zero out the mat3x2 (m).

  **Call shape [`glm_mat3x2_zero`](../../docs/core_catalog/bindings/math.lm2#L12539):**

  ```lm2
  math.linear\cglm\mat3x2_zero(input_m)
  ```

  **Implementation in header:** [mat3x2.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=en#line-54) · [LMX adapter: math.lm2:12529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12529)

  Source: [mat3x2.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=en#line-47) · [LMX adapter: math.lm2:12529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12529) · [mat3x2.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=en#line-54) · [LMX adapter: math.lm2:12529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12529)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_91b9951f82e50e3d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat3x4_copy`](../../docs/core_catalog/bindings/math.lm2#L12620)

  Copy mat3x4 (src) to mat3x4 (dest).

  **Call shape [`glm_mat3x4_copy`](../../docs/core_catalog/bindings/math.lm2#L12620):**

  ```lm2
  math.linear\cglm\mat3x4_copy(input_src input_dest)
  ```

  **Implementation in header:** [mat3x4.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=en#line-43) · [LMX adapter: math.lm2:12608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12608)

  Source: [mat3x4.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=en#line-35) · [LMX adapter: math.lm2:12608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12608) · [mat3x4.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=en#line-43) · [LMX adapter: math.lm2:12608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12608)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_54a95d67d2df790f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat3x4_make`](../../docs/core_catalog/bindings/math.lm2#L13484)

  Create mat3x4 (dest) from pointer (src).

  **Call shape [`glm_mat3x4_make`](../../docs/core_catalog/bindings/math.lm2#L13484):**

  ```lm2
  math.linear\cglm\mat3x4_make(input_src input_dest)
  ```

  **Implementation in header:** [mat3x4.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=en#line-69) · [LMX adapter: math.lm2:13471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13471)

  Source: [mat3x4.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=en#line-61) · [LMX adapter: math.lm2:13471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13471) · [mat3x4.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=en#line-69) · [LMX adapter: math.lm2:13471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13471)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_077fd918ec3c7545).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat3x4_mul`](../../docs/core_catalog/bindings/math.lm2#L17037)

  Multiply mat3x4 (m1) by mat4x3 (m2) and store in mat4 (dest).

  **Upstream example:**

  ```c
  glm_mat3x4_mul(mat3x4, mat4x3, mat4);
  ```

  **Call shape [`glm_mat3x4_mul`](../../docs/core_catalog/bindings/math.lm2#L17037):**

  ```lm2
  math.linear\cglm\mat3x4_mul(input_m1 input_m2 input_dest)
  ```

  **Implementation in header:** [mat3x4.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=en#line-99) · [LMX adapter: math.lm2:17021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17021)

  Source: [mat3x4.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=en#line-86) · [LMX adapter: math.lm2:17021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17021) · [mat3x4.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=en#line-99) · [LMX adapter: math.lm2:17021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17021)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_758ee3a8a1f096e3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat3x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L17058)

  Multiply mat3x4 (m) by vec3 (v) and store in vec4 (dest).

  **Call shape [`glm_mat3x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L17058):**

  ```lm2
  math.linear\cglm\mat3x4_mulv(input_m input_v input_dest)
  ```

  **Implementation in header:** [mat3x4.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=en#line-139) · [LMX adapter: math.lm2:17042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17042)

  Source: [mat3x4.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=en#line-130) · [LMX adapter: math.lm2:17042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17042) · [mat3x4.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=en#line-139) · [LMX adapter: math.lm2:17042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17042)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_54f06cf25474b22b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat3x4_scale`](../../docs/core_catalog/bindings/math.lm2#L16998)

  Multiply mat3x4 (m) by scalar constant (s).

  **Call shape [`glm_mat3x4_scale`](../../docs/core_catalog/bindings/math.lm2#L16998):**

  ```lm2
  math.linear\cglm\mat3x4_scale(input_m input_s)
  ```

  **Implementation in header:** [mat3x4.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=en#line-171) · [LMX adapter: math.lm2:16985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16985)

  Source: [mat3x4.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=en#line-163) · [LMX adapter: math.lm2:16985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16985) · [mat3x4.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=en#line-171) · [LMX adapter: math.lm2:16985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16985)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_66d66bfd0db850cb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat3x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L17016)

  Transpose mat3x4 (src) and store in mat4x3 (dest).

  **Call shape [`glm_mat3x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L17016):**

  ```lm2
  math.linear\cglm\mat3x4_transpose(input_src input_dest)
  ```

  **Implementation in header:** [mat3x4.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=en#line-156) · [LMX adapter: math.lm2:17003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17003)

  Source: [mat3x4.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=en#line-148) · [LMX adapter: math.lm2:17003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17003) · [mat3x4.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=en#line-156) · [LMX adapter: math.lm2:17003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17003)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9bf341b899f730c8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat3x4_zero`](../../docs/core_catalog/bindings/math.lm2#L12604)

  Zero out the mat3x4 (m).

  **Call shape [`glm_mat3x4_zero`](../../docs/core_catalog/bindings/math.lm2#L12604):**

  ```lm2
  math.linear\cglm\mat3x4_zero(input_m)
  ```

  **Implementation in header:** [mat3x4.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=en#line-56) · [LMX adapter: math.lm2:12594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12594)

  Source: [mat3x4.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=en#line-49) · [LMX adapter: math.lm2:12594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12594) · [mat3x4.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=en#line-56) · [LMX adapter: math.lm2:12594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12594)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ec1da40543064d67).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat4x2_copy`](../../docs/core_catalog/bindings/math.lm2#L13289)

  Copy mat4x2 (src) to mat4x2 (dest).

  **Call shape [`glm_mat4x2_copy`](../../docs/core_catalog/bindings/math.lm2#L13289):**

  ```lm2
  math.linear\cglm\mat4x2_copy(input_src input_dest)
  ```

  **Implementation in header:** [mat4x2.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=en#line-41) · [LMX adapter: math.lm2:13277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13277)

  Source: [mat4x2.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=en#line-33) · [LMX adapter: math.lm2:13277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13277) · [mat4x2.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=en#line-41) · [LMX adapter: math.lm2:13277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13277)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5b88cdb54d7bed9d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat4x2_make`](../../docs/core_catalog/bindings/math.lm2#L13520)

  Create mat4x2 (dest) from pointer (src).

  **Call shape [`glm_mat4x2_make`](../../docs/core_catalog/bindings/math.lm2#L13520):**

  ```lm2
  math.linear\cglm\mat4x2_make(input_src input_dest)
  ```

  **Implementation in header:** [mat4x2.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=en#line-68) · [LMX adapter: math.lm2:13507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13507)

  Source: [mat4x2.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=en#line-60) · [LMX adapter: math.lm2:13507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13507) · [mat4x2.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=en#line-68) · [LMX adapter: math.lm2:13507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13507)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5d4357ff05246cad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat4x2_mul`](../../docs/core_catalog/bindings/math.lm2#L19701)

  Multiply mat4x2 (m1) by mat2x4 (m2) and store in mat2 (dest).

  **Upstream example:**

  ```c
  glm_mat4x2_mul(mat4x2, mat2x4, mat2);
  ```

  **Call shape [`glm_mat4x2_mul`](../../docs/core_catalog/bindings/math.lm2#L19701):**

  ```lm2
  math.linear\cglm\mat4x2_mul(input_m1 input_m2 input_dest)
  ```

  **Implementation in header:** [mat4x2.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=en#line-95) · [LMX adapter: math.lm2:19685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19685)

  Source: [mat4x2.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=en#line-82) · [LMX adapter: math.lm2:19685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19685) · [mat4x2.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=en#line-95) · [LMX adapter: math.lm2:19685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19685)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_291e523f41d01abf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat4x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L19722)

  Multiply mat4x2 (m) by vec4 (v) and store in vec2 (dest).

  **Call shape [`glm_mat4x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L19722):**

  ```lm2
  math.linear\cglm\mat4x2_mulv(input_m input_v input_dest)
  ```

  **Implementation in header:** [mat4x2.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=en#line-120) · [LMX adapter: math.lm2:19706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19706)

  Source: [mat4x2.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=en#line-111) · [LMX adapter: math.lm2:19706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19706) · [mat4x2.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=en#line-120) · [LMX adapter: math.lm2:19706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19706)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4fa55b78f0157dc8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat4x2_scale`](../../docs/core_catalog/bindings/math.lm2#L19658)

  Multiply mat4x2 (m) by scalar constant (s).

  **Call shape [`glm_mat4x2_scale`](../../docs/core_catalog/bindings/math.lm2#L19658):**

  ```lm2
  math.linear\cglm\mat4x2_scale(input_m input_s)
  ```

  **Implementation in header:** [mat4x2.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=en#line-148) · [LMX adapter: math.lm2:19645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19645)

  Source: [mat4x2.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=en#line-140) · [LMX adapter: math.lm2:19645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19645) · [mat4x2.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=en#line-148) · [LMX adapter: math.lm2:19645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19645)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_21c4411e6101f384).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat4x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L19670)

  Transpose mat4x2 (src) and store in mat2x4 (dest).

  **Call shape [`glm_mat4x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L19670):**

  ```lm2
  math.linear\cglm\mat4x2_transpose(input_m input_dest)
  ```

  **Implementation in header:** [mat4x2.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=en#line-135) · [LMX adapter: math.lm2:19663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19663)

  Source: [mat4x2.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=en#line-127) · [LMX adapter: math.lm2:19663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19663) · [mat4x2.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=en#line-135) · [LMX adapter: math.lm2:19663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19663)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dd9049287cd943c3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat4x2_zero`](../../docs/core_catalog/bindings/math.lm2#L13273)

  Zero out the mat4x2 (m).

  **Call shape [`glm_mat4x2_zero`](../../docs/core_catalog/bindings/math.lm2#L13273):**

  ```lm2
  math.linear\cglm\mat4x2_zero(input_m)
  ```

  **Implementation in header:** [mat4x2.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=en#line-55) · [LMX adapter: math.lm2:13263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13263)

  Source: [mat4x2.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=en#line-48) · [LMX adapter: math.lm2:13263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13263) · [mat4x2.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=en#line-55) · [LMX adapter: math.lm2:13263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13263)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_57c81069eca5413e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat4x3_copy`](../../docs/core_catalog/bindings/math.lm2#L13354)

  Copy mat4x3 (src) to mat4x3 (dest).

  **Call shape [`glm_mat4x3_copy`](../../docs/core_catalog/bindings/math.lm2#L13354):**

  ```lm2
  math.linear\cglm\mat4x3_copy(input_src input_dest)
  ```

  **Implementation in header:** [mat4x3.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=en#line-42) · [LMX adapter: math.lm2:13342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13342)

  Source: [mat4x3.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=en#line-34) · [LMX adapter: math.lm2:13342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13342) · [mat4x3.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=en#line-42) · [LMX adapter: math.lm2:13342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13342)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d893df9b900af85c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat4x3_make`](../../docs/core_catalog/bindings/math.lm2#L13538)

  Create mat4x3 (dest) from pointer (src).

  **Call shape [`glm_mat4x3_make`](../../docs/core_catalog/bindings/math.lm2#L13538):**

  ```lm2
  math.linear\cglm\mat4x3_make(input_src input_dest)
  ```

  **Implementation in header:** [mat4x3.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=en#line-69) · [LMX adapter: math.lm2:13525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13525)

  Source: [mat4x3.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=en#line-61) · [LMX adapter: math.lm2:13525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13525) · [mat4x3.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=en#line-69) · [LMX adapter: math.lm2:13525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13525)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d7d74ae6dd7d88bd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat4x3_mul`](../../docs/core_catalog/bindings/math.lm2#L19819)

  Multiply mat4x3 (m1) by mat3x4 (m2) and store in mat3 (dest).

  **Upstream example:**

  ```c
  glm_mat4x3_mul(mat4x3, mat3x4, mat3);
  ```

  **Call shape [`glm_mat4x3_mul`](../../docs/core_catalog/bindings/math.lm2#L19819):**

  ```lm2
  math.linear\cglm\mat4x3_mul(input_m1 input_m2 input_dest)
  ```

  **Implementation in header:** [mat4x3.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=en#line-100) · [LMX adapter: math.lm2:19803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19803)

  Source: [mat4x3.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=en#line-87) · [LMX adapter: math.lm2:19803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19803) · [mat4x3.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=en#line-100) · [LMX adapter: math.lm2:19803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19803)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ed22010a4e210767).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat4x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L19840)

  Multiply mat4x3 (m) by vec4 (v) and store in vec3 (dest).

  **Call shape [`glm_mat4x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L19840):**

  ```lm2
  math.linear\cglm\mat4x3_mulv(input_m input_v input_dest)
  ```

  **Implementation in header:** [mat4x3.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=en#line-132) · [LMX adapter: math.lm2:19824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19824)

  Source: [mat4x3.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=en#line-123) · [LMX adapter: math.lm2:19824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19824) · [mat4x3.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=en#line-132) · [LMX adapter: math.lm2:19824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19824)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6a7ee84123b7a17a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat4x3_scale`](../../docs/core_catalog/bindings/math.lm2#L19780)

  Multiply mat4x3 (m) by scalar constant (s).

  **Call shape [`glm_mat4x3_scale`](../../docs/core_catalog/bindings/math.lm2#L19780):**

  ```lm2
  math.linear\cglm\mat4x3_scale(input_m input_s)
  ```

  **Implementation in header:** [mat4x3.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=en#line-162) · [LMX adapter: math.lm2:19767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19767)

  Source: [mat4x3.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=en#line-154) · [LMX adapter: math.lm2:19767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19767) · [mat4x3.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=en#line-162) · [LMX adapter: math.lm2:19767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19767)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c8cce4fac7dbcd63).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat4x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L19798)

  Transpose mat4x3 (src) and store in mat3x4 (dest).

  **Call shape [`glm_mat4x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L19798):**

  ```lm2
  math.linear\cglm\mat4x3_transpose(input_src input_dest)
  ```

  **Implementation in header:** [mat4x3.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=en#line-148) · [LMX adapter: math.lm2:19785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19785)

  Source: [mat4x3.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=en#line-140) · [LMX adapter: math.lm2:19785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19785) · [mat4x3.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=en#line-148) · [LMX adapter: math.lm2:19785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19785)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a55863dd00667228).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat4x3_zero`](../../docs/core_catalog/bindings/math.lm2#L13338)

  Zero out the mat4x3 (m).

  **Call shape [`glm_mat4x3_zero`](../../docs/core_catalog/bindings/math.lm2#L13338):**

  ```lm2
  math.linear\cglm\mat4x3_zero(input_m)
  ```

  **Implementation in header:** [mat4x3.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=en#line-56) · [LMX adapter: math.lm2:13328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13328)

  Source: [mat4x3.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=en#line-49) · [LMX adapter: math.lm2:13328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13328) · [mat4x3.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=en#line-56) · [LMX adapter: math.lm2:13328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13328)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_59ccb4fad49c69d4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat2x3_copy`](../../docs/core_catalog/bindings/math.lm2#L12186)

  **Call shape [`glmc_mat2x3_copy`](../../docs/core_catalog/bindings/math.lm2#L12186):**

  ```lm2
  math.linear\cglm\glmc_mat2x3_copy(input_src input_dest)
  ```

  **C implementation:** [mat2x3.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x3.c&lang=en#line-13)

  Source: [mat2x3.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x3.h&lang=en#line-18) · [LMX adapter: math.lm2:12181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12181) · [mat2x3.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x3.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_671769b4484fe302).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat2x3_make`](../../docs/core_catalog/bindings/math.lm2#L13405)

  **Call shape [`glmc_mat2x3_make`](../../docs/core_catalog/bindings/math.lm2#L13405):**

  ```lm2
  math.linear\cglm\glmc_mat2x3_make(input_src input_dest)
  ```

  **C implementation:** [mat2x3.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x3.c&lang=en#line-25)

  Source: [mat2x3.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x3.h&lang=en#line-26) · [LMX adapter: math.lm2:13399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13399) · [mat2x3.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x3.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_91512155a8df7e99).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat2x3_mul`](../../docs/core_catalog/bindings/math.lm2#L16101)

  **Call shape [`glmc_mat2x3_mul`](../../docs/core_catalog/bindings/math.lm2#L16101):**

  ```lm2
  math.linear\cglm\glmc_mat2x3_mul(input_m1 input_m2 input_dest)
  ```

  **C implementation:** [mat2x3.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x3.c&lang=en#line-31)

  Source: [mat2x3.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x3.h&lang=en#line-30) · [LMX adapter: math.lm2:16093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16093) · [mat2x3.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x3.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e746da63cc56c528).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat2x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L16122)

  **Call shape [`glmc_mat2x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L16122):**

  ```lm2
  math.linear\cglm\glmc_mat2x3_mulv(input_m input_v input_dest)
  ```

  **C implementation:** [mat2x3.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x3.c&lang=en#line-37)

  Source: [mat2x3.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x3.h&lang=en#line-34) · [LMX adapter: math.lm2:16114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16114) · [mat2x3.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x3.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dcec8ccb272f8df4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat2x3_scale`](../../docs/core_catalog/bindings/math.lm2#L16063)

  **Call shape [`glmc_mat2x3_scale`](../../docs/core_catalog/bindings/math.lm2#L16063):**

  ```lm2
  math.linear\cglm\glmc_mat2x3_scale(input_m input_s)
  ```

  **C implementation:** [mat2x3.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x3.c&lang=en#line-49)

  Source: [mat2x3.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x3.h&lang=en#line-42) · [LMX adapter: math.lm2:16057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16057) · [mat2x3.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x3.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d4880231784e246e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat2x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L16081)

  **Call shape [`glmc_mat2x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L16081):**

  ```lm2
  math.linear\cglm\glmc_mat2x3_transpose(input_src input_dest)
  ```

  **C implementation:** [mat2x3.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x3.c&lang=en#line-43)

  Source: [mat2x3.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x3.h&lang=en#line-38) · [LMX adapter: math.lm2:16075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16075) · [mat2x3.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x3.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8c965d24fddeb85e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat2x3_zero`](../../docs/core_catalog/bindings/math.lm2#L12171)

  **Call shape [`glmc_mat2x3_zero`](../../docs/core_catalog/bindings/math.lm2#L12171):**

  ```lm2
  math.linear\cglm\glmc_mat2x3_zero(input_m)
  ```

  **C implementation:** [mat2x3.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x3.c&lang=en#line-19)

  Source: [mat2x3.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x3.h&lang=en#line-22) · [LMX adapter: math.lm2:12167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12167) · [mat2x3.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x3.h&lang=en#line-22) · [LMX adapter: math.lm2:12167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12167)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_eaeaad4fbcda885f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat2x4_copy`](../../docs/core_catalog/bindings/math.lm2#L12251)

  **Call shape [`glmc_mat2x4_copy`](../../docs/core_catalog/bindings/math.lm2#L12251):**

  ```lm2
  math.linear\cglm\glmc_mat2x4_copy(input_src input_dest)
  ```

  **C implementation:** [mat2x4.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x4.c&lang=en#line-13)

  Source: [mat2x4.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x4.h&lang=en#line-18) · [LMX adapter: math.lm2:12246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12246) · [mat2x4.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x4.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_aa5ebbcaa355c663).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat2x4_make`](../../docs/core_catalog/bindings/math.lm2#L13423)

  **Call shape [`glmc_mat2x4_make`](../../docs/core_catalog/bindings/math.lm2#L13423):**

  ```lm2
  math.linear\cglm\glmc_mat2x4_make(input_src input_dest)
  ```

  **C implementation:** [mat2x4.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x4.c&lang=en#line-25)

  Source: [mat2x4.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x4.h&lang=en#line-26) · [LMX adapter: math.lm2:13417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13417) · [mat2x4.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x4.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2e4523752bef6a3c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat2x4_mul`](../../docs/core_catalog/bindings/math.lm2#L16219)

  **Call shape [`glmc_mat2x4_mul`](../../docs/core_catalog/bindings/math.lm2#L16219):**

  ```lm2
  math.linear\cglm\glmc_mat2x4_mul(input_m1 input_m2 input_dest)
  ```

  **C implementation:** [mat2x4.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x4.c&lang=en#line-31)

  Source: [mat2x4.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x4.h&lang=en#line-30) · [LMX adapter: math.lm2:16211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16211) · [mat2x4.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x4.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5e5d6bb7d84f4cc6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat2x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L16240)

  **Call shape [`glmc_mat2x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L16240):**

  ```lm2
  math.linear\cglm\glmc_mat2x4_mulv(input_m input_v input_dest)
  ```

  **C implementation:** [mat2x4.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x4.c&lang=en#line-37)

  Source: [mat2x4.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x4.h&lang=en#line-34) · [LMX adapter: math.lm2:16232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16232) · [mat2x4.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x4.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a9cf2a3b7153ef35).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat2x4_scale`](../../docs/core_catalog/bindings/math.lm2#L16181)

  **Call shape [`glmc_mat2x4_scale`](../../docs/core_catalog/bindings/math.lm2#L16181):**

  ```lm2
  math.linear\cglm\glmc_mat2x4_scale(input_m input_s)
  ```

  **C implementation:** [mat2x4.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x4.c&lang=en#line-49)

  Source: [mat2x4.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x4.h&lang=en#line-42) · [LMX adapter: math.lm2:16175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16175) · [mat2x4.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x4.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_26f0c13ff2cb0419).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat2x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L16199)

  **Call shape [`glmc_mat2x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L16199):**

  ```lm2
  math.linear\cglm\glmc_mat2x4_transpose(input_src input_dest)
  ```

  **C implementation:** [mat2x4.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x4.c&lang=en#line-43)

  Source: [mat2x4.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x4.h&lang=en#line-38) · [LMX adapter: math.lm2:16193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16193) · [mat2x4.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x4.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d55d065dede6b89b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat2x4_zero`](../../docs/core_catalog/bindings/math.lm2#L12236)

  **Call shape [`glmc_mat2x4_zero`](../../docs/core_catalog/bindings/math.lm2#L12236):**

  ```lm2
  math.linear\cglm\glmc_mat2x4_zero(input_m)
  ```

  **C implementation:** [mat2x4.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x4.c&lang=en#line-19)

  Source: [mat2x4.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x4.h&lang=en#line-22) · [LMX adapter: math.lm2:12232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12232) · [mat2x4.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x4.h&lang=en#line-22) · [LMX adapter: math.lm2:12232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12232)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4043c6d4619ee746).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat3x2_copy`](../../docs/core_catalog/bindings/math.lm2#L12548)

  **Call shape [`glmc_mat3x2_copy`](../../docs/core_catalog/bindings/math.lm2#L12548):**

  ```lm2
  math.linear\cglm\glmc_mat3x2_copy(input_src input_dest)
  ```

  **C implementation:** [mat3x2.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x2.c&lang=en#line-13)

  Source: [mat3x2.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x2.h&lang=en#line-18) · [LMX adapter: math.lm2:12543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12543) · [mat3x2.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x2.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b2ac8bef7b055f18).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat3x2_make`](../../docs/core_catalog/bindings/math.lm2#L13459)

  **Call shape [`glmc_mat3x2_make`](../../docs/core_catalog/bindings/math.lm2#L13459):**

  ```lm2
  math.linear\cglm\glmc_mat3x2_make(input_src input_dest)
  ```

  **C implementation:** [mat3x2.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x2.c&lang=en#line-25)

  Source: [mat3x2.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x2.h&lang=en#line-26) · [LMX adapter: math.lm2:13453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13453) · [mat3x2.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x2.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d011905d742796c6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat3x2_mul`](../../docs/core_catalog/bindings/math.lm2#L16911)

  **Call shape [`glmc_mat3x2_mul`](../../docs/core_catalog/bindings/math.lm2#L16911):**

  ```lm2
  math.linear\cglm\glmc_mat3x2_mul(input_m1 input_m2 input_dest)
  ```

  **C implementation:** [mat3x2.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x2.c&lang=en#line-31)

  Source: [mat3x2.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x2.h&lang=en#line-30) · [LMX adapter: math.lm2:16903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16903) · [mat3x2.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x2.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e471ed098ed32b06).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat3x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L16932)

  **Call shape [`glmc_mat3x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L16932):**

  ```lm2
  math.linear\cglm\glmc_mat3x2_mulv(input_m input_v input_dest)
  ```

  **C implementation:** [mat3x2.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x2.c&lang=en#line-37)

  Source: [mat3x2.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x2.h&lang=en#line-34) · [LMX adapter: math.lm2:16924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16924) · [mat3x2.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x2.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f6bc94be61280169).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat3x2_scale`](../../docs/core_catalog/bindings/math.lm2#L16873)

  **Call shape [`glmc_mat3x2_scale`](../../docs/core_catalog/bindings/math.lm2#L16873):**

  ```lm2
  math.linear\cglm\glmc_mat3x2_scale(input_m input_s)
  ```

  **C implementation:** [mat3x2.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x2.c&lang=en#line-49)

  Source: [mat3x2.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x2.h&lang=en#line-42) · [LMX adapter: math.lm2:16867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16867) · [mat3x2.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x2.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_27bb171056f57dae).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat3x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L16891)

  **Call shape [`glmc_mat3x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L16891):**

  ```lm2
  math.linear\cglm\glmc_mat3x2_transpose(input_src input_dest)
  ```

  **C implementation:** [mat3x2.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x2.c&lang=en#line-43)

  Source: [mat3x2.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x2.h&lang=en#line-38) · [LMX adapter: math.lm2:16885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16885) · [mat3x2.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x2.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b1ff72f0b4bc9f37).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat3x2_zero`](../../docs/core_catalog/bindings/math.lm2#L12533)

  **Call shape [`glmc_mat3x2_zero`](../../docs/core_catalog/bindings/math.lm2#L12533):**

  ```lm2
  math.linear\cglm\glmc_mat3x2_zero(input_m)
  ```

  **C implementation:** [mat3x2.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x2.c&lang=en#line-19)

  Source: [mat3x2.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x2.h&lang=en#line-22) · [LMX adapter: math.lm2:12529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12529) · [mat3x2.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x2.h&lang=en#line-22) · [LMX adapter: math.lm2:12529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12529)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_84abc867bf421ce9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat3x4_copy`](../../docs/core_catalog/bindings/math.lm2#L12613)

  **Call shape [`glmc_mat3x4_copy`](../../docs/core_catalog/bindings/math.lm2#L12613):**

  ```lm2
  math.linear\cglm\glmc_mat3x4_copy(input_src input_dest)
  ```

  **C implementation:** [mat3x4.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x4.c&lang=en#line-13)

  Source: [mat3x4.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x4.h&lang=en#line-18) · [LMX adapter: math.lm2:12608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12608) · [mat3x4.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x4.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0c5ccd630d095aec).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat3x4_make`](../../docs/core_catalog/bindings/math.lm2#L13477)

  **Call shape [`glmc_mat3x4_make`](../../docs/core_catalog/bindings/math.lm2#L13477):**

  ```lm2
  math.linear\cglm\glmc_mat3x4_make(input_src input_dest)
  ```

  **C implementation:** [mat3x4.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x4.c&lang=en#line-25)

  Source: [mat3x4.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x4.h&lang=en#line-26) · [LMX adapter: math.lm2:13471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13471) · [mat3x4.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x4.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_addf70237b710827).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat3x4_mul`](../../docs/core_catalog/bindings/math.lm2#L17029)

  **Call shape [`glmc_mat3x4_mul`](../../docs/core_catalog/bindings/math.lm2#L17029):**

  ```lm2
  math.linear\cglm\glmc_mat3x4_mul(input_m1 input_m2 input_dest)
  ```

  **C implementation:** [mat3x4.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x4.c&lang=en#line-31)

  Source: [mat3x4.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x4.h&lang=en#line-30) · [LMX adapter: math.lm2:17021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17021) · [mat3x4.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x4.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2fb7ecc1b0d45f51).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat3x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L17050)

  **Call shape [`glmc_mat3x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L17050):**

  ```lm2
  math.linear\cglm\glmc_mat3x4_mulv(input_m input_v input_dest)
  ```

  **C implementation:** [mat3x4.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x4.c&lang=en#line-37)

  Source: [mat3x4.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x4.h&lang=en#line-34) · [LMX adapter: math.lm2:17042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17042) · [mat3x4.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x4.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a5c2885b99079cc7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat3x4_scale`](../../docs/core_catalog/bindings/math.lm2#L16991)

  **Call shape [`glmc_mat3x4_scale`](../../docs/core_catalog/bindings/math.lm2#L16991):**

  ```lm2
  math.linear\cglm\glmc_mat3x4_scale(input_m input_s)
  ```

  **C implementation:** [mat3x4.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x4.c&lang=en#line-49)

  Source: [mat3x4.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x4.h&lang=en#line-42) · [LMX adapter: math.lm2:16985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16985) · [mat3x4.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x4.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_add4aca5f17ab9c1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat3x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L17009)

  **Call shape [`glmc_mat3x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L17009):**

  ```lm2
  math.linear\cglm\glmc_mat3x4_transpose(input_src input_dest)
  ```

  **C implementation:** [mat3x4.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x4.c&lang=en#line-43)

  Source: [mat3x4.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x4.h&lang=en#line-38) · [LMX adapter: math.lm2:17003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17003) · [mat3x4.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x4.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4ecd1f023ffcff76).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat3x4_zero`](../../docs/core_catalog/bindings/math.lm2#L12598)

  **Call shape [`glmc_mat3x4_zero`](../../docs/core_catalog/bindings/math.lm2#L12598):**

  ```lm2
  math.linear\cglm\glmc_mat3x4_zero(input_m)
  ```

  **C implementation:** [mat3x4.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x4.c&lang=en#line-19)

  Source: [mat3x4.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x4.h&lang=en#line-22) · [LMX adapter: math.lm2:12594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12594) · [mat3x4.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x4.h&lang=en#line-22) · [LMX adapter: math.lm2:12594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12594)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_57ddd417430eabc6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat4x2_copy`](../../docs/core_catalog/bindings/math.lm2#L13282)

  **Call shape [`glmc_mat4x2_copy`](../../docs/core_catalog/bindings/math.lm2#L13282):**

  ```lm2
  math.linear\cglm\glmc_mat4x2_copy(input_src input_dest)
  ```

  **C implementation:** [mat4x2.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x2.c&lang=en#line-13)

  Source: [mat4x2.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x2.h&lang=en#line-18) · [LMX adapter: math.lm2:13277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13277) · [mat4x2.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x2.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_256c6bc471282264).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat4x2_make`](../../docs/core_catalog/bindings/math.lm2#L13513)

  **Call shape [`glmc_mat4x2_make`](../../docs/core_catalog/bindings/math.lm2#L13513):**

  ```lm2
  math.linear\cglm\glmc_mat4x2_make(input_src input_dest)
  ```

  **C implementation:** [mat4x2.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x2.c&lang=en#line-25)

  Source: [mat4x2.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x2.h&lang=en#line-26) · [LMX adapter: math.lm2:13507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13507) · [mat4x2.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x2.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b4b06746283ae183).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat4x2_mul`](../../docs/core_catalog/bindings/math.lm2#L19693)

  **Call shape [`glmc_mat4x2_mul`](../../docs/core_catalog/bindings/math.lm2#L19693):**

  ```lm2
  math.linear\cglm\glmc_mat4x2_mul(input_m1 input_m2 input_dest)
  ```

  **C implementation:** [mat4x2.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x2.c&lang=en#line-31)

  Source: [mat4x2.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x2.h&lang=en#line-30) · [LMX adapter: math.lm2:19685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19685) · [mat4x2.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x2.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fb841791ecfc10af).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat4x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L19714)

  **Call shape [`glmc_mat4x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L19714):**

  ```lm2
  math.linear\cglm\glmc_mat4x2_mulv(input_m input_v input_dest)
  ```

  **C implementation:** [mat4x2.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x2.c&lang=en#line-37)

  Source: [mat4x2.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x2.h&lang=en#line-34) · [LMX adapter: math.lm2:19706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19706) · [mat4x2.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x2.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8c6e854fe796cf6f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat4x2_scale`](../../docs/core_catalog/bindings/math.lm2#L19651)

  **Call shape [`glmc_mat4x2_scale`](../../docs/core_catalog/bindings/math.lm2#L19651):**

  ```lm2
  math.linear\cglm\glmc_mat4x2_scale(input_m input_s)
  ```

  **C implementation:** [mat4x2.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x2.c&lang=en#line-49)

  Source: [mat4x2.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x2.h&lang=en#line-42) · [LMX adapter: math.lm2:19645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19645) · [mat4x2.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x2.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_760b770845e3bd8f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat4x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L19680)

  **Call shape [`glmc_mat4x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L19680):**

  ```lm2
  math.linear\cglm\glmc_mat4x2_transpose(input_src input_dest)
  ```

  **C implementation:** [mat4x2.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x2.c&lang=en#line-43)

  Source: [mat4x2.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x2.h&lang=en#line-38) · [LMX adapter: math.lm2:19674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19674) · [mat4x2.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x2.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_04511c863dd9bd21).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat4x2_zero`](../../docs/core_catalog/bindings/math.lm2#L13267)

  **Call shape [`glmc_mat4x2_zero`](../../docs/core_catalog/bindings/math.lm2#L13267):**

  ```lm2
  math.linear\cglm\glmc_mat4x2_zero(input_m)
  ```

  **C implementation:** [mat4x2.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x2.c&lang=en#line-19)

  Source: [mat4x2.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x2.h&lang=en#line-22) · [LMX adapter: math.lm2:13263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13263) · [mat4x2.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x2.h&lang=en#line-22) · [LMX adapter: math.lm2:13263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13263)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e16ad93b3d68f4ea).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat4x3_copy`](../../docs/core_catalog/bindings/math.lm2#L13347)

  **Call shape [`glmc_mat4x3_copy`](../../docs/core_catalog/bindings/math.lm2#L13347):**

  ```lm2
  math.linear\cglm\glmc_mat4x3_copy(input_src input_dest)
  ```

  **C implementation:** [mat4x3.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x3.c&lang=en#line-13)

  Source: [mat4x3.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x3.h&lang=en#line-18) · [LMX adapter: math.lm2:13342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13342) · [mat4x3.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x3.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_baadb54ca976da8e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat4x3_make`](../../docs/core_catalog/bindings/math.lm2#L13531)

  **Call shape [`glmc_mat4x3_make`](../../docs/core_catalog/bindings/math.lm2#L13531):**

  ```lm2
  math.linear\cglm\glmc_mat4x3_make(input_src input_dest)
  ```

  **C implementation:** [mat4x3.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x3.c&lang=en#line-25)

  Source: [mat4x3.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x3.h&lang=en#line-26) · [LMX adapter: math.lm2:13525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13525) · [mat4x3.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x3.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9fd873cba96338ef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat4x3_mul`](../../docs/core_catalog/bindings/math.lm2#L19811)

  **Call shape [`glmc_mat4x3_mul`](../../docs/core_catalog/bindings/math.lm2#L19811):**

  ```lm2
  math.linear\cglm\glmc_mat4x3_mul(input_m1 input_m2 input_dest)
  ```

  **C implementation:** [mat4x3.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x3.c&lang=en#line-31)

  Source: [mat4x3.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x3.h&lang=en#line-30) · [LMX adapter: math.lm2:19803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19803) · [mat4x3.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x3.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6dc8596a9fdbc404).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat4x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L19832)

  **Call shape [`glmc_mat4x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L19832):**

  ```lm2
  math.linear\cglm\glmc_mat4x3_mulv(input_m input_v input_dest)
  ```

  **C implementation:** [mat4x3.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x3.c&lang=en#line-37)

  Source: [mat4x3.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x3.h&lang=en#line-34) · [LMX adapter: math.lm2:19824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19824) · [mat4x3.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x3.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5f18bce21b2bd967).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat4x3_scale`](../../docs/core_catalog/bindings/math.lm2#L19773)

  **Call shape [`glmc_mat4x3_scale`](../../docs/core_catalog/bindings/math.lm2#L19773):**

  ```lm2
  math.linear\cglm\glmc_mat4x3_scale(input_m input_s)
  ```

  **C implementation:** [mat4x3.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x3.c&lang=en#line-49)

  Source: [mat4x3.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x3.h&lang=en#line-42) · [LMX adapter: math.lm2:19767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19767) · [mat4x3.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x3.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ba4caad737f6e512).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat4x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L19791)

  **Call shape [`glmc_mat4x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L19791):**

  ```lm2
  math.linear\cglm\glmc_mat4x3_transpose(input_src input_dest)
  ```

  **C implementation:** [mat4x3.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x3.c&lang=en#line-43)

  Source: [mat4x3.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x3.h&lang=en#line-38) · [LMX adapter: math.lm2:19785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19785) · [mat4x3.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x3.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b157181eec73afb1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat4x3_zero`](../../docs/core_catalog/bindings/math.lm2#L13332)

  **Call shape [`glmc_mat4x3_zero`](../../docs/core_catalog/bindings/math.lm2#L13332):**

  ```lm2
  math.linear\cglm\glmc_mat4x3_zero(input_m)
  ```

  **C implementation:** [mat4x3.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x3.c&lang=en#line-19)

  Source: [mat4x3.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x3.h&lang=en#line-22) · [LMX adapter: math.lm2:13328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13328) · [mat4x3.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x3.h&lang=en#line-22) · [LMX adapter: math.lm2:13328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13328)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d19effaa0c0c35bb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat2x3_`](../../docs/core_catalog/bindings/math.lm2#L29521)

  Zero out the mat2x3s (dest).

  **Result:** [out] dest constructed mat2x3s from raw pointer

  **Call shape [`glms_mat2x3_`](../../docs/core_catalog/bindings/math.lm2#L29521):**

  ```lm2
  math.linear\cglm\glms_mat2x3_(input_arg1)
  ```

  <a id="worked-capi_2fba5cb08feb3572"></a>
  **LMX example · `glms_mat2x3_`**

  Collect the inputs of `glms_mat2x3_` in one method description.

  ```lm2
  ReadGlmsMat2x3:
      math.linear\cglm\zero: inputZero1
      return: math.linear\cglm\mat2x3s
      run:
          return: math.linear\cglm\glms_mat2x3_(inputZero1)
  ```

  Calling `run` yields a `mat2x3s` value that another method of the same input type can receive.

  <details>
  <summary>Implementation in header — source variants (6)</summary>

  - [mat2x3.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-44) · [LMX adapter: math.lm2:29513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29513)
  - [mat2x3.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-58) · [LMX adapter: math.lm2:29513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29513)
  - [mat2x3.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-77) · [LMX adapter: math.lm2:29513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29513)
  - [mat2x3.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-92) · [LMX adapter: math.lm2:29513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29513)
  - [mat2x3.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-106) · [LMX adapter: math.lm2:29513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29513)
  - [mat2x3.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-120) · [LMX adapter: math.lm2:29513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29513)

  </details>

  Source: [mat2x3.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-37) · [LMX adapter: math.lm2:29513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29513) · [mat2x3.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-44) · [LMX adapter: math.lm2:29513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29513)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2fba5cb08feb3572).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat2x3_make`](../../docs/core_catalog/bindings/math.lm2#L8918)

  **Call shape [`glms_mat2x3_make`](../../docs/core_catalog/bindings/math.lm2#L8918):**

  ```lm2
  math.linear\cglm\glms_mat2x3_make(input_src)
  ```

  **Implementation in header:** [mat2x3.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-58) · [LMX adapter: math.lm2:8912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8912)

  Source: [mat2x3.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-58) · [LMX adapter: math.lm2:8912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8912) · [mat2x3.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-53) · [LMX adapter: math.lm2:8912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8912)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_84829b9925b8b4f2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat2x3_mul`](../../docs/core_catalog/bindings/math.lm2#L16156)

  **Call shape [`glms_mat2x3_mul`](../../docs/core_catalog/bindings/math.lm2#L16156):**

  ```lm2
  math.linear\cglm\glms_mat2x3_mul(input_m1 input_m2)
  ```

  **Implementation in header:** [mat2x3.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-77) · [LMX adapter: math.lm2:16148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16148)

  Source: [mat2x3.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-77) · [LMX adapter: math.lm2:16148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16148) · [mat2x3.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-71) · [LMX adapter: math.lm2:16148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16148)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_634eb09ae5e2d1ac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat2x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L16170)

  **Call shape [`glms_mat2x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L16170):**

  ```lm2
  math.linear\cglm\glms_mat2x3_mulv(input_m input_v)
  ```

  **Implementation in header:** [mat2x3.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-92) · [LMX adapter: math.lm2:16161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16161)

  Source: [mat2x3.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-92) · [LMX adapter: math.lm2:16161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16161) · [mat2x3.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-86) · [LMX adapter: math.lm2:16161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16161)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e635315e29362abd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat2x3_scale`](../../docs/core_catalog/bindings/math.lm2#L16143)

  **Call shape [`glms_mat2x3_scale`](../../docs/core_catalog/bindings/math.lm2#L16143):**

  ```lm2
  math.linear\cglm\glms_mat2x3_scale(input_m input_s)
  ```

  **Implementation in header:** [mat2x3.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-120) · [LMX adapter: math.lm2:16135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16135)

  Source: [mat2x3.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-120) · [LMX adapter: math.lm2:16135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16135) · [mat2x3.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-115) · [LMX adapter: math.lm2:16135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16135)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_997c46ee11c6574c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat2x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L12215)

  **Call shape [`glms_mat2x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L12215):**

  ```lm2
  math.linear\cglm\glms_mat2x3_transpose(input_m)
  ```

  **Implementation in header:** [mat2x3.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-106) · [LMX adapter: math.lm2:12210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12210)

  Source: [mat2x3.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-106) · [LMX adapter: math.lm2:12210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12210) · [mat2x3.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-101) · [LMX adapter: math.lm2:12210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12210)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2993c779352e2ef0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat2x3_zero`](../../docs/core_catalog/bindings/math.lm2#L24418)

  **Call shape [`glms_mat2x3_zero`](../../docs/core_catalog/bindings/math.lm2#L24418):**

  ```lm2
  math.linear\cglm\glms_mat2x3_zero()
  ```

  **Implementation in header:** [mat2x3.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-44) · [LMX adapter: math.lm2:24413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24413)

  Source: [mat2x3.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-44) · [LMX adapter: math.lm2:24413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24413)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a665571595026521).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat2x4_`](../../docs/core_catalog/bindings/math.lm2#L29533)

  Zero out the mat2x4s (dest).

  **Result:** [out] dest constructed mat2x4s from raw pointer

  **Call shape [`glms_mat2x4_`](../../docs/core_catalog/bindings/math.lm2#L29533):**

  ```lm2
  math.linear\cglm\glms_mat2x4_(input_arg1)
  ```

  <details>
  <summary>Implementation in header — source variants (6)</summary>

  - [mat2x4.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-44) · [LMX adapter: math.lm2:29525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29525)
  - [mat2x4.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-58) · [LMX adapter: math.lm2:29525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29525)
  - [mat2x4.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-77) · [LMX adapter: math.lm2:29525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29525)
  - [mat2x4.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-92) · [LMX adapter: math.lm2:29525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29525)
  - [mat2x4.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-106) · [LMX adapter: math.lm2:29525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29525)
  - [mat2x4.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-120) · [LMX adapter: math.lm2:29525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29525)

  </details>

  Source: [mat2x4.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-37) · [LMX adapter: math.lm2:29525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29525) · [mat2x4.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-44) · [LMX adapter: math.lm2:29525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29525)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dd025df74f4567f6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat2x4_make`](../../docs/core_catalog/bindings/math.lm2#L8928)

  **Call shape [`glms_mat2x4_make`](../../docs/core_catalog/bindings/math.lm2#L8928):**

  ```lm2
  math.linear\cglm\glms_mat2x4_make(input_src)
  ```

  **Implementation in header:** [mat2x4.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-58) · [LMX adapter: math.lm2:8922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8922)

  Source: [mat2x4.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-58) · [LMX adapter: math.lm2:8922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8922) · [mat2x4.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-53) · [LMX adapter: math.lm2:8922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8922)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0bb9a4b907e1f232).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat2x4_mul`](../../docs/core_catalog/bindings/math.lm2#L16274)

  **Call shape [`glms_mat2x4_mul`](../../docs/core_catalog/bindings/math.lm2#L16274):**

  ```lm2
  math.linear\cglm\glms_mat2x4_mul(input_m1 input_m2)
  ```

  **Implementation in header:** [mat2x4.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-77) · [LMX adapter: math.lm2:16266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16266)

  Source: [mat2x4.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-77) · [LMX adapter: math.lm2:16266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16266) · [mat2x4.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-71) · [LMX adapter: math.lm2:16266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16266)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9f6f1e7d731cbd2b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat2x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L16288)

  **Call shape [`glms_mat2x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L16288):**

  ```lm2
  math.linear\cglm\glms_mat2x4_mulv(input_m input_v)
  ```

  **Implementation in header:** [mat2x4.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-92) · [LMX adapter: math.lm2:16279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16279)

  Source: [mat2x4.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-92) · [LMX adapter: math.lm2:16279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16279) · [mat2x4.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-86) · [LMX adapter: math.lm2:16279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16279)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b1e7b55e3cfe31f6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat2x4_scale`](../../docs/core_catalog/bindings/math.lm2#L16261)

  **Call shape [`glms_mat2x4_scale`](../../docs/core_catalog/bindings/math.lm2#L16261):**

  ```lm2
  math.linear\cglm\glms_mat2x4_scale(input_m input_s)
  ```

  **Implementation in header:** [mat2x4.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-120) · [LMX adapter: math.lm2:16253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16253)

  Source: [mat2x4.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-120) · [LMX adapter: math.lm2:16253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16253) · [mat2x4.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-115) · [LMX adapter: math.lm2:16253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16253)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_198d683dd42315f0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat2x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L12280)

  **Call shape [`glms_mat2x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L12280):**

  ```lm2
  math.linear\cglm\glms_mat2x4_transpose(input_m)
  ```

  **Implementation in header:** [mat2x4.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-106) · [LMX adapter: math.lm2:12275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12275)

  Source: [mat2x4.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-106) · [LMX adapter: math.lm2:12275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12275) · [mat2x4.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-101) · [LMX adapter: math.lm2:12275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12275)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3c16c5c5b8326a6b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat2x4_zero`](../../docs/core_catalog/bindings/math.lm2#L24426)

  **Call shape [`glms_mat2x4_zero`](../../docs/core_catalog/bindings/math.lm2#L24426):**

  ```lm2
  math.linear\cglm\glms_mat2x4_zero()
  ```

  **Implementation in header:** [mat2x4.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-44) · [LMX adapter: math.lm2:24421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24421)

  Source: [mat2x4.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-44) · [LMX adapter: math.lm2:24421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24421)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3fe44f7c64efd8ea).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat3x2_`](../../docs/core_catalog/bindings/math.lm2#L29545)

  Zero out the mat3x2s (dest).

  **Result:** [out] dest constructed mat3x2s from raw pointer

  **Call shape [`glms_mat3x2_`](../../docs/core_catalog/bindings/math.lm2#L29545):**

  ```lm2
  math.linear\cglm\glms_mat3x2_(input_arg1)
  ```

  <details>
  <summary>Implementation in header — source variants (6)</summary>

  - [mat3x2.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-44) · [LMX adapter: math.lm2:29537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29537)
  - [mat3x2.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-58) · [LMX adapter: math.lm2:29537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29537)
  - [mat3x2.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-77) · [LMX adapter: math.lm2:29537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29537)
  - [mat3x2.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-92) · [LMX adapter: math.lm2:29537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29537)
  - [mat3x2.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-106) · [LMX adapter: math.lm2:29537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29537)
  - [mat3x2.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-120) · [LMX adapter: math.lm2:29537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29537)

  </details>

  Source: [mat3x2.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-37) · [LMX adapter: math.lm2:29537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29537) · [mat3x2.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-44) · [LMX adapter: math.lm2:29537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29537)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3483386b2e3c6113).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat3x2_make`](../../docs/core_catalog/bindings/math.lm2#L8948)

  **Call shape [`glms_mat3x2_make`](../../docs/core_catalog/bindings/math.lm2#L8948):**

  ```lm2
  math.linear\cglm\glms_mat3x2_make(input_src)
  ```

  **Implementation in header:** [mat3x2.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-58) · [LMX adapter: math.lm2:8942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8942)

  Source: [mat3x2.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-58) · [LMX adapter: math.lm2:8942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8942) · [mat3x2.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-53) · [LMX adapter: math.lm2:8942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8942)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dadb2d5d8b974f0b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat3x2_mul`](../../docs/core_catalog/bindings/math.lm2#L16966)

  **Call shape [`glms_mat3x2_mul`](../../docs/core_catalog/bindings/math.lm2#L16966):**

  ```lm2
  math.linear\cglm\glms_mat3x2_mul(input_m1 input_m2)
  ```

  **Implementation in header:** [mat3x2.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-77) · [LMX adapter: math.lm2:16958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16958)

  Source: [mat3x2.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-77) · [LMX adapter: math.lm2:16958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16958) · [mat3x2.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-71) · [LMX adapter: math.lm2:16958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16958)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1bdfb2ca5a387303).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat3x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L16980)

  **Call shape [`glms_mat3x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L16980):**

  ```lm2
  math.linear\cglm\glms_mat3x2_mulv(input_m input_v)
  ```

  **Implementation in header:** [mat3x2.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-92) · [LMX adapter: math.lm2:16971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16971)

  Source: [mat3x2.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-92) · [LMX adapter: math.lm2:16971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16971) · [mat3x2.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-86) · [LMX adapter: math.lm2:16971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16971)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2ef6b28a7bf2b50d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat3x2_scale`](../../docs/core_catalog/bindings/math.lm2#L16953)

  **Call shape [`glms_mat3x2_scale`](../../docs/core_catalog/bindings/math.lm2#L16953):**

  ```lm2
  math.linear\cglm\glms_mat3x2_scale(input_m input_s)
  ```

  **Implementation in header:** [mat3x2.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-120) · [LMX adapter: math.lm2:16945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16945)

  Source: [mat3x2.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-120) · [LMX adapter: math.lm2:16945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16945) · [mat3x2.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-115) · [LMX adapter: math.lm2:16945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16945)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b18a089d1631b607).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat3x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L12577)

  **Call shape [`glms_mat3x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L12577):**

  ```lm2
  math.linear\cglm\glms_mat3x2_transpose(input_m)
  ```

  **Implementation in header:** [mat3x2.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-106) · [LMX adapter: math.lm2:12572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12572)

  Source: [mat3x2.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-106) · [LMX adapter: math.lm2:12572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12572) · [mat3x2.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-101) · [LMX adapter: math.lm2:12572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12572)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_771fe2fd9622ed9f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat3x2_zero`](../../docs/core_catalog/bindings/math.lm2#L24447)

  **Call shape [`glms_mat3x2_zero`](../../docs/core_catalog/bindings/math.lm2#L24447):**

  ```lm2
  math.linear\cglm\glms_mat3x2_zero()
  ```

  **Implementation in header:** [mat3x2.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-44) · [LMX adapter: math.lm2:24442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24442)

  Source: [mat3x2.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-44) · [LMX adapter: math.lm2:24442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24442)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1f4bfedf79873f71).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat3x4_`](../../docs/core_catalog/bindings/math.lm2#L29557)

  Zero out the mat3x4s (dest).

  **Result:** [out] dest constructed mat3x4s from raw pointer

  **Call shape [`glms_mat3x4_`](../../docs/core_catalog/bindings/math.lm2#L29557):**

  ```lm2
  math.linear\cglm\glms_mat3x4_(input_arg1)
  ```

  <details>
  <summary>Implementation in header — source variants (6)</summary>

  - [mat3x4.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-44) · [LMX adapter: math.lm2:29549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29549)
  - [mat3x4.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-58) · [LMX adapter: math.lm2:29549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29549)
  - [mat3x4.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-77) · [LMX adapter: math.lm2:29549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29549)
  - [mat3x4.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-92) · [LMX adapter: math.lm2:29549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29549)
  - [mat3x4.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-106) · [LMX adapter: math.lm2:29549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29549)
  - [mat3x4.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-120) · [LMX adapter: math.lm2:29549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29549)

  </details>

  Source: [mat3x4.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-37) · [LMX adapter: math.lm2:29549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29549) · [mat3x4.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-44) · [LMX adapter: math.lm2:29549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29549)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6c09758f8503a8b5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat3x4_make`](../../docs/core_catalog/bindings/math.lm2#L8958)

  **Call shape [`glms_mat3x4_make`](../../docs/core_catalog/bindings/math.lm2#L8958):**

  ```lm2
  math.linear\cglm\glms_mat3x4_make(input_src)
  ```

  **Implementation in header:** [mat3x4.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-58) · [LMX adapter: math.lm2:8952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8952)

  Source: [mat3x4.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-58) · [LMX adapter: math.lm2:8952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8952) · [mat3x4.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-53) · [LMX adapter: math.lm2:8952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8952)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fb680123d07095ce).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat3x4_mul`](../../docs/core_catalog/bindings/math.lm2#L17084)

  **Call shape [`glms_mat3x4_mul`](../../docs/core_catalog/bindings/math.lm2#L17084):**

  ```lm2
  math.linear\cglm\glms_mat3x4_mul(input_m1 input_m2)
  ```

  **Implementation in header:** [mat3x4.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-77) · [LMX adapter: math.lm2:17076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17076)

  Source: [mat3x4.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-77) · [LMX adapter: math.lm2:17076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17076) · [mat3x4.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-71) · [LMX adapter: math.lm2:17076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17076)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_70c3a7b385e6bcdd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat3x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L17098)

  **Call shape [`glms_mat3x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L17098):**

  ```lm2
  math.linear\cglm\glms_mat3x4_mulv(input_m input_v)
  ```

  **Implementation in header:** [mat3x4.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-92) · [LMX adapter: math.lm2:17089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17089)

  Source: [mat3x4.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-92) · [LMX adapter: math.lm2:17089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17089) · [mat3x4.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-86) · [LMX adapter: math.lm2:17089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17089)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8eff33c6a705017e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat3x4_scale`](../../docs/core_catalog/bindings/math.lm2#L17071)

  **Call shape [`glms_mat3x4_scale`](../../docs/core_catalog/bindings/math.lm2#L17071):**

  ```lm2
  math.linear\cglm\glms_mat3x4_scale(input_m input_s)
  ```

  **Implementation in header:** [mat3x4.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-120) · [LMX adapter: math.lm2:17063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17063)

  Source: [mat3x4.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-120) · [LMX adapter: math.lm2:17063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17063) · [mat3x4.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-115) · [LMX adapter: math.lm2:17063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17063)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9a493b7a4608f490).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat3x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L12642)

  **Call shape [`glms_mat3x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L12642):**

  ```lm2
  math.linear\cglm\glms_mat3x4_transpose(input_m)
  ```

  **Implementation in header:** [mat3x4.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-106) · [LMX adapter: math.lm2:12637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12637)

  Source: [mat3x4.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-106) · [LMX adapter: math.lm2:12637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12637) · [mat3x4.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-101) · [LMX adapter: math.lm2:12637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12637)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_58204f49ab9b778b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat3x4_zero`](../../docs/core_catalog/bindings/math.lm2#L24455)

  **Call shape [`glms_mat3x4_zero`](../../docs/core_catalog/bindings/math.lm2#L24455):**

  ```lm2
  math.linear\cglm\glms_mat3x4_zero()
  ```

  **Implementation in header:** [mat3x4.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-44) · [LMX adapter: math.lm2:24450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24450)

  Source: [mat3x4.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-44) · [LMX adapter: math.lm2:24450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24450)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b00ddf40906be4d0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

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

- [`math.linear\mat3_applesimd`](../../docs/core_catalog/bindings/math.lm2#L12353)

  converts mat3 to Apple's simd type simd_float3x3

  **Result:** simd_float3x3

  **Call shape [`glm_mat3_applesimd`](../../docs/core_catalog/bindings/math.lm2#L12353):**

  ```lm2
  math.linear\cglm\mat3_applesimd(input_m)
  ```

  **Implementation in header:** [applesimd.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=en#line-57) · [LMX adapter: math.lm2:12346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12346)

  Source: [applesimd.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=en#line-51) · [LMX adapter: math.lm2:12346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12346) · [applesimd.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=en#line-57) · [LMX adapter: math.lm2:12346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12346)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9acce645af0b2a93).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat3_copy`](../../docs/core_catalog/bindings/math.lm2#L12390)

  copy all members of [mat] to [dest]

  **Call shape [`glm_mat3_copy`](../../docs/core_catalog/bindings/math.lm2#L12390):**

  ```lm2
  math.linear\cglm\mat3_copy(input_mat input_dest)
  ```

  **Implementation in header:** [mat3.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-74) · [LMX adapter: math.lm2:12371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12371)

  Source: [mat3.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-66) · [LMX adapter: math.lm2:12371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12371) · [mat3.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-74) · [LMX adapter: math.lm2:12371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12371)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6ce61dc967183e84).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat3_det`](../../docs/core_catalog/bindings/math.lm2#L12413)

  mat3 determinant

  **Result:** determinant

  **Call shape [`glm_mat3_det`](../../docs/core_catalog/bindings/math.lm2#L12413):**

  ```lm2
  math.linear\cglm\mat3_det(input_mat)
  ```

  <a id="worked-capi_d3d43c982222d916"></a>
  **LMX example · `glm_mat3_det`**

  Measure how far the result of `mat3_det` lies from `reference`.

  ```lm2
  float: observed := math.linear\cglm\mat3_det(mat), difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **Implementation in header:** [mat3.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-333) · [LMX adapter: math.lm2:12401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12401)

  Source: [mat3.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-324) · [LMX adapter: math.lm2:12401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12401) · [mat3.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-333) · [LMX adapter: math.lm2:12401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12401)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d3d43c982222d916).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat3_identity`](../../docs/core_catalog/bindings/math.lm2#L12433)

  make given matrix identity. It is identical with below, but it is more easy to do that with this func especially for members e.g. glm_mat3_identity(aStruct->aMatrix);

  **Upstream example:**

  ```c
  glm_mat3_copy(GLM_MAT3_IDENTITY, mat); // C only

  // or
  mat3 mat = GLM_MAT3_IDENTITY_INIT;
  ```

  **Call shape [`glm_mat3_identity`](../../docs/core_catalog/bindings/math.lm2#L12433):**

  ```lm2
  math.linear\cglm\mat3_identity(input_mat)
  ```

  **Implementation in header:** [mat3.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-104) · [LMX adapter: math.lm2:12417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12417)

  Source: [mat3.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-88) · [LMX adapter: math.lm2:12417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12417) · [mat3.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-104) · [LMX adapter: math.lm2:12417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12417)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bf24e4ec330d3006).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat3_identity_array`](../../docs/core_catalog/bindings/math.lm2#L16528)

  make given matrix array's each element identity matrix

  **Call shape [`glm_mat3_identity_array`](../../docs/core_catalog/bindings/math.lm2#L16528):**

  ```lm2
  math.linear\cglm\mat3_identity_array(input_mat input_count)
  ```

  **Implementation in header:** [mat3.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-119) · [LMX adapter: math.lm2:16515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16515)

  Source: [mat3.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-109) · [LMX adapter: math.lm2:16515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16515) · [mat3.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-119) · [LMX adapter: math.lm2:16515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16515)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_950b38fadf8067de).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat3_inv`](../../docs/core_catalog/bindings/math.lm2#L12397)

  inverse mat3 and store in dest

  **Call shape [`glm_mat3_inv`](../../docs/core_catalog/bindings/math.lm2#L12397):**

  ```lm2
  math.linear\cglm\mat3_inv(input_mat input_dest)
  ```

  **Implementation in header:** [mat3.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-349) · [LMX adapter: math.lm2:12371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12371)

  Source: [mat3.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-341) · [LMX adapter: math.lm2:12371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12371) · [mat3.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-349) · [LMX adapter: math.lm2:12371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12371)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_36557cec6e5871ba).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat3_make`](../../docs/core_catalog/bindings/math.lm2#L13448)

  Create mat3 matrix from pointer

  **Call shape [`glm_mat3_make`](../../docs/core_catalog/bindings/math.lm2#L13448):**

  ```lm2
  math.linear\cglm\mat3_make(input_src input_dest)
  ```

  **Implementation in header:** [mat3.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-438) · [LMX adapter: math.lm2:13435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13435)

  Source: [mat3.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-430) · [LMX adapter: math.lm2:13435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13435) · [mat3.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-438) · [LMX adapter: math.lm2:13435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13435)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d998470c48b8040c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat3_mul`](../../docs/core_catalog/bindings/math.lm2#L12311)

  multiply m1 and m2 to dest

  **Upstream example:**

  ```c
  mat3 m = GLM_MAT3_IDENTITY_INIT;
  glm_mat3_mul(m, m, m);
  ```

  **Call shape [`glm_mat3_mul`](../../docs/core_catalog/bindings/math.lm2#L12311):**

  ```lm2
  math.linear\cglm\mat3_mul(input_m1 input_m2 input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  m1, m2 and dest matrices can be same matrix, it is possible to write this:

  </details>

  **Implementation in header:** [mat3.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-156) · [LMX adapter: math.lm2:12297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12297)

  Source: [mat3.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-140) · [LMX adapter: math.lm2:12297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12297) · [mat3.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-156) · [LMX adapter: math.lm2:12297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12297)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_efef3286a4e91ac1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat3_mulv`](../../docs/core_catalog/bindings/math.lm2#L16662)

  multiply mat3 with vec3 (column vector) and store in dest vector

  **Call shape [`glm_mat3_mulv`](../../docs/core_catalog/bindings/math.lm2#L16662):**

  ```lm2
  math.linear\cglm\mat3_mulv(input_m input_v input_dest)
  ```

  **Implementation in header:** [mat3.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-238) · [LMX adapter: math.lm2:16640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16640)

  Source: [mat3.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-229) · [LMX adapter: math.lm2:16640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16640) · [mat3.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-238) · [LMX adapter: math.lm2:16640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16640)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f3a04df81854ff11).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat3_print`](../../docs/core_catalog/bindings/math.lm2#L16305)

  **Call shape [`glm_mat3_print`](../../docs/core_catalog/bindings/math.lm2#L16305):**

  ```lm2
  math.linear\cglm\mat3_print(input_matrix input_ostream)
  ```

  **Implementation in header:** [io.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-163) · [LMX adapter: math.lm2:16293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16293)

  Source: [io.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-163) · [LMX adapter: math.lm2:16293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16293) · [io.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-163) · [LMX adapter: math.lm2:16293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16293)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ee5e1fff86f90219).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat3_rmc`](../../docs/core_catalog/bindings/math.lm2#L21326)

  helper for R (row vector) * M (matrix) * C (column vector)

  **Result:** scalar value e.g. Matrix1x1

  **Call shape [`glm_mat3_rmc`](../../docs/core_catalog/bindings/math.lm2#L21326):**

  ```lm2
  math.linear\cglm\mat3_rmc(input_r input_m input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  rmc stands for Row * Matrix * Column

  the result is scalar because R * M = Matrix1x3 (row vector),
  then Matrix1x3 * Vec3 (column vector) = Matrix1x1 (Scalar)

  </details>

  **Implementation in header:** [mat3.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-424) · [LMX adapter: math.lm2:21308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21308)

  Source: [mat3.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-408) · [LMX adapter: math.lm2:21308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21308) · [mat3.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-424) · [LMX adapter: math.lm2:21308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21308)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0164fa3a8c0aca3b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat3_scale`](../../docs/core_catalog/bindings/math.lm2#L16382)

  scale (multiply with scalar) matrix

  **Call shape [`glm_mat3_scale`](../../docs/core_catalog/bindings/math.lm2#L16382):**

  ```lm2
  math.linear\cglm\mat3_scale(input_m input_s)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  multiply matrix with scalar

  </details>

  **Implementation in header:** [mat3.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-318) · [LMX adapter: math.lm2:16363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16363)

  Source: [mat3.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-308) · [LMX adapter: math.lm2:16363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16363) · [mat3.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-318) · [LMX adapter: math.lm2:16363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16363)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_17387c8e30370e5a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat3_swap_col`](../../docs/core_catalog/bindings/math.lm2#L16473)

  swap two matrix columns

  **Call shape [`glm_mat3_swap_col`](../../docs/core_catalog/bindings/math.lm2#L16473):**

  ```lm2
  math.linear\cglm\mat3_swap_col(input_mat input_col1 input_col2)
  ```

  **Implementation in header:** [mat3.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-377) · [LMX adapter: math.lm2:16458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16458)

  Source: [mat3.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-368) · [LMX adapter: math.lm2:16458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16458) · [mat3.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-377) · [LMX adapter: math.lm2:16458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16458)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1851ba834dbb2e93).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat3_swap_row`](../../docs/core_catalog/bindings/math.lm2#L16492)

  swap two matrix rows

  **Call shape [`glm_mat3_swap_row`](../../docs/core_catalog/bindings/math.lm2#L16492):**

  ```lm2
  math.linear\cglm\mat3_swap_row(input_mat input_row1 input_row2)
  ```

  **Implementation in header:** [mat3.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-393) · [LMX adapter: math.lm2:16477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16477)

  Source: [mat3.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-384) · [LMX adapter: math.lm2:16477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16477) · [mat3.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-393) · [LMX adapter: math.lm2:16477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16477)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bfc2d8bdf90cc5cf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat3_textrans`](../../docs/core_catalog/bindings/math.lm2#L13871)

  Create mat3 matrix from texture transform parameters

  **Call shape [`glm_mat3_textrans`](../../docs/core_catalog/bindings/math.lm2#L13871):**

  ```lm2
  math.linear\cglm\mat3_textrans(input_sx input_sy input_rot input_tx input_ty input_dest)
  ```

  **Implementation in header:** [mat3.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-464) · [LMX adapter: math.lm2:13850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13850)

  Source: [mat3.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-452) · [LMX adapter: math.lm2:13850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13850) · [mat3.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-464) · [LMX adapter: math.lm2:13850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13850)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f5a8d36d95dca37b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat3_trace`](../../docs/core_catalog/bindings/math.lm2#L12342)

  trace of matrix

  **Call shape [`glm_mat3_trace`](../../docs/core_catalog/bindings/math.lm2#L12342):**

  ```lm2
  math.linear\cglm\mat3_trace(input_m)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sum of the elements on the main diagonal from upper left to the lower right

  </details>

  **Implementation in header:** [mat3.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-255) · [LMX adapter: math.lm2:12331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12331)

  Source: [mat3.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-246) · [LMX adapter: math.lm2:12331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12331) · [mat3.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-255) · [LMX adapter: math.lm2:12331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12331)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_05b6fe419b00ba6f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat3_transpose`](../../docs/core_catalog/bindings/math.lm2#L12367)

  transpose mat3 and store result in same matrix

  **Call shape [`glm_mat3_transpose`](../../docs/core_catalog/bindings/math.lm2#L12367):**

  ```lm2
  math.linear\cglm\mat3_transpose(input_m)
  ```

  **Implementation in header:** [mat3.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-211) · [LMX adapter: math.lm2:12357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12357)

  Source: [mat3.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-204) · [LMX adapter: math.lm2:12357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12357) · [mat3.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-211) · [LMX adapter: math.lm2:12357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12357)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3b4bbbe816feff3b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat3_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L12327)

  transpose mat3 and store in dest

  **Call shape [`glm_mat3_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L12327):**

  ```lm2
  math.linear\cglm\mat3_transpose_to(input_m input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  source matrix will not be transposed unless dest is m

  </details>

  **Implementation in header:** [mat3.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-192) · [LMX adapter: math.lm2:12315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12315)

  Source: [mat3.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-182) · [LMX adapter: math.lm2:12315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12315) · [mat3.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-192) · [LMX adapter: math.lm2:12315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12315)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ea520873881a52ba).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat3_zero`](../../docs/core_catalog/bindings/math.lm2#L12439)

  make given matrix zero.

  **Call shape [`glm_mat3_zero`](../../docs/core_catalog/bindings/math.lm2#L12439):**

  ```lm2
  math.linear\cglm\mat3_zero(input_mat)
  ```

  **Implementation in header:** [mat3.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-135) · [LMX adapter: math.lm2:12417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12417)

  Source: [mat3.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-128) · [LMX adapter: math.lm2:12417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12417) · [mat3.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-135) · [LMX adapter: math.lm2:12417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12417)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8ff903ec81a113a8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat3_copy`](../../docs/core_catalog/bindings/math.lm2#L12377)

  DEPRECATED! use _copy, _ucopy versions

  **Call shape [`glmc_mat3_copy`](../../docs/core_catalog/bindings/math.lm2#L12377):**

  ```lm2
  math.linear\cglm\glmc_mat3_copy(input_mat input_dest)
  ```

  **C implementation:** [mat3.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-13)

  Source: [mat3.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=en#line-16) · [LMX adapter: math.lm2:12371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12371) · [mat3.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=en#line-21) · [LMX adapter: math.lm2:12371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12371)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d0a7aa6c93b8253c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat3_det`](../../docs/core_catalog/bindings/math.lm2#L12406)

  **Call shape [`glmc_mat3_det`](../../docs/core_catalog/bindings/math.lm2#L12406):**

  ```lm2
  math.linear\cglm\glmc_mat3_det(input_mat)
  ```

  **C implementation:** [mat3.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-79)

  Source: [mat3.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=en#line-65) · [LMX adapter: math.lm2:12401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12401) · [mat3.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-79)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_33b9866f3eedd53d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat3_identity`](../../docs/core_catalog/bindings/math.lm2#L12421)

  **Call shape [`glmc_mat3_identity`](../../docs/core_catalog/bindings/math.lm2#L12421):**

  ```lm2
  math.linear\cglm\glmc_mat3_identity(input_mat)
  ```

  **C implementation:** [mat3.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-19)

  Source: [mat3.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=en#line-25) · [LMX adapter: math.lm2:12417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12417) · [mat3.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_29915ee3524ca1a1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat3_identity_array`](../../docs/core_catalog/bindings/math.lm2#L16521)

  **Call shape [`glmc_mat3_identity_array`](../../docs/core_catalog/bindings/math.lm2#L16521):**

  ```lm2
  math.linear\cglm\glmc_mat3_identity_array(input_mat input_count)
  ```

  **C implementation:** [mat3.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-31)

  Source: [mat3.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=en#line-33) · [LMX adapter: math.lm2:16515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16515) · [mat3.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d7c19a0846022f58).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat3_inv`](../../docs/core_catalog/bindings/math.lm2#L12383)

  **Call shape [`glmc_mat3_inv`](../../docs/core_catalog/bindings/math.lm2#L12383):**

  ```lm2
  math.linear\cglm\glmc_mat3_inv(input_mat input_dest)
  ```

  **C implementation:** [mat3.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-85)

  Source: [mat3.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=en#line-69) · [LMX adapter: math.lm2:12371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12371) · [mat3.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-85)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e0aed49bfad3207d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat3_make`](../../docs/core_catalog/bindings/math.lm2#L13441)

  **Call shape [`glmc_mat3_make`](../../docs/core_catalog/bindings/math.lm2#L13441):**

  ```lm2
  math.linear\cglm\glmc_mat3_make(input_src input_dest)
  ```

  **C implementation:** [mat3.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-109)

  Source: [mat3.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=en#line-85) · [LMX adapter: math.lm2:13435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13435) · [mat3.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-109)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_227a28c1a0345835).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat3_mul`](../../docs/core_catalog/bindings/math.lm2#L12303)

  **Call shape [`glmc_mat3_mul`](../../docs/core_catalog/bindings/math.lm2#L12303):**

  ```lm2
  math.linear\cglm\glmc_mat3_mul(input_m1 input_m2 input_dest)
  ```

  **C implementation:** [mat3.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-37)

  Source: [mat3.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=en#line-37) · [LMX adapter: math.lm2:12297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12297) · [mat3.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0e36b6d451fbfa3f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat3_mulv`](../../docs/core_catalog/bindings/math.lm2#L16647)

  **Call shape [`glmc_mat3_mulv`](../../docs/core_catalog/bindings/math.lm2#L16647):**

  ```lm2
  math.linear\cglm\glmc_mat3_mulv(input_m input_v input_dest)
  ```

  **C implementation:** [mat3.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-55)

  Source: [mat3.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=en#line-49) · [LMX adapter: math.lm2:16640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16640) · [mat3.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-55)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3a6bb55efb4e1ce0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat3_print`](../../docs/core_catalog/bindings/math.lm2#L16299)

  **Call shape [`glmc_mat3_print`](../../docs/core_catalog/bindings/math.lm2#L16299):**

  ```lm2
  math.linear\cglm\glmc_mat3_print(input_matrix input_ostream)
  ```

  **C implementation:** [io.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fio.c&lang=en#line-22)

  Source: [io.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fio.h&lang=en#line-25) · [LMX adapter: math.lm2:16293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16293) · [io.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fio.h&lang=en#line-25) · [LMX adapter: math.lm2:16293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16293)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_66ab7c844e72e3a6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat3_rmc`](../../docs/core_catalog/bindings/math.lm2#L21317)

  **Call shape [`glmc_mat3_rmc`](../../docs/core_catalog/bindings/math.lm2#L21317):**

  ```lm2
  math.linear\cglm\glmc_mat3_rmc(input_r input_m input_c)
  ```

  **C implementation:** [mat3.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-103)

  Source: [mat3.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=en#line-81) · [LMX adapter: math.lm2:21308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21308) · [mat3.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-103)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8aea5f5cb894f095).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat3_scale`](../../docs/core_catalog/bindings/math.lm2#L16369)

  **Call shape [`glmc_mat3_scale`](../../docs/core_catalog/bindings/math.lm2#L16369):**

  ```lm2
  math.linear\cglm\glmc_mat3_scale(input_m input_s)
  ```

  **C implementation:** [mat3.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-73)

  Source: [mat3.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=en#line-61) · [LMX adapter: math.lm2:16363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16363) · [mat3.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-73)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4deb030113f99327).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat3_swap_col`](../../docs/core_catalog/bindings/math.lm2#L16465)

  **Call shape [`glmc_mat3_swap_col`](../../docs/core_catalog/bindings/math.lm2#L16465):**

  ```lm2
  math.linear\cglm\glmc_mat3_swap_col(input_mat input_col1 input_col2)
  ```

  **C implementation:** [mat3.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-91)

  Source: [mat3.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=en#line-73) · [LMX adapter: math.lm2:16458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16458) · [mat3.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-91)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_36e921260a161123).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat3_swap_row`](../../docs/core_catalog/bindings/math.lm2#L16484)

  **Call shape [`glmc_mat3_swap_row`](../../docs/core_catalog/bindings/math.lm2#L16484):**

  ```lm2
  math.linear\cglm\glmc_mat3_swap_row(input_mat input_row1 input_row2)
  ```

  **C implementation:** [mat3.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-97)

  Source: [mat3.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=en#line-77) · [LMX adapter: math.lm2:16477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16477) · [mat3.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-97)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ed714067a123c365).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat3_textrans`](../../docs/core_catalog/bindings/math.lm2#L13860)

  **Call shape [`glmc_mat3_textrans`](../../docs/core_catalog/bindings/math.lm2#L13860):**

  ```lm2
  math.linear\cglm\glmc_mat3_textrans(input_sx input_sy input_rot input_tx input_ty input_dest)
  ```

  **C implementation:** [mat3.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-115)

  Source: [mat3.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=en#line-89) · [LMX adapter: math.lm2:13850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13850) · [mat3.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-115)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_22b0ba1d4c8f828d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat3_trace`](../../docs/core_catalog/bindings/math.lm2#L12336)

  **Call shape [`glmc_mat3_trace`](../../docs/core_catalog/bindings/math.lm2#L12336):**

  ```lm2
  math.linear\cglm\glmc_mat3_trace(input_m)
  ```

  **C implementation:** [mat3.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-61)

  Source: [mat3.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=en#line-53) · [LMX adapter: math.lm2:12331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12331) · [mat3.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-61)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_384399c82e553aa3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat3_transpose`](../../docs/core_catalog/bindings/math.lm2#L12361)

  **Call shape [`glmc_mat3_transpose`](../../docs/core_catalog/bindings/math.lm2#L12361):**

  ```lm2
  math.linear\cglm\glmc_mat3_transpose(input_m)
  ```

  **C implementation:** [mat3.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-49)

  Source: [mat3.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=en#line-45) · [LMX adapter: math.lm2:12357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12357) · [mat3.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_473e366fb18751b6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat3_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L12320)

  **Call shape [`glmc_mat3_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L12320):**

  ```lm2
  math.linear\cglm\glmc_mat3_transpose_to(input_m input_dest)
  ```

  **C implementation:** [mat3.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-43)

  Source: [mat3.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=en#line-41) · [LMX adapter: math.lm2:12315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12315) · [mat3.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_11be9ec591e502a8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat3_zero`](../../docs/core_catalog/bindings/math.lm2#L12426)

  **Call shape [`glmc_mat3_zero`](../../docs/core_catalog/bindings/math.lm2#L12426):**

  ```lm2
  math.linear\cglm\glmc_mat3_zero(input_mat)
  ```

  **C implementation:** [mat3.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-25)

  Source: [mat3.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=en#line-29) · [LMX adapter: math.lm2:12417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12417) · [mat3.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ba907eaecc72ee1b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat3_`](../../docs/core_catalog/bindings/math.lm2#L8875)

  **Call shape [`glms_mat3_`](../../docs/core_catalog/bindings/math.lm2#L8875):**

  ```lm2
  math.linear\cglm\glms_mat3_(input_arg1)
  ```

  <details>
  <summary>Implementation in header — source variants (18)</summary>

  - [applesimd.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=en#line-116) · [LMX adapter: math.lm2:8868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8868)
  - [mat3.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-61) · [LMX adapter: math.lm2:8868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8868)
  - [mat3.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-83) · [LMX adapter: math.lm2:8868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8868)
  - [mat3.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-99) · [LMX adapter: math.lm2:8868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8868)
  - [mat3.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-115) · [LMX adapter: math.lm2:8868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8868)
  - [mat3.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-137) · [LMX adapter: math.lm2:8868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8868)
  - [mat3.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-150) · [LMX adapter: math.lm2:8868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8868)
  - [mat3.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-164) · [LMX adapter: math.lm2:8868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8868)
  - [mat3.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-179) · [LMX adapter: math.lm2:8868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8868)
  - [mat3.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-191) · [LMX adapter: math.lm2:8868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8868)
  - [mat3.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-208) · [LMX adapter: math.lm2:8868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8868)
  - [mat3.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-222) · [LMX adapter: math.lm2:8868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8868)
  - [mat3.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-234) · [LMX adapter: math.lm2:8868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8868)
  - [mat3.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-250) · [LMX adapter: math.lm2:8868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8868)
  - [mat3.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-265) · [LMX adapter: math.lm2:8868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8868)
  - [mat3.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-286) · [LMX adapter: math.lm2:8868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8868)
  - [mat3.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-298) · [LMX adapter: math.lm2:8868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8868)
  - [mat3.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-316) · [LMX adapter: math.lm2:8868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8868)

  </details>

  Source: [applesimd.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=en#line-116) · [LMX adapter: math.lm2:8868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8868) · [applesimd.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=en#line-116) · [LMX adapter: math.lm2:8868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8868)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6a2dd92748a16605).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat3_copy`](../../docs/core_catalog/bindings/math.lm2#L12498)

  **Call shape [`glms_mat3_copy`](../../docs/core_catalog/bindings/math.lm2#L12498):**

  ```lm2
  math.linear\cglm\glms_mat3_copy(input_mat)
  ```

  **Implementation in header:** [mat3.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-61) · [LMX adapter: math.lm2:12493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12493)

  Source: [mat3.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-61) · [LMX adapter: math.lm2:12493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12493) · [mat3.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-56) · [LMX adapter: math.lm2:12493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12493)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_16ee7a2217969088).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat3_det`](../../docs/core_catalog/bindings/math.lm2#L12512)

  **Call shape [`glms_mat3_det`](../../docs/core_catalog/bindings/math.lm2#L12512):**

  ```lm2
  math.linear\cglm\glms_mat3_det(input_mat)
  ```

  **Implementation in header:** [mat3.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-222) · [LMX adapter: math.lm2:12507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12507)

  Source: [mat3.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-222) · [LMX adapter: math.lm2:12507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12507) · [mat3.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-216) · [LMX adapter: math.lm2:12507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12507)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a9d41174206a89c6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat3_identity`](../../docs/core_catalog/bindings/math.lm2#L24434)

  **Call shape [`glms_mat3_identity`](../../docs/core_catalog/bindings/math.lm2#L24434):**

  ```lm2
  math.linear\cglm\glms_mat3_identity()
  ```

  **Implementation in header:** [mat3.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-83) · [LMX adapter: math.lm2:24429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24429)

  Source: [mat3.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-83) · [LMX adapter: math.lm2:24429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24429)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5e9f3affbda237a8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat3_identity_array`](../../docs/core_catalog/bindings/math.lm2#L16821)

  **Call shape [`glms_mat3_identity_array`](../../docs/core_catalog/bindings/math.lm2#L16821):**

  ```lm2
  math.linear\cglm\glms_mat3_identity_array(input_mat input_count)
  ```

  **Implementation in header:** [mat3.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-99) · [LMX adapter: math.lm2:16814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16814)

  Source: [mat3.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-99) · [LMX adapter: math.lm2:16814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16814) · [mat3.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-95) · [LMX adapter: math.lm2:16814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16814)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6a8b4b9795b3b2ae).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat3_inv`](../../docs/core_catalog/bindings/math.lm2#L12503)

  **Call shape [`glms_mat3_inv`](../../docs/core_catalog/bindings/math.lm2#L12503):**

  ```lm2
  math.linear\cglm\glms_mat3_inv(input_mat)
  ```

  **Implementation in header:** [mat3.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-234) · [LMX adapter: math.lm2:12493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12493)

  Source: [mat3.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-234) · [LMX adapter: math.lm2:12493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12493) · [mat3.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-229) · [LMX adapter: math.lm2:12493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12493)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2d34143a1aee75e9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat3_make`](../../docs/core_catalog/bindings/math.lm2#L8938)

  **Call shape [`glms_mat3_make`](../../docs/core_catalog/bindings/math.lm2#L8938):**

  ```lm2
  math.linear\cglm\glms_mat3_make(input_src)
  ```

  **Implementation in header:** [mat3.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-298) · [LMX adapter: math.lm2:8932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8932)

  Source: [mat3.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-298) · [LMX adapter: math.lm2:8932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8932) · [mat3.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-293) · [LMX adapter: math.lm2:8932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8932)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_45b49e2484f82c0c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat3_mul`](../../docs/core_catalog/bindings/math.lm2#L12471)

  **Call shape [`glms_mat3_mul`](../../docs/core_catalog/bindings/math.lm2#L12471):**

  ```lm2
  math.linear\cglm\glms_mat3_mul(input_m1 input_m2)
  ```

  **Implementation in header:** [mat3.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-137) · [LMX adapter: math.lm2:12465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12465)

  Source: [mat3.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-137) · [LMX adapter: math.lm2:12465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12465) · [mat3.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-131) · [LMX adapter: math.lm2:12465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12465)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5d4fb722f30ebac2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat3_mulv`](../../docs/core_catalog/bindings/math.lm2#L16856)

  **Call shape [`glms_mat3_mulv`](../../docs/core_catalog/bindings/math.lm2#L16856):**

  ```lm2
  math.linear\cglm\glms_mat3_mulv(input_m input_v)
  ```

  **Implementation in header:** [mat3.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-164) · [LMX adapter: math.lm2:16848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16848)

  Source: [mat3.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-164) · [LMX adapter: math.lm2:16848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16848) · [mat3.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-158) · [LMX adapter: math.lm2:16848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16848)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_783568032c832c72).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat3_print`](../../docs/core_catalog/bindings/math.lm2#L16699)

  **Call shape [`glms_mat3_print`](../../docs/core_catalog/bindings/math.lm2#L16699):**

  ```lm2
  math.linear\cglm\glms_mat3_print(input_matrix input_ostream)
  ```

  **Implementation in header:** [io.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-42) · [LMX adapter: math.lm2:16693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16693)

  Source: [io.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-42) · [LMX adapter: math.lm2:16693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16693) · [io.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-42) · [LMX adapter: math.lm2:16693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16693)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_af641f6055e3de4f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat3_rmc`](../../docs/core_catalog/bindings/math.lm2#L22790)

  **Call shape [`glms_mat3_rmc`](../../docs/core_catalog/bindings/math.lm2#L22790):**

  ```lm2
  math.linear\cglm\glms_mat3_rmc(input_r input_m input_c)
  ```

  **Implementation in header:** [mat3.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-286) · [LMX adapter: math.lm2:22781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22781)

  Source: [mat3.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-286) · [LMX adapter: math.lm2:22781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22781) · [mat3.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-280) · [LMX adapter: math.lm2:22781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22781)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c32ef2f150a036d9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat3_scale`](../../docs/core_catalog/bindings/math.lm2#L16732)

  **Call shape [`glms_mat3_scale`](../../docs/core_catalog/bindings/math.lm2#L16732):**

  ```lm2
  math.linear\cglm\glms_mat3_scale(input_m input_s)
  ```

  **Implementation in header:** [mat3.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-208) · [LMX adapter: math.lm2:16725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16725)

  Source: [mat3.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-208) · [LMX adapter: math.lm2:16725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16725) · [mat3.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-202) · [LMX adapter: math.lm2:16725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16725)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ccd02b815132c965).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat3_swap_col`](../../docs/core_catalog/bindings/math.lm2#L16781)

  **Call shape [`glms_mat3_swap_col`](../../docs/core_catalog/bindings/math.lm2#L16781):**

  ```lm2
  math.linear\cglm\glms_mat3_swap_col(input_mat input_col1 input_col2)
  ```

  **Implementation in header:** [mat3.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-250) · [LMX adapter: math.lm2:16771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16771)

  Source: [mat3.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-250) · [LMX adapter: math.lm2:16771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16771) · [mat3.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-244) · [LMX adapter: math.lm2:16771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16771)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b3f59ac46b6bfd16).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat3_swap_row`](../../docs/core_catalog/bindings/math.lm2#L16795)

  **Call shape [`glms_mat3_swap_row`](../../docs/core_catalog/bindings/math.lm2#L16795):**

  ```lm2
  math.linear\cglm\glms_mat3_swap_row(input_mat input_row1 input_row2)
  ```

  **Implementation in header:** [mat3.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-265) · [LMX adapter: math.lm2:16785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16785)

  Source: [mat3.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-265) · [LMX adapter: math.lm2:16785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16785) · [mat3.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-258) · [LMX adapter: math.lm2:16785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16785)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a2e8e77b7af9af09).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat3_textrans`](../../docs/core_catalog/bindings/math.lm2#L9612)

  **Call shape [`glms_mat3_textrans`](../../docs/core_catalog/bindings/math.lm2#L9612):**

  ```lm2
  math.linear\cglm\glms_mat3_textrans(input_sx input_sy input_rot input_tx input_ty)
  ```

  **Implementation in header:** [mat3.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-316) · [LMX adapter: math.lm2:9598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9598)

  Source: [mat3.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-316) · [LMX adapter: math.lm2:9598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9598) · [mat3.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-309) · [LMX adapter: math.lm2:9598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9598)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_746afeb4637c6cbb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat3_trace`](../../docs/core_catalog/bindings/math.lm2#L12480)

  **Call shape [`glms_mat3_trace`](../../docs/core_catalog/bindings/math.lm2#L12480):**

  ```lm2
  math.linear\cglm\glms_mat3_trace(input_m)
  ```

  **Implementation in header:** [mat3.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-179) · [LMX adapter: math.lm2:12475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12475)

  Source: [mat3.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-179) · [LMX adapter: math.lm2:12475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12475) · [mat3.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-175) · [LMX adapter: math.lm2:12475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12475)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8f0a178bb455fa44).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat3_transpose`](../../docs/core_catalog/bindings/math.lm2#L12461)

  **Call shape [`glms_mat3_transpose`](../../docs/core_catalog/bindings/math.lm2#L12461):**

  ```lm2
  math.linear\cglm\glms_mat3_transpose(input_m)
  ```

  **Implementation in header:** [mat3.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-150) · [LMX adapter: math.lm2:12456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12456)

  Source: [mat3.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-150) · [LMX adapter: math.lm2:12456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12456) · [mat3.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-146) · [LMX adapter: math.lm2:12456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12456)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6b7bd9facda74d3c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat3_zero`](../../docs/core_catalog/bindings/math.lm2#L24439)

  **Call shape [`glms_mat3_zero`](../../docs/core_catalog/bindings/math.lm2#L24439):**

  ```lm2
  math.linear\cglm\glms_mat3_zero()
  ```

  **Implementation in header:** [mat3.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-115) · [LMX adapter: math.lm2:24429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24429)

  Source: [mat3.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-115) · [LMX adapter: math.lm2:24429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24429)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f064c24fcdbf8c3f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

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

- [`math.linear\mat4_applesimd`](../../docs/core_catalog/bindings/math.lm2#L12777)

  converts mat4 to Apple's simd type simd_float4x4

  **Result:** simd_float4x4

  **Call shape [`glm_mat4_applesimd`](../../docs/core_catalog/bindings/math.lm2#L12777):**

  ```lm2
  math.linear\cglm\mat4_applesimd(input_m)
  ```

  **Implementation in header:** [applesimd.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=en#line-25) · [LMX adapter: math.lm2:12770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12770)

  Source: [applesimd.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=en#line-19) · [LMX adapter: math.lm2:12770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12770) · [applesimd.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=en#line-25) · [LMX adapter: math.lm2:12770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12770)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_60d8b12d965d6c89).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat4_copy`](../../docs/core_catalog/bindings/math.lm2#L12832)

  copy all members of [mat] to [dest]

  **Call shape [`glm_mat4_copy`](../../docs/core_catalog/bindings/math.lm2#L12832):**

  ```lm2
  math.linear\cglm\mat4_copy(input_mat input_dest)
  ```

  **Implementation in header:** [mat4.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-129) · [LMX adapter: math.lm2:12795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12795)

  Source: [mat4.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-121) · [LMX adapter: math.lm2:12795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12795) · [mat4.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-129) · [LMX adapter: math.lm2:12795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12795)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ff0d447059c4003e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat4_det`](../../docs/core_catalog/bindings/math.lm2#L12869)

  mat4 determinant

  **Result:** determinant

  **Call shape [`glm_mat4_det`](../../docs/core_catalog/bindings/math.lm2#L12869):**

  ```lm2
  math.linear\cglm\mat4_det(input_mat)
  ```

  <a id="worked-capi_a2860b7bf5633658"></a>
  **LMX example · `glm_mat4_det`**

  Check whether transform can be inverted after flattening points onto a plane.

  ```lm2
  float: determinant := math.linear\cglm\mat4_det(transform)
  int: singular := determinant = 0.0
  ```

  A zero scale along one axis gives a zero determinant. The original height cannot be recovered.

  **Implementation in header:** [mat4.h:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-615) · [LMX adapter: math.lm2:12857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12857)

  Source: [mat4.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-606) · [LMX adapter: math.lm2:12857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12857) · [mat4.h:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-615) · [LMX adapter: math.lm2:12857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12857)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a2860b7bf5633658).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat4_identity`](../../docs/core_catalog/bindings/math.lm2#L12900)

  make given matrix identity. It is identical with below, but it is more easy to do that with this func especially for members e.g. glm_mat4_identity(aStruct->aMatrix);

  **Upstream example:**

  ```c
  glm_mat4_copy(GLM_MAT4_IDENTITY, mat); // C only

  // or
  mat4 mat = GLM_MAT4_IDENTITY_INIT;
  ```

  **Call shape [`glm_mat4_identity`](../../docs/core_catalog/bindings/math.lm2#L12900):**

  ```lm2
  math.linear\cglm\mat4_identity(input_mat)
  ```

  **Implementation in header:** [mat4.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-169) · [LMX adapter: math.lm2:12873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12873)

  Source: [mat4.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-153) · [LMX adapter: math.lm2:12873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12873) · [mat4.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-169) · [LMX adapter: math.lm2:12873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12873)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_355bd679d6a80ea4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat4_identity_array`](../../docs/core_catalog/bindings/math.lm2#L18311)

  make given matrix array's each element identity matrix

  **Call shape [`glm_mat4_identity_array`](../../docs/core_catalog/bindings/math.lm2#L18311):**

  ```lm2
  math.linear\cglm\mat4_identity_array(input_mat input_count)
  ```

  **Implementation in header:** [mat4.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-184) · [LMX adapter: math.lm2:18298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18298)

  Source: [mat4.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-174) · [LMX adapter: math.lm2:18298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18298) · [mat4.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-184) · [LMX adapter: math.lm2:18298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18298)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d119d2ba670993e3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat4_ins3`](../../docs/core_catalog/bindings/math.lm2#L16510)

  copy mat3 to mat4's upper-left

  **Call shape [`glm_mat4_ins3`](../../docs/core_catalog/bindings/math.lm2#L16510):**

  ```lm2
  math.linear\cglm\mat4_ins3(input_mat input_dest)
  ```

  **Implementation in header:** [mat4.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-287) · [LMX adapter: math.lm2:16497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16497)

  Source: [mat4.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-279) · [LMX adapter: math.lm2:16497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16497) · [mat4.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-287) · [LMX adapter: math.lm2:16497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16497)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_84715a405a889d74).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat4_inv`](../../docs/core_catalog/bindings/math.lm2#L12839)

  inverse mat4 and store in dest

  **Call shape [`glm_mat4_inv`](../../docs/core_catalog/bindings/math.lm2#L12839):**

  ```lm2
  math.linear\cglm\mat4_inv(input_mat input_dest)
  ```

  **Implementation in header:** [mat4.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-652) · [LMX adapter: math.lm2:12795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12795)

  Source: [mat4.h:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-644) · [LMX adapter: math.lm2:12795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12795) · [mat4.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-652) · [LMX adapter: math.lm2:12795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12795)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bb4b07b2f306e2cc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat4_inv_fast`](../../docs/core_catalog/bindings/math.lm2#L12846)

  inverse mat4 and store in dest

  **Call shape [`glm_mat4_inv_fast`](../../docs/core_catalog/bindings/math.lm2#L12846):**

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

  **Implementation in header:** [mat4.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-708) · [LMX adapter: math.lm2:12795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12795)

  Source: [mat4.h:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-694) · [LMX adapter: math.lm2:12795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12795) · [mat4.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-708) · [LMX adapter: math.lm2:12795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12795)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_65462554eecd91b0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat4_make`](../../docs/core_catalog/bindings/math.lm2#L13502)

  Create mat4 matrix from pointer

  **Call shape [`glm_mat4_make`](../../docs/core_catalog/bindings/math.lm2#L13502):**

  ```lm2
  math.linear\cglm\mat4_make(input_src input_dest)
  ```

  **Implementation in header:** [mat4.h:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-791) · [LMX adapter: math.lm2:13489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13489)

  Source: [mat4.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-783) · [LMX adapter: math.lm2:13489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13489) · [mat4.h:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-791) · [LMX adapter: math.lm2:13489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13489)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0909f96d80e59d45).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat4_mul`](../../docs/core_catalog/bindings/math.lm2#L12688)

  multiply m1 and m2 to dest

  **Upstream example:**

  ```c
  mat4 m = GLM_MAT4_IDENTITY_INIT;
  glm_mat4_mul(m, m, m);
  ```

  **Call shape [`glm_mat4_mul`](../../docs/core_catalog/bindings/math.lm2#L12688):**

  ```lm2
  math.linear\cglm\mat4_mul(input_m1 input_m2 input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  m1, m2 and dest matrices can be same matrix, it is possible to write this:

  </details>

  **Implementation in header:** [mat4.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-317) · [LMX adapter: math.lm2:12659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12659)

  Source: [mat4.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-301) · [LMX adapter: math.lm2:12659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12659) · [mat4.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-317) · [LMX adapter: math.lm2:12659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12659)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a4cc7e27221a3f88).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat4_mulN`](../../docs/core_catalog/bindings/math.lm2#L18293)

  mupliply N mat4 matrices and store result in dest

  **Upstream example:**

  ```c
  mat4 m1, m2, m3, m4, res;

  glm_mat4_mulN((mat4 *[]){&m1, &m2, &m3, &m4}, 4, res);
  ```

  **Call shape [`glm_mat4_mulN`](../../docs/core_catalog/bindings/math.lm2#L18293):**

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

  **Implementation in header:** [mat4.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-377) · [LMX adapter: math.lm2:18277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18277)

  Source: [mat4.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-356) · [LMX adapter: math.lm2:18277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18277) · [mat4.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-377) · [LMX adapter: math.lm2:18277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18277)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_86f17b27f15a4441).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat4_mulv`](../../docs/core_catalog/bindings/math.lm2#L18648)

  multiply mat4 with vec4 (column vector) and store in dest vector

  **Call shape [`glm_mat4_mulv`](../../docs/core_catalog/bindings/math.lm2#L18648):**

  ```lm2
  math.linear\cglm\mat4_mulv(input_m input_v input_dest)
  ```

  **Implementation in header:** [mat4.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-399) · [LMX adapter: math.lm2:18633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18633)

  Source: [mat4.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-390) · [LMX adapter: math.lm2:18633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18633) · [mat4.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-399) · [LMX adapter: math.lm2:18633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18633)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1f7e6f3282d9e04c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat4_mulv3`](../../docs/core_catalog/bindings/math.lm2#L18497)

  multiply vector with mat4

  **Call shape [`glm_mat4_mulv3`](../../docs/core_catalog/bindings/math.lm2#L18497):**

  ```lm2
  math.linear\cglm\mat4_mulv3(input_m input_v input_last input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  actually the result is vec4, after multiplication the last component
  is trimmed. if you need it don't use this func.

  </details>

  **Implementation in header:** [mat4.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-504) · [LMX adapter: math.lm2:18478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18478)

  Source: [mat4.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-491) · [LMX adapter: math.lm2:18478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18478) · [mat4.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-504) · [LMX adapter: math.lm2:18478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18478)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f14fbd7287d3fe20).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat4_pick3`](../../docs/core_catalog/bindings/math.lm2#L18245)

  copy upper-left of mat4 to mat3

  **Call shape [`glm_mat4_pick3`](../../docs/core_catalog/bindings/math.lm2#L18245):**

  ```lm2
  math.linear\cglm\mat4_pick3(input_mat input_dest)
  ```

  **Implementation in header:** [mat4.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-241) · [LMX adapter: math.lm2:18226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18226)

  Source: [mat4.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-233) · [LMX adapter: math.lm2:18226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18226) · [mat4.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-241) · [LMX adapter: math.lm2:18226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18226)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cb02048ee946e482).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat4_pick3t`](../../docs/core_catalog/bindings/math.lm2#L18252)

  copy upper-left of mat4 to mat3 (transposed)

  **Call shape [`glm_mat4_pick3t`](../../docs/core_catalog/bindings/math.lm2#L18252):**

  ```lm2
  math.linear\cglm\mat4_pick3t(input_mat input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  the postfix t stands for transpose

  </details>

  **Implementation in header:** [mat4.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-265) · [LMX adapter: math.lm2:18226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18226)

  Source: [mat4.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-255) · [LMX adapter: math.lm2:18226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18226) · [mat4.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-265) · [LMX adapter: math.lm2:18226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18226)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_23e781e575437456).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat4_print`](../../docs/core_catalog/bindings/math.lm2#L17115)

  **Call shape [`glm_mat4_print`](../../docs/core_catalog/bindings/math.lm2#L17115):**

  ```lm2
  math.linear\cglm\mat4_print(input_matrix input_ostream)
  ```

  **Implementation in header:** [io.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-120) · [LMX adapter: math.lm2:17103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17103)

  Source: [io.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-120) · [LMX adapter: math.lm2:17103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17103) · [io.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-120) · [LMX adapter: math.lm2:17103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17103)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8e6a82e30429a6be).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat4_rmc`](../../docs/core_catalog/bindings/math.lm2#L23404)

  helper for R (row vector) * M (matrix) * C (column vector)

  **Result:** scalar value e.g. B(s)

  **Call shape [`glm_mat4_rmc`](../../docs/core_catalog/bindings/math.lm2#L23404):**

  ```lm2
  math.linear\cglm\mat4_rmc(input_r input_m input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  rmc stands for Row * Matrix * Column

  the result is scalar because R * M = Matrix1x4 (row vector),
  then Matrix1x4 * Vec4 (column vector) = Matrix1x1 (Scalar)

  </details>

  **Implementation in header:** [mat4.h:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-777) · [LMX adapter: math.lm2:23386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23386)

  Source: [mat4.h:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-761) · [LMX adapter: math.lm2:23386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23386) · [mat4.h:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-777) · [LMX adapter: math.lm2:23386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23386)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_aac8747f13d29f26).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat4_scale`](../../docs/core_catalog/bindings/math.lm2#L17167)

  scale (multiply with scalar) matrix

  **Call shape [`glm_mat4_scale`](../../docs/core_catalog/bindings/math.lm2#L17167):**

  ```lm2
  math.linear\cglm\mat4_scale(input_m input_s)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  multiply matrix with scalar

  </details>

  **Implementation in header:** [mat4.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-592) · [LMX adapter: math.lm2:17142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17142)

  Source: [mat4.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-582) · [LMX adapter: math.lm2:17142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17142) · [mat4.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-592) · [LMX adapter: math.lm2:17142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17142)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1ed7b2987d645d36).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat4_scale_p`](../../docs/core_catalog/bindings/math.lm2#L17174)

  scale (multiply with scalar) matrix without simd optimization

  **Call shape [`glm_mat4_scale_p`](../../docs/core_catalog/bindings/math.lm2#L17174):**

  ```lm2
  math.linear\cglm\mat4_scale_p(input_m input_s)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  multiply matrix with scalar

  </details>

  **Implementation in header:** [mat4.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-575) · [LMX adapter: math.lm2:17142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17142)

  Source: [mat4.h:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-565) · [LMX adapter: math.lm2:17142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17142) · [mat4.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-575) · [LMX adapter: math.lm2:17142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17142)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cb6f2b27c119bfcb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat4_swap_col`](../../docs/core_catalog/bindings/math.lm2#L18202)

  swap two matrix columns

  **Call shape [`glm_mat4_swap_col`](../../docs/core_catalog/bindings/math.lm2#L18202):**

  ```lm2
  math.linear\cglm\mat4_swap_col(input_mat input_col1 input_col2)
  ```

  **Implementation in header:** [mat4.h:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-727) · [LMX adapter: math.lm2:18187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18187)

  Source: [mat4.h:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-718) · [LMX adapter: math.lm2:18187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18187) · [mat4.h:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-727) · [LMX adapter: math.lm2:18187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18187)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8cd39844fa2e2d4e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat4_swap_row`](../../docs/core_catalog/bindings/math.lm2#L18221)

  swap two matrix rows

  **Call shape [`glm_mat4_swap_row`](../../docs/core_catalog/bindings/math.lm2#L18221):**

  ```lm2
  math.linear\cglm\mat4_swap_row(input_mat input_row1 input_row2)
  ```

  **Implementation in header:** [mat4.h:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-743) · [LMX adapter: math.lm2:18206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18206)

  Source: [mat4.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-734) · [LMX adapter: math.lm2:18206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18206) · [mat4.h:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-743) · [LMX adapter: math.lm2:18206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18206)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f3fc973a721fb6c5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat4_textrans`](../../docs/core_catalog/bindings/math.lm2#L13897)

  Create mat4 matrix from texture transform parameters

  **Call shape [`glm_mat4_textrans`](../../docs/core_catalog/bindings/math.lm2#L13897):**

  ```lm2
  math.linear\cglm\mat4_textrans(input_sx input_sy input_rot input_tx input_ty input_dest)
  ```

  **Implementation in header:** [mat4.h:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-815) · [LMX adapter: math.lm2:13876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13876)

  Source: [mat4.h:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-803) · [LMX adapter: math.lm2:13876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13876) · [mat4.h:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-815) · [LMX adapter: math.lm2:13876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13876)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a2f9bb0d220c2a62).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat4_trace`](../../docs/core_catalog/bindings/math.lm2#L12751)

  trace of matrix

  **Call shape [`glm_mat4_trace`](../../docs/core_catalog/bindings/math.lm2#L12751):**

  ```lm2
  math.linear\cglm\mat4_trace(input_m)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sum of the elements on the main diagonal from upper left to the lower right

  </details>

  **Implementation in header:** [mat4.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-425) · [LMX adapter: math.lm2:12735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12735)

  Source: [mat4.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-416) · [LMX adapter: math.lm2:12735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12735) · [mat4.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-425) · [LMX adapter: math.lm2:12735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12735)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d07dff840ae4f726).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat4_trace3`](../../docs/core_catalog/bindings/math.lm2#L12757)

  trace of matrix (rotation part)

  **Call shape [`glm_mat4_trace3`](../../docs/core_catalog/bindings/math.lm2#L12757):**

  ```lm2
  math.linear\cglm\mat4_trace3(input_m)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sum of the elements on the main diagonal from upper left to the lower right

  </details>

  **Implementation in header:** [mat4.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-438) · [LMX adapter: math.lm2:12735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12735)

  Source: [mat4.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-429) · [LMX adapter: math.lm2:12735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12735) · [mat4.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-438) · [LMX adapter: math.lm2:12735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12735)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b38c39ce0348e685).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat4_transpose`](../../docs/core_catalog/bindings/math.lm2#L12791)

  transpose mat4 and store result in same matrix

  **Call shape [`glm_mat4_transpose`](../../docs/core_catalog/bindings/math.lm2#L12791):**

  ```lm2
  math.linear\cglm\mat4_transpose(input_m)
  ```

  **Implementation in header:** [mat4.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-549) · [LMX adapter: math.lm2:12781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12781)

  Source: [mat4.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-542) · [LMX adapter: math.lm2:12781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12781) · [mat4.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-549) · [LMX adapter: math.lm2:12781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12781)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_efc09ea4a688b1ea).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat4_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L12720)

  transpose mat4 and store in dest

  **Call shape [`glm_mat4_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L12720):**

  ```lm2
  math.linear\cglm\mat4_transpose_to(input_m input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  source matrix will not be transposed unless dest is m

  </details>

  **Implementation in header:** [mat4.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-521) · [LMX adapter: math.lm2:12708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12708)

  Source: [mat4.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-511) · [LMX adapter: math.lm2:12708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12708) · [mat4.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-521) · [LMX adapter: math.lm2:12708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12708)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0f2135b132e66b19).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L12853)

  copy all members of [mat] to [dest]

  **Call shape [`glm_mat4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L12853):**

  ```lm2
  math.linear\cglm\mat4_ucopy(input_mat input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  matrix may not be aligned, u stands for unaligned, this may be useful when
  copying a matrix from external source e.g. asset importer...

  </details>

  **Implementation in header:** [mat4.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-109) · [LMX adapter: math.lm2:12795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12795)

  Source: [mat4.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-98) · [LMX adapter: math.lm2:12795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12795) · [mat4.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-109) · [LMX adapter: math.lm2:12795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12795)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_efa85cefd03e3092).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\mat4_zero`](../../docs/core_catalog/bindings/math.lm2#L12906)

  make given matrix zero.

  **Call shape [`glm_mat4_zero`](../../docs/core_catalog/bindings/math.lm2#L12906):**

  ```lm2
  math.linear\cglm\mat4_zero(input_mat)
  ```

  **Implementation in header:** [mat4.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-200) · [LMX adapter: math.lm2:12873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12873)

  Source: [mat4.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-193) · [LMX adapter: math.lm2:12873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12873) · [mat4.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-200) · [LMX adapter: math.lm2:12873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12873)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_12bfb98b76ecff09).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\pickmatrix`](../../docs/core_catalog/bindings/math.lm2#L20365)

  define a picking region

  **Call shape [`glm_pickmatrix`](../../docs/core_catalog/bindings/math.lm2#L20365):**

  ```lm2
  math.linear\cglm\pickmatrix(input_center input_size input_vp input_dest)
  ```

  **Implementation in header:** [project.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=en#line-149) · [LMX adapter: math.lm2:20347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20347)

  Source: [project.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=en#line-139) · [LMX adapter: math.lm2:20347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20347) · [project.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=en#line-149) · [LMX adapter: math.lm2:20347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20347)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_df0278646d179916).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat4_copy`](../../docs/core_catalog/bindings/math.lm2#L12800)

  **Call shape [`glmc_mat4_copy`](../../docs/core_catalog/bindings/math.lm2#L12800):**

  ```lm2
  math.linear\cglm\glmc_mat4_copy(input_mat input_dest)
  ```

  **C implementation:** [mat4.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-19)

  Source: [mat4.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-26) · [LMX adapter: math.lm2:12795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12795) · [mat4.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3213789def1336b3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat4_det`](../../docs/core_catalog/bindings/math.lm2#L12862)

  **Call shape [`glmc_mat4_det`](../../docs/core_catalog/bindings/math.lm2#L12862):**

  ```lm2
  math.linear\cglm\glmc_mat4_det(input_mat)
  ```

  **C implementation:** [mat4.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-127)

  Source: [mat4.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-98) · [LMX adapter: math.lm2:12857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12857) · [mat4.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-127)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bdabbf5d261364c6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat4_identity`](../../docs/core_catalog/bindings/math.lm2#L12882)

  **Call shape [`glmc_mat4_identity`](../../docs/core_catalog/bindings/math.lm2#L12882):**

  ```lm2
  math.linear\cglm\glmc_mat4_identity(input_mat)
  ```

  **C implementation:** [mat4.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-25)

  Source: [mat4.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-30) · [LMX adapter: math.lm2:12873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12873) · [mat4.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6a30d7bdaa044b41).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat4_identity_array`](../../docs/core_catalog/bindings/math.lm2#L18304)

  **Call shape [`glmc_mat4_identity_array`](../../docs/core_catalog/bindings/math.lm2#L18304):**

  ```lm2
  math.linear\cglm\glmc_mat4_identity_array(input_mat input_count)
  ```

  **C implementation:** [mat4.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-31)

  Source: [mat4.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-34) · [LMX adapter: math.lm2:18298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18298) · [mat4.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2c896128b3ac1588).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat4_ins3`](../../docs/core_catalog/bindings/math.lm2#L16503)

  **Call shape [`glmc_mat4_ins3`](../../docs/core_catalog/bindings/math.lm2#L16503):**

  ```lm2
  math.linear\cglm\glmc_mat4_ins3(input_mat input_dest)
  ```

  **C implementation:** [mat4.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-55)

  Source: [mat4.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-50) · [LMX adapter: math.lm2:16497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16497) · [mat4.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-55)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d96d2043e94ead5b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat4_inv`](../../docs/core_catalog/bindings/math.lm2#L12806)

  **Call shape [`glmc_mat4_inv`](../../docs/core_catalog/bindings/math.lm2#L12806):**

  ```lm2
  math.linear\cglm\glmc_mat4_inv(input_mat input_dest)
  ```

  **C implementation:** [mat4.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-133)

  Source: [mat4.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-102) · [LMX adapter: math.lm2:12795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12795) · [mat4.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-133)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a73f0eddbc6b3015).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat4_inv_fast`](../../docs/core_catalog/bindings/math.lm2#L12812)

  **Call shape [`glmc_mat4_inv_fast`](../../docs/core_catalog/bindings/math.lm2#L12812):**

  ```lm2
  math.linear\cglm\glmc_mat4_inv_fast(input_mat input_dest)
  ```

  **C implementation:** [mat4.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-145)

  Source: [mat4.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-110) · [LMX adapter: math.lm2:12795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12795) · [mat4.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-145)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_80c9827f779ecbd5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat4_inv_precise`](../../docs/core_catalog/bindings/math.lm2#L12818)

  **Call shape [`glmc_mat4_inv_precise`](../../docs/core_catalog/bindings/math.lm2#L12818):**

  ```lm2
  math.linear\cglm\glmc_mat4_inv_precise(input_mat input_dest)
  ```

  **C implementation:** [mat4.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-139)

  Source: [mat4.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-106) · [LMX adapter: math.lm2:12795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12795) · [mat4.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-106) · [LMX adapter: math.lm2:12795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12795)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b82f9a839cc2f52a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat4_make`](../../docs/core_catalog/bindings/math.lm2#L13495)

  **Call shape [`glmc_mat4_make`](../../docs/core_catalog/bindings/math.lm2#L13495):**

  ```lm2
  math.linear\cglm\glmc_mat4_make(input_src input_dest)
  ```

  **C implementation:** [mat4.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-169)

  Source: [mat4.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-126) · [LMX adapter: math.lm2:13489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13489) · [mat4.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-169)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6498661a64de2cfe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat4_mul`](../../docs/core_catalog/bindings/math.lm2#L12665)

  **Call shape [`glmc_mat4_mul`](../../docs/core_catalog/bindings/math.lm2#L12665):**

  ```lm2
  math.linear\cglm\glmc_mat4_mul(input_m1 input_m2 input_dest)
  ```

  **C implementation:** [mat4.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-61)

  Source: [mat4.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-54) · [LMX adapter: math.lm2:12659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12659) · [mat4.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-61)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9a2f5f2d3ef418d1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat4_mulN`](../../docs/core_catalog/bindings/math.lm2#L18285)

  **Call shape [`glmc_mat4_mulN`](../../docs/core_catalog/bindings/math.lm2#L18285):**

  ```lm2
  math.linear\cglm\glmc_mat4_mulN(input_matrices input_len input_dest)
  ```

  **C implementation:** [mat4.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-67)

  Source: [mat4.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-58) · [LMX adapter: math.lm2:18277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18277) · [mat4.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-67)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4cacc0a6447e835d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat4_mulv`](../../docs/core_catalog/bindings/math.lm2#L18640)

  **Call shape [`glmc_mat4_mulv`](../../docs/core_catalog/bindings/math.lm2#L18640):**

  ```lm2
  math.linear\cglm\glmc_mat4_mulv(input_m input_v input_dest)
  ```

  **C implementation:** [mat4.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-73)

  Source: [mat4.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-62) · [LMX adapter: math.lm2:18633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18633) · [mat4.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-73)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_db52befa28de7620).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat4_mulv3`](../../docs/core_catalog/bindings/math.lm2#L18488)

  **Call shape [`glmc_mat4_mulv3`](../../docs/core_catalog/bindings/math.lm2#L18488):**

  ```lm2
  math.linear\cglm\glmc_mat4_mulv3(input_m input_v input_last input_dest)
  ```

  **C implementation:** [mat4.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-79)

  Source: [mat4.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-66) · [LMX adapter: math.lm2:18478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18478) · [mat4.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-79)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d682f19e481a33ca).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat4_pick3`](../../docs/core_catalog/bindings/math.lm2#L18232)

  **Call shape [`glmc_mat4_pick3`](../../docs/core_catalog/bindings/math.lm2#L18232):**

  ```lm2
  math.linear\cglm\glmc_mat4_pick3(input_mat input_dest)
  ```

  **C implementation:** [mat4.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-43)

  Source: [mat4.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-42) · [LMX adapter: math.lm2:18226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18226) · [mat4.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a5699a557d462ccc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat4_pick3t`](../../docs/core_catalog/bindings/math.lm2#L18238)

  **Call shape [`glmc_mat4_pick3t`](../../docs/core_catalog/bindings/math.lm2#L18238):**

  ```lm2
  math.linear\cglm\glmc_mat4_pick3t(input_mat input_dest)
  ```

  **C implementation:** [mat4.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-49)

  Source: [mat4.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-46) · [LMX adapter: math.lm2:18226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18226) · [mat4.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f3efd4daa396ab53).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat4_print`](../../docs/core_catalog/bindings/math.lm2#L17109)

  **Call shape [`glmc_mat4_print`](../../docs/core_catalog/bindings/math.lm2#L17109):**

  ```lm2
  math.linear\cglm\glmc_mat4_print(input_matrix input_ostream)
  ```

  **C implementation:** [io.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fio.c&lang=en#line-15)

  Source: [io.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fio.h&lang=en#line-20) · [LMX adapter: math.lm2:17103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17103) · [io.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fio.h&lang=en#line-20) · [LMX adapter: math.lm2:17103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17103)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_40a4b9ff625188bc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat4_rmc`](../../docs/core_catalog/bindings/math.lm2#L23395)

  **Call shape [`glmc_mat4_rmc`](../../docs/core_catalog/bindings/math.lm2#L23395):**

  ```lm2
  math.linear\cglm\glmc_mat4_rmc(input_r input_m input_c)
  ```

  **C implementation:** [mat4.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-163)

  Source: [mat4.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-122) · [LMX adapter: math.lm2:23386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23386) · [mat4.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-163)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a10cc9eb078f1c4e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat4_scale`](../../docs/core_catalog/bindings/math.lm2#L17148)

  **Call shape [`glmc_mat4_scale`](../../docs/core_catalog/bindings/math.lm2#L17148):**

  ```lm2
  math.linear\cglm\glmc_mat4_scale(input_m input_s)
  ```

  **C implementation:** [mat4.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-121)

  Source: [mat4.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-94) · [LMX adapter: math.lm2:17142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17142) · [mat4.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-121)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_428e2320b986de07).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat4_scale_p`](../../docs/core_catalog/bindings/math.lm2#L17154)

  **Call shape [`glmc_mat4_scale_p`](../../docs/core_catalog/bindings/math.lm2#L17154):**

  ```lm2
  math.linear\cglm\glmc_mat4_scale_p(input_m input_s)
  ```

  **C implementation:** [mat4.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-115)

  Source: [mat4.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-90) · [LMX adapter: math.lm2:17142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17142) · [mat4.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-115)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_aa6bdb924b2f1511).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat4_swap_col`](../../docs/core_catalog/bindings/math.lm2#L18194)

  **Call shape [`glmc_mat4_swap_col`](../../docs/core_catalog/bindings/math.lm2#L18194):**

  ```lm2
  math.linear\cglm\glmc_mat4_swap_col(input_mat input_col1 input_col2)
  ```

  **C implementation:** [mat4.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-151)

  Source: [mat4.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-114) · [LMX adapter: math.lm2:18187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18187) · [mat4.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-151)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_33321eeebb3119f4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat4_swap_row`](../../docs/core_catalog/bindings/math.lm2#L18213)

  **Call shape [`glmc_mat4_swap_row`](../../docs/core_catalog/bindings/math.lm2#L18213):**

  ```lm2
  math.linear\cglm\glmc_mat4_swap_row(input_mat input_row1 input_row2)
  ```

  **C implementation:** [mat4.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-157)

  Source: [mat4.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-118) · [LMX adapter: math.lm2:18206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18206) · [mat4.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-157)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d8acca9b7a7a1e82).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat4_textrans`](../../docs/core_catalog/bindings/math.lm2#L13886)

  **Call shape [`glmc_mat4_textrans`](../../docs/core_catalog/bindings/math.lm2#L13886):**

  ```lm2
  math.linear\cglm\glmc_mat4_textrans(input_sx input_sy input_rot input_tx input_ty input_dest)
  ```

  **C implementation:** [mat4.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-175)

  Source: [mat4.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-130) · [LMX adapter: math.lm2:13876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13876) · [mat4.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-175)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f3047d557bed9743).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat4_trace`](../../docs/core_catalog/bindings/math.lm2#L12740)

  **Call shape [`glmc_mat4_trace`](../../docs/core_catalog/bindings/math.lm2#L12740):**

  ```lm2
  math.linear\cglm\glmc_mat4_trace(input_m)
  ```

  **C implementation:** [mat4.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-85)

  Source: [mat4.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-70) · [LMX adapter: math.lm2:12735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12735) · [mat4.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-85)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_aedf7fd8481f08bb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat4_trace3`](../../docs/core_catalog/bindings/math.lm2#L12745)

  **Call shape [`glmc_mat4_trace3`](../../docs/core_catalog/bindings/math.lm2#L12745):**

  ```lm2
  math.linear\cglm\glmc_mat4_trace3(input_m)
  ```

  **C implementation:** [mat4.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-91)

  Source: [mat4.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-74) · [LMX adapter: math.lm2:12735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12735) · [mat4.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-91)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_90d3ea895843d49a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat4_transpose`](../../docs/core_catalog/bindings/math.lm2#L12785)

  **Call shape [`glmc_mat4_transpose`](../../docs/core_catalog/bindings/math.lm2#L12785):**

  ```lm2
  math.linear\cglm\glmc_mat4_transpose(input_m)
  ```

  **C implementation:** [mat4.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-109)

  Source: [mat4.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-86) · [LMX adapter: math.lm2:12781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12781) · [mat4.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-109)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6ab2824c086d3789).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat4_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L12713)

  **Call shape [`glmc_mat4_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L12713):**

  ```lm2
  math.linear\cglm\glmc_mat4_transpose_to(input_m input_dest)
  ```

  **C implementation:** [mat4.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-103)

  Source: [mat4.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-82) · [LMX adapter: math.lm2:12708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12708) · [mat4.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-103)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9eeb2a24b86b8ffb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L12825)

  DEPRECATED! use _copy, _ucopy versions

  **Call shape [`glmc_mat4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L12825):**

  ```lm2
  math.linear\cglm\glmc_mat4_ucopy(input_mat input_dest)
  ```

  **C implementation:** [mat4.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-13)

  Source: [mat4.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-16) · [LMX adapter: math.lm2:12795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12795) · [mat4.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-22) · [LMX adapter: math.lm2:12795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12795)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8d2de2f948e8e56c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_mat4_zero`](../../docs/core_catalog/bindings/math.lm2#L12887)

  **Call shape [`glmc_mat4_zero`](../../docs/core_catalog/bindings/math.lm2#L12887):**

  ```lm2
  math.linear\cglm\glmc_mat4_zero(input_mat)
  ```

  **C implementation:** [mat4.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-37)

  Source: [mat4.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-38) · [LMX adapter: math.lm2:12873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12873) · [mat4.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_01c42f042c6e41b3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_pickmatrix`](../../docs/core_catalog/bindings/math.lm2#L20356)

  **Call shape [`glmc_pickmatrix`](../../docs/core_catalog/bindings/math.lm2#L20356):**

  ```lm2
  math.linear\cglm\glmc_pickmatrix(input_center input_size input_vp input_dest)
  ```

  **C implementation:** [project.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fproject.c&lang=en#line-37)

  Source: [project.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fproject.h&lang=en#line-34) · [LMX adapter: math.lm2:20347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20347) · [project.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fproject.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_249d66d86f0357b2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat4_`](../../docs/core_catalog/bindings/math.lm2#L8897)

  **Call shape [`glms_mat4_`](../../docs/core_catalog/bindings/math.lm2#L8897):**

  ```lm2
  math.linear\cglm\glms_mat4_(input_arg1)
  ```

  <details>
  <summary>Implementation in header — source variants (27)</summary>

  - [applesimd.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=en#line-115) · [LMX adapter: math.lm2:8890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8890)
  - [mat4.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-79) · [LMX adapter: math.lm2:8890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8890)
  - [mat4.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-93) · [LMX adapter: math.lm2:8890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8890)
  - [mat4.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-115) · [LMX adapter: math.lm2:8890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8890)
  - [mat4.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-131) · [LMX adapter: math.lm2:8890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8890)
  - [mat4.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-147) · [LMX adapter: math.lm2:8890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8890)
  - [mat4.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-161) · [LMX adapter: math.lm2:8890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8890)
  - [mat4.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-177) · [LMX adapter: math.lm2:8890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8890)
  - [mat4.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-192) · [LMX adapter: math.lm2:8890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8890)
  - [mat4.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-213) · [LMX adapter: math.lm2:8890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8890)
  - [mat4.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-240) · [LMX adapter: math.lm2:8890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8890)
  - [mat4.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-260) · [LMX adapter: math.lm2:8890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8890)
  - [mat4.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-275) · [LMX adapter: math.lm2:8890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8890)
  - [mat4.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-288) · [LMX adapter: math.lm2:8890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8890)
  - [mat4.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-300) · [LMX adapter: math.lm2:8890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8890)
  - [mat4.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-316) · [LMX adapter: math.lm2:8890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8890)
  - [mat4.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-330) · [LMX adapter: math.lm2:8890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8890)
  - [mat4.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-346) · [LMX adapter: math.lm2:8890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8890)
  - [mat4.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-362) · [LMX adapter: math.lm2:8890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8890)
  - [mat4.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-376) · [LMX adapter: math.lm2:8890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8890)
  - [mat4.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-388) · [LMX adapter: math.lm2:8890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8890)
  - [mat4.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-408) · [LMX adapter: math.lm2:8890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8890)
  - [mat4.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-424) · [LMX adapter: math.lm2:8890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8890)
  - [mat4.h:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-439) · [LMX adapter: math.lm2:8890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8890)
  - [mat4.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-460) · [LMX adapter: math.lm2:8890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8890)
  - [mat4.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-472) · [LMX adapter: math.lm2:8890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8890)
  - [mat4.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-490) · [LMX adapter: math.lm2:8890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8890)

  </details>

  Source: [applesimd.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=en#line-115) · [LMX adapter: math.lm2:8890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8890) · [applesimd.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=en#line-115) · [LMX adapter: math.lm2:8890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8890)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_895e1970b4127dfc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat4_copy`](../../docs/core_catalog/bindings/math.lm2#L13140)

  **Call shape [`glms_mat4_copy`](../../docs/core_catalog/bindings/math.lm2#L13140):**

  ```lm2
  math.linear\cglm\glms_mat4_copy(input_mat)
  ```

  **Implementation in header:** [mat4.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-93) · [LMX adapter: math.lm2:13135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13135)

  Source: [mat4.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-93) · [LMX adapter: math.lm2:13135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13135) · [mat4.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-88) · [LMX adapter: math.lm2:13135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13135)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_120c9b077cc7a096).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat4_det`](../../docs/core_catalog/bindings/math.lm2#L13164)

  **Call shape [`glms_mat4_det`](../../docs/core_catalog/bindings/math.lm2#L13164):**

  ```lm2
  math.linear\cglm\glms_mat4_det(input_mat)
  ```

  **Implementation in header:** [mat4.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-376) · [LMX adapter: math.lm2:13159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13159)

  Source: [mat4.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-376) · [LMX adapter: math.lm2:13159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13159) · [mat4.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-370) · [LMX adapter: math.lm2:13159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13159)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_297fca80c2e428b8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat4_identity`](../../docs/core_catalog/bindings/math.lm2#L24463)

  **Call shape [`glms_mat4_identity`](../../docs/core_catalog/bindings/math.lm2#L24463):**

  ```lm2
  math.linear\cglm\glms_mat4_identity()
  ```

  **Implementation in header:** [mat4.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-115) · [LMX adapter: math.lm2:24458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24458)

  Source: [mat4.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-115) · [LMX adapter: math.lm2:24458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24458)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b2cdb806c8a617b5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat4_identity_array`](../../docs/core_catalog/bindings/math.lm2#L19471)

  **Call shape [`glms_mat4_identity_array`](../../docs/core_catalog/bindings/math.lm2#L19471):**

  ```lm2
  math.linear\cglm\glms_mat4_identity_array(input_mat input_count)
  ```

  **Implementation in header:** [mat4.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-131) · [LMX adapter: math.lm2:19464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19464)

  Source: [mat4.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-131) · [LMX adapter: math.lm2:19464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19464) · [mat4.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-127) · [LMX adapter: math.lm2:19464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19464)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_72d717c85b91e357).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat4_ins3`](../../docs/core_catalog/bindings/math.lm2#L16809)

  **Call shape [`glms_mat4_ins3`](../../docs/core_catalog/bindings/math.lm2#L16809):**

  ```lm2
  math.linear\cglm\glms_mat4_ins3(input_mat input_dest)
  ```

  **Implementation in header:** [mat4.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-192) · [LMX adapter: math.lm2:16800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16800)

  Source: [mat4.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-192) · [LMX adapter: math.lm2:16800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16800) · [mat4.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-187) · [LMX adapter: math.lm2:16800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16800)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e8ebf636080c57cc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat4_inv`](../../docs/core_catalog/bindings/math.lm2#L13145)

  **Call shape [`glms_mat4_inv`](../../docs/core_catalog/bindings/math.lm2#L13145):**

  ```lm2
  math.linear\cglm\glms_mat4_inv(input_mat)
  ```

  **Implementation in header:** [mat4.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-388) · [LMX adapter: math.lm2:13135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13135)

  Source: [mat4.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-388) · [LMX adapter: math.lm2:13135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13135) · [mat4.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-383) · [LMX adapter: math.lm2:13135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13135)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_96bdb9c393e6d4db).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat4_inv_fast`](../../docs/core_catalog/bindings/math.lm2#L13150)

  **Call shape [`glms_mat4_inv_fast`](../../docs/core_catalog/bindings/math.lm2#L13150):**

  ```lm2
  math.linear\cglm\glms_mat4_inv_fast(input_mat)
  ```

  **Implementation in header:** [mat4.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-408) · [LMX adapter: math.lm2:13135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13135)

  Source: [mat4.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-408) · [LMX adapter: math.lm2:13135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13135) · [mat4.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-403) · [LMX adapter: math.lm2:13135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13135)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e7375195aa6bea46).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat4_make`](../../docs/core_catalog/bindings/math.lm2#L8968)

  **Call shape [`glms_mat4_make`](../../docs/core_catalog/bindings/math.lm2#L8968):**

  ```lm2
  math.linear\cglm\glms_mat4_make(input_src)
  ```

  **Implementation in header:** [mat4.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-472) · [LMX adapter: math.lm2:8962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8962)

  Source: [mat4.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-472) · [LMX adapter: math.lm2:8962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8962) · [mat4.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-467) · [LMX adapter: math.lm2:8962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8962)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2c29bd63e98c87a5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat4_mul`](../../docs/core_catalog/bindings/math.lm2#L13063)

  **Call shape [`glms_mat4_mul`](../../docs/core_catalog/bindings/math.lm2#L13063):**

  ```lm2
  math.linear\cglm\glms_mat4_mul(input_m1 input_m2)
  ```

  **Implementation in header:** [mat4.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-213) · [LMX adapter: math.lm2:13057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13057)

  Source: [mat4.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-213) · [LMX adapter: math.lm2:13057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13057) · [mat4.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-207) · [LMX adapter: math.lm2:13057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13057)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0443a9e23c4f96b0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat4_mulN`](../../docs/core_catalog/bindings/math.lm2#L19459)

  **Call shape [`glms_mat4_mulN`](../../docs/core_catalog/bindings/math.lm2#L19459):**

  ```lm2
  math.linear\cglm\glms_mat4_mulN(input_matrices input_len)
  ```

  **Implementation in header:** [mat4.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-240) · [LMX adapter: math.lm2:19451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19451)

  Source: [mat4.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-240) · [LMX adapter: math.lm2:19451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19451) · [mat4.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-235) · [LMX adapter: math.lm2:19451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19451)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_815a05a8d935e49f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat4_mulv`](../../docs/core_catalog/bindings/math.lm2#L19570)

  **Call shape [`glms_mat4_mulv`](../../docs/core_catalog/bindings/math.lm2#L19570):**

  ```lm2
  math.linear\cglm\glms_mat4_mulv(input_m input_v)
  ```

  **Implementation in header:** [mat4.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-260) · [LMX adapter: math.lm2:19562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19562)

  Source: [mat4.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-260) · [LMX adapter: math.lm2:19562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19562) · [mat4.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-254) · [LMX adapter: math.lm2:19562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19562)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b431a7ae01ffc8a2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat4_mulv3`](../../docs/core_catalog/bindings/math.lm2#L19529)

  **Call shape [`glms_mat4_mulv3`](../../docs/core_catalog/bindings/math.lm2#L19529):**

  ```lm2
  math.linear\cglm\glms_mat4_mulv3(input_m input_v input_last)
  ```

  **Implementation in header:** [mat4.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-316) · [LMX adapter: math.lm2:19517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19517)

  Source: [mat4.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-316) · [LMX adapter: math.lm2:19517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19517) · [mat4.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-311) · [LMX adapter: math.lm2:19517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19517)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_652925a7498585a0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat4_pick3`](../../docs/core_catalog/bindings/math.lm2#L13173)

  **Call shape [`glms_mat4_pick3`](../../docs/core_catalog/bindings/math.lm2#L13173):**

  ```lm2
  math.linear\cglm\glms_mat4_pick3(input_mat)
  ```

  **Implementation in header:** [mat4.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-161) · [LMX adapter: math.lm2:13168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13168)

  Source: [mat4.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-161) · [LMX adapter: math.lm2:13168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13168) · [mat4.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-156) · [LMX adapter: math.lm2:13168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13168)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ed352ec5fa8723dd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat4_pick3t`](../../docs/core_catalog/bindings/math.lm2#L13178)

  **Call shape [`glms_mat4_pick3t`](../../docs/core_catalog/bindings/math.lm2#L13178):**

  ```lm2
  math.linear\cglm\glms_mat4_pick3t(input_mat)
  ```

  **Implementation in header:** [mat4.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-177) · [LMX adapter: math.lm2:13168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13168)

  Source: [mat4.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-177) · [LMX adapter: math.lm2:13168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13168) · [mat4.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-172) · [LMX adapter: math.lm2:13168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13168)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b829653aab7cb700).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat4_print`](../../docs/core_catalog/bindings/math.lm2#L18743)

  Functions: CGLM_INLINE void glms_mat4_print(mat4s matrix, FILE *ostream); CGLM_INLINE void glms_mat3_print(mat3s matrix, FILE *ostream); CGLM_INLINE void glms_vec4_print(vec4s vec, FILE *ostream); CGLM_INLINE void glms_ivec4_print(ivec3s vec, FILE *ostream); CGLM_INLINE void glms_vec3_print(vec3s vec, FILE *ostream); CGLM_INLINE void glms_ivec3_print(ivec3s vec, FILE *ostream); CGLM_INLINE void glms_vec2_print(vec2s vec, FILE *ostream); CGLM_INLINE void glms_ivec2_print(ivec3s vec, FILE *ostream); CGLM_INLINE void glms_versor_print(versor vec, FILE *ostream); CGLM_INLINE void glms_aabb_print(vec3s bbox[2], const char *tag, FILE *ostream);

  **Call shape [`glms_mat4_print`](../../docs/core_catalog/bindings/math.lm2#L18743):**

  ```lm2
  math.linear\cglm\glms_mat4_print(input_matrix input_ostream)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Functions: CGLM_INLINE void glms_mat4_print(mat4s matrix, FILE *ostream); CGLM_INLINE void glms_mat3_print(mat3s matrix, FILE *ostream); CGLM_INLINE void glms_vec4_print(vec4s vec, FILE *ostream); CGLM_INLINE void glms_ivec4_print(ivec3s vec, FILE *ostream); CGLM_INLINE void glms_vec3_print(vec3s vec, FILE *ostream); CGLM_INLINE void glms_ivec3_print(ivec3s vec, FILE *ostream); CGLM_INLINE void glms_vec2_print(vec2s vec, FILE *ostream); CGLM_INLINE void glms_ivec2_print(ivec3s vec, FILE *ostream); CGLM_INLINE void glms_versor_print(versor vec, FILE *ostream); CGLM_INLINE void glms_aabb_print(vec3s bbox[2], const char *tag, FILE *ostream);

  </details>

  **Implementation in header:** [io.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-34) · [LMX adapter: math.lm2:18733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18733)

  Source: [io.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-8) · [LMX adapter: math.lm2:18733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18733) · [io.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-34) · [LMX adapter: math.lm2:18733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18733)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ad4888263904b46e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat4_rmc`](../../docs/core_catalog/bindings/math.lm2#L23844)

  **Call shape [`glms_mat4_rmc`](../../docs/core_catalog/bindings/math.lm2#L23844):**

  ```lm2
  math.linear\cglm\glms_mat4_rmc(input_r input_m input_c)
  ```

  **Implementation in header:** [mat4.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-460) · [LMX adapter: math.lm2:23835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23835)

  Source: [mat4.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-460) · [LMX adapter: math.lm2:23835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23835) · [mat4.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-454) · [LMX adapter: math.lm2:23835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23835)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_67db02e1e1ebb798).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat4_scale`](../../docs/core_catalog/bindings/math.lm2#L18808)

  **Call shape [`glms_mat4_scale`](../../docs/core_catalog/bindings/math.lm2#L18808):**

  ```lm2
  math.linear\cglm\glms_mat4_scale(input_m input_s)
  ```

  **Implementation in header:** [mat4.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-362) · [LMX adapter: math.lm2:18801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18801)

  Source: [mat4.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-362) · [LMX adapter: math.lm2:18801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18801) · [mat4.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-356) · [LMX adapter: math.lm2:18801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18801)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_749d9187635cb702).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat4_scale_p`](../../docs/core_catalog/bindings/math.lm2#L18814)

  **Call shape [`glms_mat4_scale_p`](../../docs/core_catalog/bindings/math.lm2#L18814):**

  ```lm2
  math.linear\cglm\glms_mat4_scale_p(input_m input_s)
  ```

  **Implementation in header:** [mat4.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-346) · [LMX adapter: math.lm2:18801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18801)

  Source: [mat4.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-346) · [LMX adapter: math.lm2:18801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18801) · [mat4.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-340) · [LMX adapter: math.lm2:18801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18801)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a7c6138f7a86567f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat4_swap_col`](../../docs/core_catalog/bindings/math.lm2#L19418)

  **Call shape [`glms_mat4_swap_col`](../../docs/core_catalog/bindings/math.lm2#L19418):**

  ```lm2
  math.linear\cglm\glms_mat4_swap_col(input_mat input_col1 input_col2)
  ```

  **Implementation in header:** [mat4.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-424) · [LMX adapter: math.lm2:19408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19408)

  Source: [mat4.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-424) · [LMX adapter: math.lm2:19408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19408) · [mat4.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-418) · [LMX adapter: math.lm2:19408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19408)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fe55c4653a45c443).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat4_swap_row`](../../docs/core_catalog/bindings/math.lm2#L19432)

  **Call shape [`glms_mat4_swap_row`](../../docs/core_catalog/bindings/math.lm2#L19432):**

  ```lm2
  math.linear\cglm\glms_mat4_swap_row(input_mat input_row1 input_row2)
  ```

  **Implementation in header:** [mat4.h:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-439) · [LMX adapter: math.lm2:19422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19422)

  Source: [mat4.h:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-439) · [LMX adapter: math.lm2:19422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19422) · [mat4.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-432) · [LMX adapter: math.lm2:19422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19422)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_72e29cba8eed1c2b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat4_textrans`](../../docs/core_catalog/bindings/math.lm2#L9630)

  **Call shape [`glms_mat4_textrans`](../../docs/core_catalog/bindings/math.lm2#L9630):**

  ```lm2
  math.linear\cglm\glms_mat4_textrans(input_sx input_sy input_rot input_tx input_ty)
  ```

  **Implementation in header:** [mat4.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-490) · [LMX adapter: math.lm2:9616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9616)

  Source: [mat4.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-490) · [LMX adapter: math.lm2:9616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9616) · [mat4.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-483) · [LMX adapter: math.lm2:9616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9616)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f6142efb7075361c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat4_trace`](../../docs/core_catalog/bindings/math.lm2#L13099)

  **Call shape [`glms_mat4_trace`](../../docs/core_catalog/bindings/math.lm2#L13099):**

  ```lm2
  math.linear\cglm\glms_mat4_trace(input_m)
  ```

  **Implementation in header:** [mat4.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-275) · [LMX adapter: math.lm2:13094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13094)

  Source: [mat4.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-275) · [LMX adapter: math.lm2:13094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13094) · [mat4.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-271) · [LMX adapter: math.lm2:13094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13094)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_93126aa0c10451a8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat4_trace3`](../../docs/core_catalog/bindings/math.lm2#L13104)

  **Call shape [`glms_mat4_trace3`](../../docs/core_catalog/bindings/math.lm2#L13104):**

  ```lm2
  math.linear\cglm\glms_mat4_trace3(input_m)
  ```

  **Implementation in header:** [mat4.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-288) · [LMX adapter: math.lm2:13094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13094)

  Source: [mat4.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-288) · [LMX adapter: math.lm2:13094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13094) · [mat4.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-284) · [LMX adapter: math.lm2:13094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13094)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6a7231b863ac1f01).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat4_transpose`](../../docs/core_catalog/bindings/math.lm2#L13053)

  **Call shape [`glms_mat4_transpose`](../../docs/core_catalog/bindings/math.lm2#L13053):**

  ```lm2
  math.linear\cglm\glms_mat4_transpose(input_m)
  ```

  **Implementation in header:** [mat4.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-330) · [LMX adapter: math.lm2:13041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13041)

  Source: [mat4.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-330) · [LMX adapter: math.lm2:13041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13041) · [mat4.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-325) · [LMX adapter: math.lm2:13041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13041)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_04c4444955d0a31b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L13155)

  **Call shape [`glms_mat4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L13155):**

  ```lm2
  math.linear\cglm\glms_mat4_ucopy(input_mat)
  ```

  **Implementation in header:** [mat4.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-79) · [LMX adapter: math.lm2:13135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13135)

  Source: [mat4.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-79) · [LMX adapter: math.lm2:13135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13135) · [mat4.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-74) · [LMX adapter: math.lm2:13135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13135)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3a6e8840ba194874).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_mat4_zero`](../../docs/core_catalog/bindings/math.lm2#L24468)

  **Call shape [`glms_mat4_zero`](../../docs/core_catalog/bindings/math.lm2#L24468):**

  ```lm2
  math.linear\cglm\glms_mat4_zero()
  ```

  **Implementation in header:** [mat4.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-147) · [LMX adapter: math.lm2:24458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24458)

  Source: [mat4.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-147) · [LMX adapter: math.lm2:24458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24458)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e5e18573c5fc1593).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
