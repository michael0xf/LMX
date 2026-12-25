# Matrices and linear systems — 2

Matrices and linear systems — the cglm, libfixmatrix and linmath.h libraries.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math.linear`.

Matrix dimensions are explicit. In cglm names, `matCxR` means C columns and R rows; `mat4` is a 4 × 4 matrix. Matrix multiplication respects the inner dimension and factor order; transposition exchanges rows and columns.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| linmath.h | [Help](../../docs/core_catalog/bindings/base_linmath.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_linmath.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L33082) | Small float vector, matrix and quaternion operations. |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lm2) · [Example](../../docs/core_catalog/bindings/help/extras_cglm.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8586) | Vectors, matrices, quaternions and graphics transforms. |
| libfixmatrix | [Help](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lm2) · [Example](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L32319) | Small matrices, vectors and quaternions built on libfixmath Q16.16 values. |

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

- [`math.linear\glms_mat4x2_`](../../docs/core_catalog/bindings/math.lm2#L28800)

  Zero out the mat4x2s (dest).

  **Result:** [out] dest constructed mat4x2s from raw pointer

  **Call shape [`glms_mat4x2_`](../../docs/core_catalog/bindings/math.lm2#L28800):**

  ```lm2
  math.linear\cglm\glms_mat4x2_(input_arg1)
  ```

  <a id="worked-capi_1c23da14ac49a9b6"></a>
  **LMX example · `glms_mat4x2_`**

  Collect the inputs of `glms_mat4x2_` in one method description.

  ```lm2
  ReadGlmsMat4x2:
      inputZero1 :math.linear\cglm\zero
      return: math.linear\cglm\mat4x2s
      run:
          return: math.linear\cglm\glms_mat4x2_(inputZero1)
  ```

  Calling `run` yields a `mat4x2s` value that another method of the same input type can receive.

  <details>
  <summary>Implementation in header — source variants (6)</summary>

  - [mat4x2.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-45) · [LMX adapter: math.lm2:28792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28792)
  - [mat4x2.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-59) · [LMX adapter: math.lm2:28792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28792)
  - [mat4x2.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-78) · [LMX adapter: math.lm2:28792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28792)
  - [mat4x2.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-93) · [LMX adapter: math.lm2:28792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28792)
  - [mat4x2.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-107) · [LMX adapter: math.lm2:28792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28792)
  - [mat4x2.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-121) · [LMX adapter: math.lm2:28792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28792)

  </details>

  Source: [mat4x2.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-38) · [LMX adapter: math.lm2:28792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28792) · [mat4x2.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-45) · [LMX adapter: math.lm2:28792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28792)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1c23da14ac49a9b6).

  <a id="reading-method-capi_1c23da14ac49a9b6"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat4x2_make`](../../docs/core_catalog/bindings/math.lm2#L8737)

  **Call shape [`glms_mat4x2_make`](../../docs/core_catalog/bindings/math.lm2#L8737):**

  ```lm2
  math.linear\cglm\glms_mat4x2_make(input_src)
  ```

  **Implementation in header:** [mat4x2.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-59) · [LMX adapter: math.lm2:8731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8731)

  Source: [mat4x2.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-59) · [LMX adapter: math.lm2:8731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8731) · [mat4x2.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-54) · [LMX adapter: math.lm2:8731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8731)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6b31b5564da5c6ed).

  <a id="reading-method-capi_6b31b5564da5c6ed"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat4x2_mul`](../../docs/core_catalog/bindings/math.lm2#L19171)

  **Call shape [`glms_mat4x2_mul`](../../docs/core_catalog/bindings/math.lm2#L19171):**

  ```lm2
  math.linear\cglm\glms_mat4x2_mul(input_m1 input_m2)
  ```

  **Implementation in header:** [mat4x2.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-78) · [LMX adapter: math.lm2:19163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19163)

  Source: [mat4x2.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-78) · [LMX adapter: math.lm2:19163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19163) · [mat4x2.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-72) · [LMX adapter: math.lm2:19163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19163)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6586f8a41405bbc6).

  <a id="reading-method-capi_6586f8a41405bbc6"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat4x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L19185)

  **Call shape [`glms_mat4x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L19185):**

  ```lm2
  math.linear\cglm\glms_mat4x2_mulv(input_m input_v)
  ```

  **Implementation in header:** [mat4x2.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-93) · [LMX adapter: math.lm2:19176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19176)

  Source: [mat4x2.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-93) · [LMX adapter: math.lm2:19176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19176) · [mat4x2.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-87) · [LMX adapter: math.lm2:19176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19176)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3e953267f579c313).

  <a id="reading-method-capi_3e953267f579c313"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat4x2_scale`](../../docs/core_catalog/bindings/math.lm2#L19158)

  **Call shape [`glms_mat4x2_scale`](../../docs/core_catalog/bindings/math.lm2#L19158):**

  ```lm2
  math.linear\cglm\glms_mat4x2_scale(input_m input_s)
  ```

  **Implementation in header:** [mat4x2.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-121) · [LMX adapter: math.lm2:19150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19150)

  Source: [mat4x2.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-121) · [LMX adapter: math.lm2:19150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19150) · [mat4x2.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-116) · [LMX adapter: math.lm2:19150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19150)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_410664c1e958edfa).

  <a id="reading-method-capi_410664c1e958edfa"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat4x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L12758)

  **Call shape [`glms_mat4x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L12758):**

  ```lm2
  math.linear\cglm\glms_mat4x2_transpose(input_m)
  ```

  **Implementation in header:** [mat4x2.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-107) · [LMX adapter: math.lm2:12753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12753)

  Source: [mat4x2.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-107) · [LMX adapter: math.lm2:12753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12753) · [mat4x2.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-102) · [LMX adapter: math.lm2:12753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12753)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_49a88a16153fcd14).

  <a id="reading-method-capi_49a88a16153fcd14"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat4x2_zero`](../../docs/core_catalog/bindings/math.lm2#L23899)

  **Call shape [`glms_mat4x2_zero`](../../docs/core_catalog/bindings/math.lm2#L23899):**

  ```lm2
  math.linear\cglm\glms_mat4x2_zero()
  ```

  **Implementation in header:** [mat4x2.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-45) · [LMX adapter: math.lm2:23894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23894)

  Source: [mat4x2.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-45) · [LMX adapter: math.lm2:23894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23894)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_022077fd22a8c29e).

  <a id="reading-method-capi_022077fd22a8c29e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat4x3_`](../../docs/core_catalog/bindings/math.lm2#L28812)

  Zero out the mat4x3s (dest).

  **Result:** [out] dest constructed mat4x3s from raw pointer

  **Call shape [`glms_mat4x3_`](../../docs/core_catalog/bindings/math.lm2#L28812):**

  ```lm2
  math.linear\cglm\glms_mat4x3_(input_arg1)
  ```

  <details>
  <summary>Implementation in header — source variants (6)</summary>

  - [mat4x3.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-44) · [LMX adapter: math.lm2:28804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28804)
  - [mat4x3.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-58) · [LMX adapter: math.lm2:28804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28804)
  - [mat4x3.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-77) · [LMX adapter: math.lm2:28804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28804)
  - [mat4x3.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-92) · [LMX adapter: math.lm2:28804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28804)
  - [mat4x3.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-106) · [LMX adapter: math.lm2:28804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28804)
  - [mat4x3.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-120) · [LMX adapter: math.lm2:28804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28804)

  </details>

  Source: [mat4x3.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-37) · [LMX adapter: math.lm2:28804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28804) · [mat4x3.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-44) · [LMX adapter: math.lm2:28804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28804)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_53bdcf1bd000a97d).

  <a id="reading-method-capi_53bdcf1bd000a97d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat4x3_make`](../../docs/core_catalog/bindings/math.lm2#L8747)

  **Call shape [`glms_mat4x3_make`](../../docs/core_catalog/bindings/math.lm2#L8747):**

  ```lm2
  math.linear\cglm\glms_mat4x3_make(input_src)
  ```

  **Implementation in header:** [mat4x3.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-58) · [LMX adapter: math.lm2:8741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8741)

  Source: [mat4x3.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-58) · [LMX adapter: math.lm2:8741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8741) · [mat4x3.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-53) · [LMX adapter: math.lm2:8741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8741)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bcaf2da18de9ec99).

  <a id="reading-method-capi_bcaf2da18de9ec99"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat4x3_mul`](../../docs/core_catalog/bindings/math.lm2#L19289)

  **Call shape [`glms_mat4x3_mul`](../../docs/core_catalog/bindings/math.lm2#L19289):**

  ```lm2
  math.linear\cglm\glms_mat4x3_mul(input_m1 input_m2)
  ```

  **Implementation in header:** [mat4x3.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-77) · [LMX adapter: math.lm2:19281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19281)

  Source: [mat4x3.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-77) · [LMX adapter: math.lm2:19281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19281) · [mat4x3.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-71) · [LMX adapter: math.lm2:19281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19281)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e0899c66149c37fb).

  <a id="reading-method-capi_e0899c66149c37fb"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat4x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L19303)

  **Call shape [`glms_mat4x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L19303):**

  ```lm2
  math.linear\cglm\glms_mat4x3_mulv(input_m input_v)
  ```

  **Implementation in header:** [mat4x3.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-92) · [LMX adapter: math.lm2:19294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19294)

  Source: [mat4x3.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-92) · [LMX adapter: math.lm2:19294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19294) · [mat4x3.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-86) · [LMX adapter: math.lm2:19294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19294)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_458d2de486e547b7).

  <a id="reading-method-capi_458d2de486e547b7"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat4x3_scale`](../../docs/core_catalog/bindings/math.lm2#L19276)

  **Call shape [`glms_mat4x3_scale`](../../docs/core_catalog/bindings/math.lm2#L19276):**

  ```lm2
  math.linear\cglm\glms_mat4x3_scale(input_m input_s)
  ```

  **Implementation in header:** [mat4x3.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-120) · [LMX adapter: math.lm2:19268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19268)

  Source: [mat4x3.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-120) · [LMX adapter: math.lm2:19268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19268) · [mat4x3.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-115) · [LMX adapter: math.lm2:19268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19268)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c8a797436cc2610a).

  <a id="reading-method-capi_c8a797436cc2610a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat4x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L12799)

  **Call shape [`glms_mat4x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L12799):**

  ```lm2
  math.linear\cglm\glms_mat4x3_transpose(input_m)
  ```

  **Implementation in header:** [mat4x3.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-106) · [LMX adapter: math.lm2:12794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12794)

  Source: [mat4x3.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-106) · [LMX adapter: math.lm2:12794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12794) · [mat4x3.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-101) · [LMX adapter: math.lm2:12794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12794)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4603411aef22a3c4).

  <a id="reading-method-capi_4603411aef22a3c4"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat4x3_zero`](../../docs/core_catalog/bindings/math.lm2#L23907)

  **Call shape [`glms_mat4x3_zero`](../../docs/core_catalog/bindings/math.lm2#L23907):**

  ```lm2
  math.linear\cglm\glms_mat4x3_zero()
  ```

  **Implementation in header:** [mat4x3.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-44) · [LMX adapter: math.lm2:23902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23902)

  Source: [mat4x3.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-44) · [LMX adapter: math.lm2:23902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23902)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_645daca3d2a3cfa1).

  <a id="reading-method-capi_645daca3d2a3cfa1"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4x4_add`](../../docs/core_catalog/bindings/math.lm2#L33276)

  **Call shape [`mat4x4_add`](../../docs/core_catalog/bindings/math.lm2#L33276):**

  ```lm2
  math.linear\linmath\mat4x4_add(input_M input_a input_b)
  ```

  **Implementation in header:** [linmath.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-140) · [LMX adapter: math.lm2:33269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33269)

  Source: [linmath.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-140) · [LMX adapter: math.lm2:33269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33269)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_a91b25f97bef8e88).

  <a id="reading-method-capi_a91b25f97bef8e88"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4x4_arcball`](../../docs/core_catalog/bindings/math.lm2#L33319)

  **Call shape [`mat4x4_arcball`](../../docs/core_catalog/bindings/math.lm2#L33319):**

  ```lm2
  math.linear\linmath\mat4x4_arcball(input_R input_M input__a input__b input_s)
  ```

  **Implementation in header:** [linmath.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-576) · [LMX adapter: math.lm2:33308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33308)

  Source: [linmath.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-576) · [LMX adapter: math.lm2:33308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33308)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_8ccb6d15de0c0dc7).

  <a id="reading-method-capi_8ccb6d15de0c0dc7"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4x4_col`](../../docs/core_catalog/bindings/math.lm2#L33580)

  **Call shape [`mat4x4_col`](../../docs/core_catalog/bindings/math.lm2#L33580):**

  ```lm2
  math.linear\linmath\mat4x4_col(input_r input_M input_i)
  ```

  **Implementation in header:** [linmath.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-125) · [LMX adapter: math.lm2:33572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33572)

  Source: [linmath.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-125) · [LMX adapter: math.lm2:33572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33572)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_09c54dc7816ec8e4).

  <a id="reading-method-capi_09c54dc7816ec8e4"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4x4_dup`](../../docs/core_catalog/bindings/math.lm2#L33168)

  **Call shape [`mat4x4_dup`](../../docs/core_catalog/bindings/math.lm2#L33168):**

  ```lm2
  math.linear\linmath\mat4x4_dup(input_M input_N)
  ```

  **Implementation in header:** [linmath.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-113) · [LMX adapter: math.lm2:33162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33162)

  Source: [linmath.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-113) · [LMX adapter: math.lm2:33162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33162)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_8dea46093a5fda1a).

  <a id="reading-method-capi_8dea46093a5fda1a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4x4_from_vec3_mul_outer`](../../docs/core_catalog/bindings/math.lm2#L33342)

  **Call shape [`mat4x4_from_vec3_mul_outer`](../../docs/core_catalog/bindings/math.lm2#L33342):**

  ```lm2
  math.linear\linmath\mat4x4_from_vec3_mul_outer(input_M input_a input_b)
  ```

  **Implementation in header:** [linmath.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-202) · [LMX adapter: math.lm2:33335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33335)

  Source: [linmath.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-202) · [LMX adapter: math.lm2:33335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33335)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_9b2da424afddb6fa).

  <a id="reading-method-capi_9b2da424afddb6fa"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4x4_frustum`](../../docs/core_catalog/bindings/math.lm2#L33146)

  **Call shape [`mat4x4_frustum`](../../docs/core_catalog/bindings/math.lm2#L33146):**

  ```lm2
  math.linear\linmath\mat4x4_frustum(input_M input_l input_r input_b input_t input_n input_f)
  ```

  **Implementation in header:** [linmath.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-342) · [LMX adapter: math.lm2:33135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33135)

  Source: [linmath.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-342) · [LMX adapter: math.lm2:33135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33135)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_c977f362f4cc7b41).

  <a id="reading-method-capi_c977f362f4cc7b41"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4x4_identity`](../../docs/core_catalog/bindings/math.lm2#L33090)

  **Call shape [`mat4x4_identity`](../../docs/core_catalog/bindings/math.lm2#L33090):**

  ```lm2
  math.linear\linmath\mat4x4_identity(input_M)
  ```

  **Implementation in header:** [linmath.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-106) · [LMX adapter: math.lm2:33086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33086)

  Source: [linmath.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-106) · [LMX adapter: math.lm2:33086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33086)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_8afa026c8a3953bb).

  <a id="reading-method-capi_8afa026c8a3953bb"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4x4_invert`](../../docs/core_catalog/bindings/math.lm2#L33194)

  **Call shape [`mat4x4_invert`](../../docs/core_catalog/bindings/math.lm2#L33194):**

  ```lm2
  math.linear\linmath\mat4x4_invert(input_T input_M)
  ```

  **Implementation in header:** [linmath.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-278) · [LMX adapter: math.lm2:33188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33188)

  Source: [linmath.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-278) · [LMX adapter: math.lm2:33188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33188)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_dd82e666a6bd6b54).

  <a id="reading-method-capi_dd82e666a6bd6b54"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

  <a id="scenario-linmath-transform-roundtrip"></a>
  **Translating a point and returning it**

  Translate local point (1,2,3) by (10,−2,5) into world space. Write the point in homogeneous coordinates (1,2,3,1), where the final one makes translation apply. Invert the matrix and transform the point back.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"

  LinmathTransformRoundtrip:
      return: int
      run:
          math.linear\linmath\mat4x4: transform inverse
          math.linear\linmath\vec4:
              local := [1.0, 2.0, 3.0, 1.0]
              world := [0.0, 0.0, 0.0, 0.0]
              restored := [0.0, 0.0, 0.0, 0.0]
          math.linear\mat4x4_translate(transform, 10.0, -2.0, 5.0)
          math.linear\mat4x4_mul_vec4(world transform local)
          math.linear\mat4x4_invert(inverse transform)
          math.linear\mat4x4_mul_vec4(restored inverse world)
          standard.assert(world[0] = 11.0)
          standard.assert(world[1] = 0.0)
          standard.assert(world[2] = 8.0)
          standard.assert(world[3] = 1.0)
          i :int 0
          while: i < 4
              standard.assert(math.fabs(restored[i] - local[i]) < 1e-6)
              i := i + 1
          standard.puts("world = (11, 0, 8); local point restored")
          return: 0
  ```

  The world position is (11,0,8). The inverse transformation restores all four original coordinates.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-transform-roundtrip.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-transform-roundtrip.lm3&lang=en&ref=main#line-1)

- [`math.linear\mat4x4_look_at`](../../docs/core_catalog/bindings/math.lm2#L33355)

  **Call shape [`mat4x4_look_at`](../../docs/core_catalog/bindings/math.lm2#L33355):**

  ```lm2
  math.linear\linmath\mat4x4_look_at(input_m input_eye input_center input_up)
  ```

  **Implementation in header:** [linmath.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-400) · [LMX adapter: math.lm2:33347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33347)

  Source: [linmath.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-400) · [LMX adapter: math.lm2:33347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33347)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_6ad1151670490ac7).

  <a id="reading-method-capi_6ad1151670490ac7"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4x4_mul`](../../docs/core_catalog/bindings/math.lm2#L33283)

  **Call shape [`mat4x4_mul`](../../docs/core_catalog/bindings/math.lm2#L33283):**

  ```lm2
  math.linear\linmath\mat4x4_mul(input_M input_a input_b)
  ```

  **Implementation in header:** [linmath.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-165) · [LMX adapter: math.lm2:33269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33269)

  Source: [linmath.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-165) · [LMX adapter: math.lm2:33269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33269)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_7597625fb04e8871).

  <a id="reading-method-capi_7597625fb04e8871"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4x4_mul_vec4`](../../docs/core_catalog/bindings/math.lm2#L33600)

  **Call shape [`mat4x4_mul_vec4`](../../docs/core_catalog/bindings/math.lm2#L33600):**

  ```lm2
  math.linear\linmath\mat4x4_mul_vec4(input_r input_M input_v)
  ```

  **Implementation in header:** [linmath.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-176) · [LMX adapter: math.lm2:33592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33592)

  Source: [linmath.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-176) · [LMX adapter: math.lm2:33592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33592)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_7b5a96bd2f0100e4).

  <a id="reading-method-capi_7b5a96bd2f0100e4"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4x4_ortho`](../../docs/core_catalog/bindings/math.lm2#L33157)

  **Call shape [`mat4x4_ortho`](../../docs/core_catalog/bindings/math.lm2#L33157):**

  ```lm2
  math.linear\linmath\mat4x4_ortho(input_M input_l input_r input_b input_t input_n input_f)
  ```

  **Implementation in header:** [linmath.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-358) · [LMX adapter: math.lm2:33135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33135)

  Source: [linmath.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-358) · [LMX adapter: math.lm2:33135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33135)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_b1084dc8db452964).

  <a id="reading-method-capi_b1084dc8db452964"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4x4_orthonormalize`](../../docs/core_catalog/bindings/math.lm2#L33184)

  **Call shape [`mat4x4_orthonormalize`](../../docs/core_catalog/bindings/math.lm2#L33184):**

  ```lm2
  math.linear\linmath\mat4x4_orthonormalize(input_R input_M)
  ```

  **Implementation in header:** [linmath.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-319) · [LMX adapter: math.lm2:33178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33178)

  Source: [linmath.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-319) · [LMX adapter: math.lm2:33178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33178)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_6d4d0c7a2a64debd).

  <a id="reading-method-capi_6d4d0c7a2a64debd"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4x4_perspective`](../../docs/core_catalog/bindings/math.lm2#L33130)

  **Call shape [`mat4x4_perspective`](../../docs/core_catalog/bindings/math.lm2#L33130):**

  ```lm2
  math.linear\linmath\mat4x4_perspective(input_m input_y_fov input_aspect input_n input_f)
  ```

  **Implementation in header:** [linmath.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-374) · [LMX adapter: math.lm2:33120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33120)

  Source: [linmath.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-374) · [LMX adapter: math.lm2:33120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33120)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_3faf16e0c33c8372).

  <a id="reading-method-capi_3faf16e0c33c8372"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4x4_rotate`](../../docs/core_catalog/bindings/math.lm2#L33264)

  **Call shape [`mat4x4_rotate`](../../docs/core_catalog/bindings/math.lm2#L33264):**

  ```lm2
  math.linear\linmath\mat4x4_rotate(input_R input_M input_x input_y input_z input_angle)
  ```

  **Implementation in header:** [linmath.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-208) · [LMX adapter: math.lm2:33253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33253)

  Source: [linmath.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-208) · [LMX adapter: math.lm2:33253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33253)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_a590700f113d9380).

  <a id="reading-method-capi_a590700f113d9380"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4x4_rotate_X`](../../docs/core_catalog/bindings/math.lm2#L33219)

  **Call shape [`mat4x4_rotate_X`](../../docs/core_catalog/bindings/math.lm2#L33219):**

  ```lm2
  math.linear\linmath\mat4x4_rotate_X(input_Q input_M input_angle)
  ```

  **Implementation in header:** [linmath.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-242) · [LMX adapter: math.lm2:33211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33211)

  Source: [linmath.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-242) · [LMX adapter: math.lm2:33211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33211)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_a778bbc83299b418).

  <a id="reading-method-capi_a778bbc83299b418"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4x4_rotate_Y`](../../docs/core_catalog/bindings/math.lm2#L33226)

  **Call shape [`mat4x4_rotate_Y`](../../docs/core_catalog/bindings/math.lm2#L33226):**

  ```lm2
  math.linear\linmath\mat4x4_rotate_Y(input_Q input_M input_angle)
  ```

  **Implementation in header:** [linmath.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-254) · [LMX adapter: math.lm2:33211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33211)

  Source: [linmath.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-254) · [LMX adapter: math.lm2:33211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33211)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_9f9f4d15de279a44).

  <a id="reading-method-capi_9f9f4d15de279a44"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4x4_rotate_Z`](../../docs/core_catalog/bindings/math.lm2#L33233)

  **Call shape [`mat4x4_rotate_Z`](../../docs/core_catalog/bindings/math.lm2#L33233):**

  ```lm2
  math.linear\linmath\mat4x4_rotate_Z(input_Q input_M input_angle)
  ```

  **Implementation in header:** [linmath.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-266) · [LMX adapter: math.lm2:33211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33211)

  Source: [linmath.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-266) · [LMX adapter: math.lm2:33211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33211)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_e789b9cc963d2cd5).

  <a id="reading-method-capi_e789b9cc963d2cd5"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4x4_row`](../../docs/core_catalog/bindings/math.lm2#L33587)

  **Call shape [`mat4x4_row`](../../docs/core_catalog/bindings/math.lm2#L33587):**

  ```lm2
  math.linear\linmath\mat4x4_row(input_r input_M input_i)
  ```

  **Implementation in header:** [linmath.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-119) · [LMX adapter: math.lm2:33572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33572)

  Source: [linmath.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-119) · [LMX adapter: math.lm2:33572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33572)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_2a297bc79c9925f4).

  <a id="reading-method-capi_2a297bc79c9925f4"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4x4_scale`](../../docs/core_catalog/bindings/math.lm2#L33207)

  **Call shape [`mat4x4_scale`](../../docs/core_catalog/bindings/math.lm2#L33207):**

  ```lm2
  math.linear\linmath\mat4x4_scale(input_M input_a input_k)
  ```

  **Implementation in header:** [linmath.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-152) · [LMX adapter: math.lm2:33199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33199)

  Source: [linmath.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-152) · [LMX adapter: math.lm2:33199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33199)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_e83854fb6389a433).

  <a id="reading-method-capi_e83854fb6389a433"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4x4_scale_aniso`](../../docs/core_catalog/bindings/math.lm2#L33248)

  **Call shape [`mat4x4_scale_aniso`](../../docs/core_catalog/bindings/math.lm2#L33248):**

  ```lm2
  math.linear\linmath\mat4x4_scale_aniso(input_M input_a input_x input_y input_z)
  ```

  **Implementation in header:** [linmath.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-158) · [LMX adapter: math.lm2:33238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33238)

  Source: [linmath.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-158) · [LMX adapter: math.lm2:33238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33238)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_7dbff20d15e52dc9).

  <a id="reading-method-capi_7dbff20d15e52dc9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4x4_sub`](../../docs/core_catalog/bindings/math.lm2#L33290)

  **Call shape [`mat4x4_sub`](../../docs/core_catalog/bindings/math.lm2#L33290):**

  ```lm2
  math.linear\linmath\mat4x4_sub(input_M input_a input_b)
  ```

  **Implementation in header:** [linmath.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-146) · [LMX adapter: math.lm2:33269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33269)

  Source: [linmath.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-146) · [LMX adapter: math.lm2:33269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33269)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_73a57e9e7bcc3072).

  <a id="reading-method-capi_73a57e9e7bcc3072"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4x4_translate`](../../docs/core_catalog/bindings/math.lm2#L33115)

  **Call shape [`mat4x4_translate`](../../docs/core_catalog/bindings/math.lm2#L33115):**

  ```lm2
  math.linear\linmath\mat4x4_translate(input_T input_x input_y input_z)
  ```

  **Implementation in header:** [linmath.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-185) · [LMX adapter: math.lm2:33107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33107)

  Source: [linmath.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-185) · [LMX adapter: math.lm2:33107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33107)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_6fad30afe3ef34b2).

  <a id="reading-method-capi_6fad30afe3ef34b2"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4x4_translate_in_place`](../../docs/core_catalog/bindings/math.lm2#L33103)

  **Call shape [`mat4x4_translate_in_place`](../../docs/core_catalog/bindings/math.lm2#L33103):**

  ```lm2
  math.linear\linmath\mat4x4_translate_in_place(input_M input_x input_y input_z)
  ```

  **Implementation in header:** [linmath.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-192) · [LMX adapter: math.lm2:33095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33095)

  Source: [linmath.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-192) · [LMX adapter: math.lm2:33095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33095)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_eb22c9b9f7de5934).

  <a id="reading-method-capi_eb22c9b9f7de5934"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L33174)

  **Call shape [`mat4x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L33174):**

  ```lm2
  math.linear\linmath\mat4x4_transpose(input_M input_N)
  ```

  **Implementation in header:** [linmath.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-131) · [LMX adapter: math.lm2:33162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33162)

  Source: [linmath.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-131) · [LMX adapter: math.lm2:33162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33162)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_8468552a2a3fa44b).

  <a id="reading-method-capi_8468552a2a3fa44b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

<a id="family-matrix4"></a>
### 4 × 4 matrices

| Arguments | Meaning and use |
| --- | --- |
| `center`, `size` | Center `[x, y]` and size `[width, height]` of the window picking region. |
| `vp` | Viewport `[x, y, width, height]`; the result maps the picking region to the entire viewport. |

- [`math.linear\glms_pickmatrix`](../../docs/core_catalog/bindings/math.lm2#L20018)

  define a picking region

  **Result:** projected coordinates

  **Call shape [`glms_pickmatrix`](../../docs/core_catalog/bindings/math.lm2#L20018):**

  ```lm2
  math.linear\cglm\glms_pickmatrix(input_center input_size input_vp)
  ```

  <a id="worked-capi_a7bc8d4d9d374162"></a>
  **LMX example · `glms_pickmatrix`**

  Collect the inputs of `glms_pickmatrix` in one method description.

  ```lm2
  ReadGlmsPickmatrix:
      center :math.linear\cglm\vec2s
      size :math.linear\cglm\vec2s
      vp :math.linear\cglm\vec4s
      return: math.linear\cglm\mat4s
      run:
          return: math.linear\cglm\glms_pickmatrix(center size vp)
  ```

  Calling `run` yields a `mat4s` value that another method of the same input type can receive.

  **Implementation in header:** [project.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=en#line-156) · [LMX adapter: math.lm2:20008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20008)

  Source: [project.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=en#line-146) · [LMX adapter: math.lm2:20008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20008) · [project.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=en#line-156) · [LMX adapter: math.lm2:20008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20008)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a7bc8d4d9d374162).

  <a id="reading-method-capi_a7bc8d4d9d374162"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

<a id="family-fixed"></a>
### Q16.16 calculations

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `matrix`, `at`, `bt` | `mf16` matrices: dimensions are stored in `rows`/`columns`, elements are Q16.16. `at` and `bt` are already transposed. |
| `dest`, `q`, `r` | Destination matrix; QR decomposition fills `q` and `r`. |
| `scalar`, `value` | A Q16.16 scalar for multiplication, division or filling. |
| `reorthogonalize` | Enables reorthogonalization in QR decomposition. |

- [`math.linear\mf16_add`](../../docs/core_catalog/bindings/math.lm2#L32516)

  In addition and subtraction, a = dest and b = dest are allowed.

  **Call shape [`mf16_add`](../../docs/core_catalog/bindings/math.lm2#L32516):**

  ```lm2
  math.linear\libfixmatrix\mf16_add(input_dest input_a input_b)
  ```

  **C implementation:** [fixmatrix.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-162)

  Source: [fixmatrix.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-80) · [LMX adapter: math.lm2:32508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32508) · [fixmatrix.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-81) · [LMX adapter: math.lm2:32508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32508)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_9b5f724e8d4e66de).

  <a id="reading-method-capi_9b5f724e8d4e66de"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mf16_cholesky`](../../docs/core_catalog/bindings/math.lm2#L32466)

  Cholesky decomposition of a symmetric positive-definite matrix (matrix square root)

  **Call shape [`mf16_cholesky`](../../docs/core_catalog/bindings/math.lm2#L32466):**

  ```lm2
  math.linear\libfixmatrix\mf16_cholesky(input_dest input_matrix)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Finds L so that L L' = A and L is lower triangular.

  Any negative square roots in computation are floored to
  zero. If they are smaller than -0.001, FIXMATRIX_NEGATIVE
  error flag is set. Small negative values are often caused
  by rounding errors, while large negative values indicate
  non-positive definite matrix.

  Matrix is not checked for symmetricity. Only values in
  the lower left triangle are used.

  Dest and matrix can alias.

  ***********************
  Cholesky decomposition *
  ************************

  </details>

  **C implementation:** [fixmatrix.c:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-410)

  Source: [fixmatrix.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-406) · [fixmatrix.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-125) · [LMX adapter: math.lm2:32457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32457)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_eeddb47ff9c38534).

  <a id="reading-method-capi_eeddb47ff9c38534"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mf16_div_s`](../../docs/core_catalog/bindings/math.lm2#L32495)

  **Call shape [`mf16_div_s`](../../docs/core_catalog/bindings/math.lm2#L32495):**

  ```lm2
  math.linear\libfixmatrix\mf16_div_s(input_dest input_matrix input_scalar)
  ```

  **C implementation:** [fixmatrix.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-247)

  Source: [fixmatrix.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-91) · [LMX adapter: math.lm2:32487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32487)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_8fe3b7524ccf3b09).

  <a id="reading-method-capi_8fe3b7524ccf3b09"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mf16_fill`](../../docs/core_catalog/bindings/math.lm2#L32444)

  Initialization functions. These expect rows and column counts to be set be the caller, everything else is initialized by the functions.

  **Call shape [`mf16_fill`](../../docs/core_catalog/bindings/math.lm2#L32444):**

  ```lm2
  math.linear\libfixmatrix\mf16_fill(input_dest input_value)
  ```

  <a id="worked-capi_d47daf5b099cb261"></a>
  **LMX example · `mf16_fill`**

  Count calls to `mf16_fill` while processing the next item.

  ```lm2
  if: hasItem
      math.linear\libfixmatrix\mf16_fill(dest givenValue)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  <details>
  <summary>Details from the library documentation</summary>

  Fill all the entries with the same value, and clear error status.

  *************************
  Initialization functions *
  **************************

  </details>

  **C implementation:** [fixmatrix.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-8)

  Source: [fixmatrix.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-4) · [fixmatrix.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-62) · [LMX adapter: math.lm2:32435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32435)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_d47daf5b099cb261).

  <a id="reading-method-capi_d47daf5b099cb261"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mf16_fill_diagonal`](../../docs/core_catalog/bindings/math.lm2#L32452)

  Fill the diagonal entries with the given value and everything else with zeroes, and clear error status.

  **Call shape [`mf16_fill_diagonal`](../../docs/core_catalog/bindings/math.lm2#L32452):**

  ```lm2
  math.linear\libfixmatrix\mf16_fill_diagonal(input_dest input_value)
  ```

  **C implementation:** [fixmatrix.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-22)

  Source: [fixmatrix.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-68) · [LMX adapter: math.lm2:32435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32435) · [fixmatrix.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-69) · [LMX adapter: math.lm2:32435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32435)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_815efb4ef6d87d4e).

  <a id="reading-method-capi_815efb4ef6d87d4e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mf16_invert_lt`](../../docs/core_catalog/bindings/math.lm2#L32475)

  Matrix inversion of a matrix through its lower triangular decomposition.

  **Call shape [`mf16_invert_lt`](../../docs/core_catalog/bindings/math.lm2#L32475):**

  ```lm2
  math.linear\libfixmatrix\mf16_invert_lt(input_dest input_matrix)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Finds inv(A) through L, so that A inv(A) = I and I is the identitiy matrix
  and L a lower triangular matrix such that L L' = A.

  The required lower triangular matrix can be obtained through mf16_cholesky().

  Matrix is not checked for symmetricity. Only values in
  the lower left triangle are used.

  Dest and matrix can alias.

  ********************************
  Lower-triangular matrix inverse *
  ********************************

  </details>

  **C implementation:** [fixmatrix.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-488)

  Source: [fixmatrix.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-484) · [fixmatrix.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-141) · [LMX adapter: math.lm2:32457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32457)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_dabeddf574585582).

  <a id="reading-method-capi_dabeddf574585582"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mf16_mul`](../../docs/core_catalog/bindings/math.lm2#L32524)

  Operations between two matrices

  **Call shape [`mf16_mul`](../../docs/core_catalog/bindings/math.lm2#L32524):**

  ```lm2
  math.linear\libfixmatrix\mf16_mul(input_dest input_a input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ******************************
  Operations between 2 matrices *
  *******************************

  </details>

  **C implementation:** [fixmatrix.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-39)

  Source: [fixmatrix.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-35) · [fixmatrix.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-71) · [LMX adapter: math.lm2:32508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32508)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_6cf9b89544559a6a).

  <a id="reading-method-capi_6cf9b89544559a6a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

  <a id="scenario-more_science_fixed_matrix_scale"></a>
  **Scaling a point with a matrix**

  The matrix diag(2,3) scales the two coordinates independently. Multiply it by the column [4,5] in Q16.16 fixed-point format.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"
  include: "../bindings/extensions/numeric_extra_libfixmath.lm2"

  FixedMatrixScale:
      return: int
      run:
          math.linear\libfixmatrix\mf16: a b out
          standard.memset(@a 0 sizeof(a))
          standard.memset(@b 0 sizeof(b))
          standard.memset(@out 0 sizeof(out))
          a\rows := 2
          a\columns := 2
          b\rows := 2
          b\columns := 1
          a\data[0][0] := 2 * numeric_extra_libfixmath.one()
          a\data[1][1] := 3 * numeric_extra_libfixmath.one()
          b\data[0][0] := 4 * numeric_extra_libfixmath.one()
          b\data[1][0] := 5 * numeric_extra_libfixmath.one()
          math.linear\mf16_mul(@out @a @b)
          standard.assert(out\rows = 2 && out\columns = 1 && out\errors = 0)
          standard.assert(out\data[0][0] = 8 * numeric_extra_libfixmath.one() && out\data[1][0] = 15 * numeric_extra_libfixmath.one())
          standard.puts("Q16.16 matrix result = [8, 15]; shape = 2x1")
          return: 0
  ```

  The result is a 2×1 column [8,15]. Also check that no overflow or incompatible-dimension flags were raised.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_fixed_matrix_scale.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_fixed_matrix_scale.lm3&lang=en&ref=main#line-1)

- [`math.linear\mf16_mul_at`](../../docs/core_catalog/bindings/math.lm2#L32555)

  Multiply transpose of at with b

  **Call shape [`mf16_mul_at`](../../docs/core_catalog/bindings/math.lm2#L32555):**

  ```lm2
  math.linear\libfixmatrix\mf16_mul_at(input_dest input_at input_b)
  ```

  **C implementation:** [fixmatrix.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-71)

  Source: [fixmatrix.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-70) · [fixmatrix.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-74) · [LMX adapter: math.lm2:32547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32547)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_1b658dde67f7005f).

  <a id="reading-method-capi_1b658dde67f7005f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mf16_mul_bt`](../../docs/core_catalog/bindings/math.lm2#L32543)

  Multiply a with transpose of bt

  **Call shape [`mf16_mul_bt`](../../docs/core_catalog/bindings/math.lm2#L32543):**

  ```lm2
  math.linear\libfixmatrix\mf16_mul_bt(input_dest input_a input_bt)
  ```

  **C implementation:** [fixmatrix.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-102)

  Source: [fixmatrix.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-77) · [LMX adapter: math.lm2:32535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32535) · [fixmatrix.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-78) · [LMX adapter: math.lm2:32535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32535)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_e750a3b914e05c59).

  <a id="reading-method-capi_e750a3b914e05c59"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mf16_mul_s`](../../docs/core_catalog/bindings/math.lm2#L32503)

  Operations of a matrix and a scalar matrix and dest can alias.

  **Call shape [`mf16_mul_s`](../../docs/core_catalog/bindings/math.lm2#L32503):**

  ```lm2
  math.linear\libfixmatrix\mf16_mul_s(input_dest input_matrix input_scalar)
  ```

  **C implementation:** [fixmatrix.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-242)

  Source: [fixmatrix.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-88) · [LMX adapter: math.lm2:32487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32487) · [fixmatrix.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-90) · [LMX adapter: math.lm2:32487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32487)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_8b99ed3c63cc877c).

  <a id="reading-method-capi_8b99ed3c63cc877c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mf16_qr_decomposition`](../../docs/core_catalog/bindings/math.lm2#L32599)

  QR-decomposition of a matrix

  **Call shape [`mf16_qr_decomposition`](../../docs/core_catalog/bindings/math.lm2#L32599):**

  ```lm2
  math.linear\libfixmatrix\mf16_qr_decomposition(input_q input_r input_matrix input_reorthogonalize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Finds Q and R so that QR = A and Q is orthogonal and R is upper triangular.

  This function does not support rank-deficient matrices.
  If rank(A) < cols(A), FIXMATRIX_SINGULAR is set.

  Overdetermined systems of rows(A) > cols(A) are supported.
  For them, an 'economy' factorization is returned, with q
  being non-square. mf16_solve will then return least squares
  solution.

  Specifying reorthogonalize > 0 increases iterations and
  improves result accuracy. Reorthogonalize = 0 is the fastest
  and typically gives rounding error of 0.1-0.5%. Values >1
  rarely improve precision.

  In mf16_qr_decomposition, q and matrix, or alternatively, r and matrix
  may alias i.e. point to the same memory location.

  </details>

  **C implementation:** [fixmatrix.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-282)

  Source: [fixmatrix.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-93) · [LMX adapter: math.lm2:32589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32589) · [fixmatrix.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-112) · [LMX adapter: math.lm2:32589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32589)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_430c6b6cd34a0b11).

  <a id="reading-method-capi_430c6b6cd34a0b11"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mf16_solve`](../../docs/core_catalog/bindings/math.lm2#L32572)

  Solving a system of linear equations Ax = b, or equivalently, left division A\b, using QR-decomposition. matrix is the b and x is stored to dest. Dest can alias with matrix or q, but not with r. matrix may have multiple columns, which are then solved independently. If you really really want and think that it is a good idea to invert matrices, you can do it by passing identity matrix as 'matrix'.

  **Call shape [`mf16_solve`](../../docs/core_catalog/bindings/math.lm2#L32572):**

  ```lm2
  math.linear\libfixmatrix\mf16_solve(input_dest input_q input_r input_matrix)
  ```

  **C implementation:** [fixmatrix.c:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-352)

  Source: [fixmatrix.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-114) · [LMX adapter: math.lm2:32560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32560) · [fixmatrix.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-123) · [LMX adapter: math.lm2:32560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32560)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_3ad3cbe1f15c479f).

  <a id="reading-method-capi_3ad3cbe1f15c479f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mf16_sub`](../../docs/core_catalog/bindings/math.lm2#L32531)

  **Call shape [`mf16_sub`](../../docs/core_catalog/bindings/math.lm2#L32531):**

  ```lm2
  math.linear\libfixmatrix\mf16_sub(input_dest input_a input_b)
  ```

  **C implementation:** [fixmatrix.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-167)

  Source: [fixmatrix.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-82) · [LMX adapter: math.lm2:32508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32508)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_8efd1b3e777d52e6).

  <a id="reading-method-capi_8efd1b3e777d52e6"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mf16_transpose`](../../docs/core_catalog/bindings/math.lm2#L32482)

  Operations on a single matrix matrix and dest can alias.

  **Call shape [`mf16_transpose`](../../docs/core_catalog/bindings/math.lm2#L32482):**

  ```lm2
  math.linear\libfixmatrix\mf16_transpose(input_dest input_matrix)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ******************************
  Operations on a single matrix *
  *******************************

  </details>

  **C implementation:** [fixmatrix.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-176)

  Source: [fixmatrix.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-172) · [fixmatrix.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-84) · [LMX adapter: math.lm2:32457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32457)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_19748d40ecea5ec3).

  <a id="reading-method-capi_19748d40ecea5ec3"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
