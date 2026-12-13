# Matrices and linear systems — 2

Matrices and linear systems — the cglm, libfixmatrix and linmath.h libraries.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\linear`.

Matrix dimensions are explicit. In cglm names, `matCxR` means C columns and R rows; `mat4` is a 4 × 4 matrix. Matrix multiplication respects the inner dimension and factor order; transposition exchanges rows and columns.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| linmath.h | [Help](../../docs/core_catalog/bindings/base_linmath.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_linmath.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L33876) | Small float vector, matrix and quaternion operations. |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lm2) · [Example](../../docs/core_catalog/bindings/help/extras_cglm.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8999) | Vectors, matrices, quaternions and graphics transforms. |
| libfixmatrix | [Help](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lm2) · [Example](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L33097) | Small matrices, vectors and quaternions built on libfixmath Q16.16 values. |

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

- [`math\linear\glms_mat4x2_`](../../docs/core_catalog/bindings/math.lm2#L30018)

  Zero out the mat4x2s (dest).

  **Result:** [out] dest constructed mat4x2s from raw pointer

  **Call shape [`glms_mat4x2_`](../../docs/core_catalog/bindings/math.lm2#L30018):**

  ```lm2
  math\linear\cglm\glms_mat4x2_(input_arg1)
  ```

  <a id="worked-capi_1c23da14ac49a9b6"></a>
  **LMX example · `glms_mat4x2_`**

  Collect the inputs of `glms_mat4x2_` in one method description.

  ```lm2
  ReadGlmsMat4x2:
      math\linear\cglm\zero: inputZero1
      return: math\linear\cglm\mat4x2s
      run:
          return: math\linear\cglm\glms_mat4x2_(inputZero1)
  ```

  Calling `run` yields a `mat4x2s` value that another method of the same input type can receive.

  <details>
  <summary>Implementation in header — source variants (6)</summary>

  - [mat4x2.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-45) · [LMX adapter: math.lm2:30010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-30010)
  - [mat4x2.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-59) · [LMX adapter: math.lm2:30010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-30010)
  - [mat4x2.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-78) · [LMX adapter: math.lm2:30010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-30010)
  - [mat4x2.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-93) · [LMX adapter: math.lm2:30010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-30010)
  - [mat4x2.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-107) · [LMX adapter: math.lm2:30010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-30010)
  - [mat4x2.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-121) · [LMX adapter: math.lm2:30010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-30010)

  </details>

  Source: [mat4x2.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-38) · [LMX adapter: math.lm2:30010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-30010) · [mat4x2.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-45) · [LMX adapter: math.lm2:30010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-30010)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1c23da14ac49a9b6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mat4x2_make`](../../docs/core_catalog/bindings/math.lm2#L9149)

  **Call shape [`glms_mat4x2_make`](../../docs/core_catalog/bindings/math.lm2#L9149):**

  ```lm2
  math\linear\cglm\glms_mat4x2_make(input_src)
  ```

  **Implementation in header:** [mat4x2.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-59) · [LMX adapter: math.lm2:9143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9143)

  Source: [mat4x2.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-59) · [LMX adapter: math.lm2:9143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9143) · [mat4x2.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-54) · [LMX adapter: math.lm2:9143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9143)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6b31b5564da5c6ed).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mat4x2_mul`](../../docs/core_catalog/bindings/math.lm2#L20040)

  **Call shape [`glms_mat4x2_mul`](../../docs/core_catalog/bindings/math.lm2#L20040):**

  ```lm2
  math\linear\cglm\glms_mat4x2_mul(input_m1 input_m2)
  ```

  **Implementation in header:** [mat4x2.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-78) · [LMX adapter: math.lm2:20032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20032)

  Source: [mat4x2.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-78) · [LMX adapter: math.lm2:20032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20032) · [mat4x2.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-72) · [LMX adapter: math.lm2:20032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20032)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6586f8a41405bbc6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mat4x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L20054)

  **Call shape [`glms_mat4x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L20054):**

  ```lm2
  math\linear\cglm\glms_mat4x2_mulv(input_m input_v)
  ```

  **Implementation in header:** [mat4x2.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-93) · [LMX adapter: math.lm2:20045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20045)

  Source: [mat4x2.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-93) · [LMX adapter: math.lm2:20045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20045) · [mat4x2.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-87) · [LMX adapter: math.lm2:20045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20045)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3e953267f579c313).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mat4x2_scale`](../../docs/core_catalog/bindings/math.lm2#L20027)

  **Call shape [`glms_mat4x2_scale`](../../docs/core_catalog/bindings/math.lm2#L20027):**

  ```lm2
  math\linear\cglm\glms_mat4x2_scale(input_m input_s)
  ```

  **Implementation in header:** [mat4x2.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-121) · [LMX adapter: math.lm2:20019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20019)

  Source: [mat4x2.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-121) · [LMX adapter: math.lm2:20019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20019) · [mat4x2.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-116) · [LMX adapter: math.lm2:20019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20019)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_410664c1e958edfa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mat4x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L13536)

  **Call shape [`glms_mat4x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L13536):**

  ```lm2
  math\linear\cglm\glms_mat4x2_transpose(input_m)
  ```

  **Implementation in header:** [mat4x2.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-107) · [LMX adapter: math.lm2:13531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13531)

  Source: [mat4x2.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-107) · [LMX adapter: math.lm2:13531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13531) · [mat4x2.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-102) · [LMX adapter: math.lm2:13531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13531)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_49a88a16153fcd14).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mat4x2_zero`](../../docs/core_catalog/bindings/math.lm2#L24833)

  **Call shape [`glms_mat4x2_zero`](../../docs/core_catalog/bindings/math.lm2#L24833):**

  ```lm2
  math\linear\cglm\glms_mat4x2_zero()
  ```

  **Implementation in header:** [mat4x2.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-45) · [LMX adapter: math.lm2:24828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24828)

  Source: [mat4x2.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-45) · [LMX adapter: math.lm2:24828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24828)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_022077fd22a8c29e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mat4x3_`](../../docs/core_catalog/bindings/math.lm2#L30030)

  Zero out the mat4x3s (dest).

  **Result:** [out] dest constructed mat4x3s from raw pointer

  **Call shape [`glms_mat4x3_`](../../docs/core_catalog/bindings/math.lm2#L30030):**

  ```lm2
  math\linear\cglm\glms_mat4x3_(input_arg1)
  ```

  <details>
  <summary>Implementation in header — source variants (6)</summary>

  - [mat4x3.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-44) · [LMX adapter: math.lm2:30022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-30022)
  - [mat4x3.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-58) · [LMX adapter: math.lm2:30022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-30022)
  - [mat4x3.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-77) · [LMX adapter: math.lm2:30022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-30022)
  - [mat4x3.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-92) · [LMX adapter: math.lm2:30022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-30022)
  - [mat4x3.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-106) · [LMX adapter: math.lm2:30022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-30022)
  - [mat4x3.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-120) · [LMX adapter: math.lm2:30022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-30022)

  </details>

  Source: [mat4x3.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-37) · [LMX adapter: math.lm2:30022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-30022) · [mat4x3.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-44) · [LMX adapter: math.lm2:30022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-30022)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_53bdcf1bd000a97d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mat4x3_make`](../../docs/core_catalog/bindings/math.lm2#L9159)

  **Call shape [`glms_mat4x3_make`](../../docs/core_catalog/bindings/math.lm2#L9159):**

  ```lm2
  math\linear\cglm\glms_mat4x3_make(input_src)
  ```

  **Implementation in header:** [mat4x3.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-58) · [LMX adapter: math.lm2:9153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9153)

  Source: [mat4x3.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-58) · [LMX adapter: math.lm2:9153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9153) · [mat4x3.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-53) · [LMX adapter: math.lm2:9153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9153)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bcaf2da18de9ec99).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mat4x3_mul`](../../docs/core_catalog/bindings/math.lm2#L20158)

  **Call shape [`glms_mat4x3_mul`](../../docs/core_catalog/bindings/math.lm2#L20158):**

  ```lm2
  math\linear\cglm\glms_mat4x3_mul(input_m1 input_m2)
  ```

  **Implementation in header:** [mat4x3.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-77) · [LMX adapter: math.lm2:20150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20150)

  Source: [mat4x3.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-77) · [LMX adapter: math.lm2:20150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20150) · [mat4x3.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-71) · [LMX adapter: math.lm2:20150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20150)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e0899c66149c37fb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mat4x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L20172)

  **Call shape [`glms_mat4x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L20172):**

  ```lm2
  math\linear\cglm\glms_mat4x3_mulv(input_m input_v)
  ```

  **Implementation in header:** [mat4x3.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-92) · [LMX adapter: math.lm2:20163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20163)

  Source: [mat4x3.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-92) · [LMX adapter: math.lm2:20163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20163) · [mat4x3.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-86) · [LMX adapter: math.lm2:20163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20163)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_458d2de486e547b7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mat4x3_scale`](../../docs/core_catalog/bindings/math.lm2#L20145)

  **Call shape [`glms_mat4x3_scale`](../../docs/core_catalog/bindings/math.lm2#L20145):**

  ```lm2
  math\linear\cglm\glms_mat4x3_scale(input_m input_s)
  ```

  **Implementation in header:** [mat4x3.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-120) · [LMX adapter: math.lm2:20137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20137)

  Source: [mat4x3.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-120) · [LMX adapter: math.lm2:20137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20137) · [mat4x3.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-115) · [LMX adapter: math.lm2:20137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20137)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c8a797436cc2610a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mat4x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L13598)

  **Call shape [`glms_mat4x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L13598):**

  ```lm2
  math\linear\cglm\glms_mat4x3_transpose(input_m)
  ```

  **Implementation in header:** [mat4x3.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-106) · [LMX adapter: math.lm2:13593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13593)

  Source: [mat4x3.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-106) · [LMX adapter: math.lm2:13593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13593) · [mat4x3.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-101) · [LMX adapter: math.lm2:13593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13593)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4603411aef22a3c4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mat4x3_zero`](../../docs/core_catalog/bindings/math.lm2#L24841)

  **Call shape [`glms_mat4x3_zero`](../../docs/core_catalog/bindings/math.lm2#L24841):**

  ```lm2
  math\linear\cglm\glms_mat4x3_zero()
  ```

  **Implementation in header:** [mat4x3.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-44) · [LMX adapter: math.lm2:24836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24836)

  Source: [mat4x3.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-44) · [LMX adapter: math.lm2:24836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24836)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_645daca3d2a3cfa1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\mat4x4_add`](../../docs/core_catalog/bindings/math.lm2#L34097)

  **Call shape [`mat4x4_add`](../../docs/core_catalog/bindings/math.lm2#L34097):**

  ```lm2
  math\linear\linmath\mat4x4_add(input_M input_a input_b)
  ```

  **Implementation in header:** [linmath.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-140) · [LMX adapter: math.lm2:34089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34089)

  Source: [linmath.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-140) · [LMX adapter: math.lm2:34089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34089)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_a91b25f97bef8e88).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:140 (linmath: mat4x4_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-140) · [LMX adapter: math.lm2:34089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34089)

- [`math\linear\mat4x4_arcball`](../../docs/core_catalog/bindings/math.lm2#L34141)

  **Call shape [`mat4x4_arcball`](../../docs/core_catalog/bindings/math.lm2#L34141):**

  ```lm2
  math\linear\linmath\mat4x4_arcball(input_R input_M input__a input__b input_s)
  ```

  **Implementation in header:** [linmath.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-576) · [LMX adapter: math.lm2:34129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34129)

  Source: [linmath.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-576) · [LMX adapter: math.lm2:34129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34129)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_8ccb6d15de0c0dc7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:576 (linmath: mat4x4_arcball)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-576) · [LMX adapter: math.lm2:34129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34129)

- [`math\linear\mat4x4_col`](../../docs/core_catalog/bindings/math.lm2#L34409)

  **Call shape [`mat4x4_col`](../../docs/core_catalog/bindings/math.lm2#L34409):**

  ```lm2
  math\linear\linmath\mat4x4_col(input_r input_M input_i)
  ```

  **Implementation in header:** [linmath.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-125) · [LMX adapter: math.lm2:34401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34401)

  Source: [linmath.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-125) · [LMX adapter: math.lm2:34401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34401)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_09c54dc7816ec8e4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:125 (linmath: mat4x4_col)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-125) · [LMX adapter: math.lm2:34401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34401)

- [`math\linear\mat4x4_dup`](../../docs/core_catalog/bindings/math.lm2#L33983)

  **Call shape [`mat4x4_dup`](../../docs/core_catalog/bindings/math.lm2#L33983):**

  ```lm2
  math\linear\linmath\mat4x4_dup(input_M input_N)
  ```

  **Implementation in header:** [linmath.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-113) · [LMX adapter: math.lm2:33977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33977)

  Source: [linmath.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-113) · [LMX adapter: math.lm2:33977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33977)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_8dea46093a5fda1a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:113 (linmath: mat4x4_dup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-113) · [LMX adapter: math.lm2:33977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33977)

- [`math\linear\mat4x4_from_vec3_mul_outer`](../../docs/core_catalog/bindings/math.lm2#L34165)

  **Call shape [`mat4x4_from_vec3_mul_outer`](../../docs/core_catalog/bindings/math.lm2#L34165):**

  ```lm2
  math\linear\linmath\mat4x4_from_vec3_mul_outer(input_M input_a input_b)
  ```

  **Implementation in header:** [linmath.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-202) · [LMX adapter: math.lm2:34157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34157)

  Source: [linmath.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-202) · [LMX adapter: math.lm2:34157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34157)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_9b2da424afddb6fa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:202 (linmath: mat4x4_from_vec3_mul_outer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-202) · [LMX adapter: math.lm2:34157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34157)

- [`math\linear\mat4x4_frustum`](../../docs/core_catalog/bindings/math.lm2#L33961)

  **Call shape [`mat4x4_frustum`](../../docs/core_catalog/bindings/math.lm2#L33961):**

  ```lm2
  math\linear\linmath\mat4x4_frustum(input_M input_l input_r input_b input_t input_n input_f)
  ```

  **Implementation in header:** [linmath.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-342) · [LMX adapter: math.lm2:33945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33945)

  Source: [linmath.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-342) · [LMX adapter: math.lm2:33945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33945)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_c977f362f4cc7b41).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: linmath.h:342 (linmath: mat4x4_frustum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-342) · [LMX adapter: math.lm2:33945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33945)

- [`math\linear\mat4x4_identity`](../../docs/core_catalog/bindings/math.lm2#L33893)

  **Call shape [`mat4x4_identity`](../../docs/core_catalog/bindings/math.lm2#L33893):**

  ```lm2
  math\linear\linmath\mat4x4_identity(input_M)
  ```

  **Implementation in header:** [linmath.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-106) · [LMX adapter: math.lm2:33889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33889)

  Source: [linmath.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-106) · [LMX adapter: math.lm2:33889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33889)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_8afa026c8a3953bb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:106 (linmath: mat4x4_identity)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-106) · [LMX adapter: math.lm2:33889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33889)

- [`math\linear\mat4x4_invert`](../../docs/core_catalog/bindings/math.lm2#L34009)

  **Call shape [`mat4x4_invert`](../../docs/core_catalog/bindings/math.lm2#L34009):**

  ```lm2
  math\linear\linmath\mat4x4_invert(input_T input_M)
  ```

  **Implementation in header:** [linmath.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-278) · [LMX adapter: math.lm2:34003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34003)

  Source: [linmath.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-278) · [LMX adapter: math.lm2:34003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34003)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_dd82e666a6bd6b54).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:278 (linmath: mat4x4_invert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-278) · [LMX adapter: math.lm2:34003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34003)

  <a id="scenario-linmath-transform-roundtrip"></a>
  **Translating a point and returning it**

  Translate local point (1,2,3) by (10,−2,5) into world space. Write the point in homogeneous coordinates (1,2,3,1), where the final one makes translation apply. Invert the matrix and transform the point back.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"

  LinmathTransformRoundtrip:
      return: int
      run:
          math\linear\linmath\mat4x4: transform
          math\linear\linmath\mat4x4: inverse
          math\linear\linmath\vec4: local := [1.0, 2.0, 3.0, 1.0]
          math\linear\linmath\vec4: world := [0.0, 0.0, 0.0, 0.0]
          math\linear\linmath\vec4: restored := [0.0, 0.0, 0.0, 0.0]
          math\linear\mat4x4_translate(transform, 10.0, -2.0, 5.0)
          math\linear\mat4x4_mul_vec4(world transform local)
          math\linear\mat4x4_invert(inverse transform)
          math\linear\mat4x4_mul_vec4(restored inverse world)
          Standard\assert(world[0] = 11.0)
          Standard\assert(world[1] = 0.0)
          Standard\assert(world[2] = 8.0)
          Standard\assert(world[3] = 1.0)
          int: i := 0
          while: i < 4
              Standard\assert(math\fabs(restored[i] - local[i]) < 1e-6)
              i := i + 1
          Standard\puts("world = (11, 0, 8); local point restored")
          return: 0
  ```

  The world position is (11,0,8). The inverse transformation restores all four original coordinates.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-transform-roundtrip.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-transform-roundtrip.lm3&lang=en&ref=main#line-1)

- [`math\linear\mat4x4_look_at`](../../docs/core_catalog/bindings/math.lm2#L34180)

  **Call shape [`mat4x4_look_at`](../../docs/core_catalog/bindings/math.lm2#L34180):**

  ```lm2
  math\linear\linmath\mat4x4_look_at(input_m input_eye input_center input_up)
  ```

  **Implementation in header:** [linmath.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-400) · [LMX adapter: math.lm2:34170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34170)

  Source: [linmath.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-400) · [LMX adapter: math.lm2:34170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34170)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_6ad1151670490ac7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: linmath.h:400 (linmath: mat4x4_look_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-400) · [LMX adapter: math.lm2:34170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34170)

- [`math\linear\mat4x4_mul`](../../docs/core_catalog/bindings/math.lm2#L34104)

  **Call shape [`mat4x4_mul`](../../docs/core_catalog/bindings/math.lm2#L34104):**

  ```lm2
  math\linear\linmath\mat4x4_mul(input_M input_a input_b)
  ```

  **Implementation in header:** [linmath.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-165) · [LMX adapter: math.lm2:34089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34089)

  Source: [linmath.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-165) · [LMX adapter: math.lm2:34089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34089)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_7597625fb04e8871).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:165 (linmath: mat4x4_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-165) · [LMX adapter: math.lm2:34089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34089)

- [`math\linear\mat4x4_mul_vec4`](../../docs/core_catalog/bindings/math.lm2#L34429)

  **Call shape [`mat4x4_mul_vec4`](../../docs/core_catalog/bindings/math.lm2#L34429):**

  ```lm2
  math\linear\linmath\mat4x4_mul_vec4(input_r input_M input_v)
  ```

  **Implementation in header:** [linmath.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-176) · [LMX adapter: math.lm2:34421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34421)

  Source: [linmath.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-176) · [LMX adapter: math.lm2:34421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34421)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_7b5a96bd2f0100e4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:176 (linmath: mat4x4_mul_vec4)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-176) · [LMX adapter: math.lm2:34421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34421)

- [`math\linear\mat4x4_ortho`](../../docs/core_catalog/bindings/math.lm2#L33972)

  **Call shape [`mat4x4_ortho`](../../docs/core_catalog/bindings/math.lm2#L33972):**

  ```lm2
  math\linear\linmath\mat4x4_ortho(input_M input_l input_r input_b input_t input_n input_f)
  ```

  **Implementation in header:** [linmath.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-358) · [LMX adapter: math.lm2:33945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33945)

  Source: [linmath.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-358) · [LMX adapter: math.lm2:33945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33945)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_b1084dc8db452964).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: linmath.h:358 (linmath: mat4x4_ortho)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-358) · [LMX adapter: math.lm2:33945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33945)

- [`math\linear\mat4x4_orthonormalize`](../../docs/core_catalog/bindings/math.lm2#L33999)

  **Call shape [`mat4x4_orthonormalize`](../../docs/core_catalog/bindings/math.lm2#L33999):**

  ```lm2
  math\linear\linmath\mat4x4_orthonormalize(input_R input_M)
  ```

  **Implementation in header:** [linmath.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-319) · [LMX adapter: math.lm2:33993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33993)

  Source: [linmath.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-319) · [LMX adapter: math.lm2:33993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33993)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_6d4d0c7a2a64debd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:319 (linmath: mat4x4_orthonormalize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-319) · [LMX adapter: math.lm2:33993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33993)

- [`math\linear\mat4x4_perspective`](../../docs/core_catalog/bindings/math.lm2#L33940)

  **Call shape [`mat4x4_perspective`](../../docs/core_catalog/bindings/math.lm2#L33940):**

  ```lm2
  math\linear\linmath\mat4x4_perspective(input_m input_y_fov input_aspect input_n input_f)
  ```

  **Implementation in header:** [linmath.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-374) · [LMX adapter: math.lm2:33927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33927)

  Source: [linmath.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-374) · [LMX adapter: math.lm2:33927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33927)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_3faf16e0c33c8372).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: linmath.h:374 (linmath: mat4x4_perspective)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-374) · [LMX adapter: math.lm2:33927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33927)

- [`math\linear\mat4x4_rotate`](../../docs/core_catalog/bindings/math.lm2#L34084)

  **Call shape [`mat4x4_rotate`](../../docs/core_catalog/bindings/math.lm2#L34084):**

  ```lm2
  math\linear\linmath\mat4x4_rotate(input_R input_M input_x input_y input_z input_angle)
  ```

  **Implementation in header:** [linmath.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-208) · [LMX adapter: math.lm2:34070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34070)

  Source: [linmath.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-208) · [LMX adapter: math.lm2:34070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34070)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_a590700f113d9380).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:208 (linmath: mat4x4_rotate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-208) · [LMX adapter: math.lm2:34070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34070)

- [`math\linear\mat4x4_rotate_X`](../../docs/core_catalog/bindings/math.lm2#L34034)

  **Call shape [`mat4x4_rotate_X`](../../docs/core_catalog/bindings/math.lm2#L34034):**

  ```lm2
  math\linear\linmath\mat4x4_rotate_X(input_Q input_M input_angle)
  ```

  **Implementation in header:** [linmath.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-242) · [LMX adapter: math.lm2:34026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34026)

  Source: [linmath.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-242) · [LMX adapter: math.lm2:34026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34026)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_a778bbc83299b418).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:242 (linmath: mat4x4_rotate_X)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-242) · [LMX adapter: math.lm2:34026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34026)

- [`math\linear\mat4x4_rotate_Y`](../../docs/core_catalog/bindings/math.lm2#L34041)

  **Call shape [`mat4x4_rotate_Y`](../../docs/core_catalog/bindings/math.lm2#L34041):**

  ```lm2
  math\linear\linmath\mat4x4_rotate_Y(input_Q input_M input_angle)
  ```

  **Implementation in header:** [linmath.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-254) · [LMX adapter: math.lm2:34026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34026)

  Source: [linmath.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-254) · [LMX adapter: math.lm2:34026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34026)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_9f9f4d15de279a44).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:254 (linmath: mat4x4_rotate_Y)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-254) · [LMX adapter: math.lm2:34026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34026)

- [`math\linear\mat4x4_rotate_Z`](../../docs/core_catalog/bindings/math.lm2#L34048)

  **Call shape [`mat4x4_rotate_Z`](../../docs/core_catalog/bindings/math.lm2#L34048):**

  ```lm2
  math\linear\linmath\mat4x4_rotate_Z(input_Q input_M input_angle)
  ```

  **Implementation in header:** [linmath.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-266) · [LMX adapter: math.lm2:34026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34026)

  Source: [linmath.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-266) · [LMX adapter: math.lm2:34026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34026)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_e789b9cc963d2cd5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:266 (linmath: mat4x4_rotate_Z)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-266) · [LMX adapter: math.lm2:34026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34026)

- [`math\linear\mat4x4_row`](../../docs/core_catalog/bindings/math.lm2#L34416)

  **Call shape [`mat4x4_row`](../../docs/core_catalog/bindings/math.lm2#L34416):**

  ```lm2
  math\linear\linmath\mat4x4_row(input_r input_M input_i)
  ```

  **Implementation in header:** [linmath.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-119) · [LMX adapter: math.lm2:34401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34401)

  Source: [linmath.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-119) · [LMX adapter: math.lm2:34401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34401)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_2a297bc79c9925f4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:119 (linmath: mat4x4_row)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-119) · [LMX adapter: math.lm2:34401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34401)

- [`math\linear\mat4x4_scale`](../../docs/core_catalog/bindings/math.lm2#L34022)

  **Call shape [`mat4x4_scale`](../../docs/core_catalog/bindings/math.lm2#L34022):**

  ```lm2
  math\linear\linmath\mat4x4_scale(input_M input_a input_k)
  ```

  **Implementation in header:** [linmath.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-152) · [LMX adapter: math.lm2:34014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34014)

  Source: [linmath.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-152) · [LMX adapter: math.lm2:34014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34014)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_e83854fb6389a433).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:152 (linmath: mat4x4_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-152) · [LMX adapter: math.lm2:34014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34014)

- [`math\linear\mat4x4_scale_aniso`](../../docs/core_catalog/bindings/math.lm2#L34065)

  **Call shape [`mat4x4_scale_aniso`](../../docs/core_catalog/bindings/math.lm2#L34065):**

  ```lm2
  math\linear\linmath\mat4x4_scale_aniso(input_M input_a input_x input_y input_z)
  ```

  **Implementation in header:** [linmath.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-158) · [LMX adapter: math.lm2:34053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34053)

  Source: [linmath.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-158) · [LMX adapter: math.lm2:34053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34053)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_7dbff20d15e52dc9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:158 (linmath: mat4x4_scale_aniso)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-158) · [LMX adapter: math.lm2:34053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34053)

- [`math\linear\mat4x4_sub`](../../docs/core_catalog/bindings/math.lm2#L34111)

  **Call shape [`mat4x4_sub`](../../docs/core_catalog/bindings/math.lm2#L34111):**

  ```lm2
  math\linear\linmath\mat4x4_sub(input_M input_a input_b)
  ```

  **Implementation in header:** [linmath.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-146) · [LMX adapter: math.lm2:34089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34089)

  Source: [linmath.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-146) · [LMX adapter: math.lm2:34089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34089)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_73a57e9e7bcc3072).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:146 (linmath: mat4x4_sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-146) · [LMX adapter: math.lm2:34089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34089)

- [`math\linear\mat4x4_translate`](../../docs/core_catalog/bindings/math.lm2#L33922)

  **Call shape [`mat4x4_translate`](../../docs/core_catalog/bindings/math.lm2#L33922):**

  ```lm2
  math\linear\linmath\mat4x4_translate(input_T input_x input_y input_z)
  ```

  **Implementation in header:** [linmath.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-185) · [LMX adapter: math.lm2:33912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33912)

  Source: [linmath.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-185) · [LMX adapter: math.lm2:33912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33912)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_6fad30afe3ef34b2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:185 (linmath: mat4x4_translate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-185) · [LMX adapter: math.lm2:33912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33912)

- [`math\linear\mat4x4_translate_in_place`](../../docs/core_catalog/bindings/math.lm2#L33908)

  **Call shape [`mat4x4_translate_in_place`](../../docs/core_catalog/bindings/math.lm2#L33908):**

  ```lm2
  math\linear\linmath\mat4x4_translate_in_place(input_M input_x input_y input_z)
  ```

  **Implementation in header:** [linmath.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-192) · [LMX adapter: math.lm2:33898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33898)

  Source: [linmath.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-192) · [LMX adapter: math.lm2:33898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33898)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_eb22c9b9f7de5934).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:192 (linmath: mat4x4_translate_in_place)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-192) · [LMX adapter: math.lm2:33898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33898)

- [`math\linear\mat4x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L33989)

  **Call shape [`mat4x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L33989):**

  ```lm2
  math\linear\linmath\mat4x4_transpose(input_M input_N)
  ```

  **Implementation in header:** [linmath.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-131) · [LMX adapter: math.lm2:33977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33977)

  Source: [linmath.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-131) · [LMX adapter: math.lm2:33977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33977)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_8468552a2a3fa44b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:131 (linmath: mat4x4_transpose)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-131) · [LMX adapter: math.lm2:33977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33977)

<a id="family-matrix4"></a>
### 4 × 4 matrices

| Arguments | Meaning and use |
| --- | --- |
| `center`, `size` | Center `[x, y]` and size `[width, height]` of the window picking region. |
| `vp` | Viewport `[x, y, width, height]`; the result maps the picking region to the entire viewport. |

- [`math\linear\glms_pickmatrix`](../../docs/core_catalog/bindings/math.lm2#L20896)

  define a picking region

  **Result:** projected coordinates

  **Call shape [`glms_pickmatrix`](../../docs/core_catalog/bindings/math.lm2#L20896):**

  ```lm2
  math\linear\cglm\glms_pickmatrix(input_center input_size input_vp)
  ```

  <a id="worked-capi_a7bc8d4d9d374162"></a>
  **LMX example · `glms_pickmatrix`**

  Collect the inputs of `glms_pickmatrix` in one method description.

  ```lm2
  ReadGlmsPickmatrix:
      math\linear\cglm\vec2s: center
      math\linear\cglm\vec2s: size
      math\linear\cglm\vec4s: vp
      return: math\linear\cglm\mat4s
      run:
          return: math\linear\cglm\glms_pickmatrix(center size vp)
  ```

  Calling `run` yields a `mat4s` value that another method of the same input type can receive.

  **Implementation in header:** [project.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=en#line-156) · [LMX adapter: math.lm2:20885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20885)

  Source: [project.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=en#line-146) · [LMX adapter: math.lm2:20885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20885) · [project.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=en#line-156) · [LMX adapter: math.lm2:20885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20885)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a7bc8d4d9d374162).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

<a id="family-fixed"></a>
### Q16.16 calculations

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `matrix`, `at`, `bt` | `mf16` matrices: dimensions are stored in `rows`/`columns`, elements are Q16.16. `at` and `bt` are already transposed. |
| `dest`, `q`, `r` | Destination matrix; QR decomposition fills `q` and `r`. |
| `scalar`, `value` | A Q16.16 scalar for multiplication, division or filling. |
| `reorthogonalize` | Enables reorthogonalization in QR decomposition. |

- [`math\linear\mf16_add`](../../docs/core_catalog/bindings/math.lm2#L33318)

  In addition and subtraction, a = dest and b = dest are allowed.

  **Call shape [`mf16_add`](../../docs/core_catalog/bindings/math.lm2#L33318):**

  ```lm2
  math\linear\libfixmatrix\mf16_add(input_dest input_a input_b)
  ```

  **C implementation:** [fixmatrix.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-162)

  Source: [fixmatrix.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-80) · [LMX adapter: math.lm2:33309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33309) · [fixmatrix.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-81) · [LMX adapter: math.lm2:33309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33309)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_9b5f724e8d4e66de).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixmatrix.h:81 (libfixmatrix: mf16_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-81) · [LMX adapter: math.lm2:33309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33309)

- [`math\linear\mf16_cholesky`](../../docs/core_catalog/bindings/math.lm2#L33267)

  Cholesky decomposition of a symmetric positive-definite matrix (matrix square root)

  **Call shape [`mf16_cholesky`](../../docs/core_catalog/bindings/math.lm2#L33267):**

  ```lm2
  math\linear\libfixmatrix\mf16_cholesky(input_dest input_matrix)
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

  Source: [fixmatrix.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-406) · [fixmatrix.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-125) · [LMX adapter: math.lm2:33258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33258)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_eeddb47ff9c38534).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixmatrix.h:139 (libfixmatrix: mf16_cholesky)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-139) · [LMX adapter: math.lm2:33258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33258)

- [`math\linear\mf16_div_s`](../../docs/core_catalog/bindings/math.lm2#L33296)

  **Call shape [`mf16_div_s`](../../docs/core_catalog/bindings/math.lm2#L33296):**

  ```lm2
  math\linear\libfixmatrix\mf16_div_s(input_dest input_matrix input_scalar)
  ```

  **C implementation:** [fixmatrix.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-247)

  Source: [fixmatrix.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-91) · [LMX adapter: math.lm2:33288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33288)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_8fe3b7524ccf3b09).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixmatrix.h:91 (libfixmatrix: mf16_div_s)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-91) · [LMX adapter: math.lm2:33288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33288)

- [`math\linear\mf16_fill`](../../docs/core_catalog/bindings/math.lm2#L33245)

  Initialization functions. These expect rows and column counts to be set be the caller, everything else is initialized by the functions.

  **Call shape [`mf16_fill`](../../docs/core_catalog/bindings/math.lm2#L33245):**

  ```lm2
  math\linear\libfixmatrix\mf16_fill(input_dest input_value)
  ```

  <a id="worked-capi_d47daf5b099cb261"></a>
  **LMX example · `mf16_fill`**

  Count calls to `mf16_fill` while processing the next item.

  ```lm2
  if: hasItem
      math\linear\libfixmatrix\mf16_fill(dest givenValue)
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

  Source: [fixmatrix.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-4) · [fixmatrix.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-62) · [LMX adapter: math.lm2:33236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33236)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_d47daf5b099cb261).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixmatrix.h:66 (libfixmatrix: mf16_fill)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-66) · [LMX adapter: math.lm2:33236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33236)

- [`math\linear\mf16_fill_diagonal`](../../docs/core_catalog/bindings/math.lm2#L33253)

  Fill the diagonal entries with the given value and everything else with zeroes, and clear error status.

  **Call shape [`mf16_fill_diagonal`](../../docs/core_catalog/bindings/math.lm2#L33253):**

  ```lm2
  math\linear\libfixmatrix\mf16_fill_diagonal(input_dest input_value)
  ```

  **C implementation:** [fixmatrix.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-22)

  Source: [fixmatrix.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-68) · [LMX adapter: math.lm2:33236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33236) · [fixmatrix.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-69) · [LMX adapter: math.lm2:33236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33236)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_815efb4ef6d87d4e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixmatrix.h:69 (libfixmatrix: mf16_fill_diagonal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-69) · [LMX adapter: math.lm2:33236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33236)

- [`math\linear\mf16_invert_lt`](../../docs/core_catalog/bindings/math.lm2#L33276)

  Matrix inversion of a matrix through its lower triangular decomposition.

  **Call shape [`mf16_invert_lt`](../../docs/core_catalog/bindings/math.lm2#L33276):**

  ```lm2
  math\linear\libfixmatrix\mf16_invert_lt(input_dest input_matrix)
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

  Source: [fixmatrix.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-484) · [fixmatrix.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-141) · [LMX adapter: math.lm2:33258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33258)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_dabeddf574585582).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixmatrix.h:152 (libfixmatrix: mf16_invert_lt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-152) · [LMX adapter: math.lm2:33258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33258)

- [`math\linear\mf16_mul`](../../docs/core_catalog/bindings/math.lm2#L33326)

  Operations between two matrices

  **Call shape [`mf16_mul`](../../docs/core_catalog/bindings/math.lm2#L33326):**

  ```lm2
  math\linear\libfixmatrix\mf16_mul(input_dest input_a input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ******************************
  Operations between 2 matrices *
  *******************************

  </details>

  **C implementation:** [fixmatrix.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-39)

  Source: [fixmatrix.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-35) · [fixmatrix.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-71) · [LMX adapter: math.lm2:33309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33309)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_6cf9b89544559a6a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixmatrix.h:72 (libfixmatrix: mf16_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-72) · [LMX adapter: math.lm2:33309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33309)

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
          math\linear\libfixmatrix\mf16: a
          math\linear\libfixmatrix\mf16: b
          math\linear\libfixmatrix\mf16: out
          Standard\memset(@a 0 sizeof(a))
          Standard\memset(@b 0 sizeof(b))
          Standard\memset(@out 0 sizeof(out))
          a\rows := 2
          a\columns := 2
          b\rows := 2
          b\columns := 1
          a\data[0][0] := 2 * LibFixMathNative\one()
          a\data[1][1] := 3 * LibFixMathNative\one()
          b\data[0][0] := 4 * LibFixMathNative\one()
          b\data[1][0] := 5 * LibFixMathNative\one()
          math\linear\mf16_mul(@out @a @b)
          Standard\assert(out\rows = 2 && out\columns = 1 && out\errors = 0)
          Standard\assert(out\data[0][0] = 8 * LibFixMathNative\one() && out\data[1][0] = 15 * LibFixMathNative\one())
          Standard\puts("Q16.16 matrix result = [8, 15]; shape = 2x1")
          return: 0
  ```

  The result is a 2×1 column [8,15]. Also check that no overflow or incompatible-dimension flags were raised.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_fixed_matrix_scale.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_fixed_matrix_scale.lm3&lang=en&ref=main#line-1)

- [`math\linear\mf16_mul_at`](../../docs/core_catalog/bindings/math.lm2#L33359)

  Multiply transpose of at with b

  **Call shape [`mf16_mul_at`](../../docs/core_catalog/bindings/math.lm2#L33359):**

  ```lm2
  math\linear\libfixmatrix\mf16_mul_at(input_dest input_at input_b)
  ```

  **C implementation:** [fixmatrix.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-71)

  Source: [fixmatrix.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-70) · [fixmatrix.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-74) · [LMX adapter: math.lm2:33350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33350)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_1b658dde67f7005f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixmatrix.h:75 (libfixmatrix: mf16_mul_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-75) · [LMX adapter: math.lm2:33350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33350)

- [`math\linear\mf16_mul_bt`](../../docs/core_catalog/bindings/math.lm2#L33346)

  Multiply a with transpose of bt

  **Call shape [`mf16_mul_bt`](../../docs/core_catalog/bindings/math.lm2#L33346):**

  ```lm2
  math\linear\libfixmatrix\mf16_mul_bt(input_dest input_a input_bt)
  ```

  **C implementation:** [fixmatrix.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-102)

  Source: [fixmatrix.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-77) · [LMX adapter: math.lm2:33337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33337) · [fixmatrix.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-78) · [LMX adapter: math.lm2:33337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33337)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_e750a3b914e05c59).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixmatrix.h:78 (libfixmatrix: mf16_mul_bt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-78) · [LMX adapter: math.lm2:33337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33337)

- [`math\linear\mf16_mul_s`](../../docs/core_catalog/bindings/math.lm2#L33304)

  Operations of a matrix and a scalar matrix and dest can alias.

  **Call shape [`mf16_mul_s`](../../docs/core_catalog/bindings/math.lm2#L33304):**

  ```lm2
  math\linear\libfixmatrix\mf16_mul_s(input_dest input_matrix input_scalar)
  ```

  **C implementation:** [fixmatrix.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-242)

  Source: [fixmatrix.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-88) · [LMX adapter: math.lm2:33288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33288) · [fixmatrix.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-90) · [LMX adapter: math.lm2:33288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33288)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_8b99ed3c63cc877c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixmatrix.h:90 (libfixmatrix: mf16_mul_s)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-90) · [LMX adapter: math.lm2:33288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33288)

- [`math\linear\mf16_qr_decomposition`](../../docs/core_catalog/bindings/math.lm2#L33406)

  QR-decomposition of a matrix

  **Call shape [`mf16_qr_decomposition`](../../docs/core_catalog/bindings/math.lm2#L33406):**

  ```lm2
  math\linear\libfixmatrix\mf16_qr_decomposition(input_q input_r input_matrix input_reorthogonalize)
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

  Source: [fixmatrix.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-93) · [LMX adapter: math.lm2:33395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33395) · [fixmatrix.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-112) · [LMX adapter: math.lm2:33395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33395)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_430c6b6cd34a0b11).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixmatrix.h:112 (libfixmatrix: mf16_qr_decomposition)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-112) · [LMX adapter: math.lm2:33395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33395)

- [`math\linear\mf16_solve`](../../docs/core_catalog/bindings/math.lm2#L33378)

  Solving a system of linear equations Ax = b, or equivalently, left division A\b, using QR-decomposition. matrix is the b and x is stored to dest. Dest can alias with matrix or q, but not with r. matrix may have multiple columns, which are then solved independently. If you really really want and think that it is a good idea to invert matrices, you can do it by passing identity matrix as 'matrix'.

  **Call shape [`mf16_solve`](../../docs/core_catalog/bindings/math.lm2#L33378):**

  ```lm2
  math\linear\libfixmatrix\mf16_solve(input_dest input_q input_r input_matrix)
  ```

  **C implementation:** [fixmatrix.c:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-352)

  Source: [fixmatrix.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-114) · [LMX adapter: math.lm2:33364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33364) · [fixmatrix.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-123) · [LMX adapter: math.lm2:33364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33364)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_3ad3cbe1f15c479f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixmatrix.h:123 (libfixmatrix: mf16_solve)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-123) · [LMX adapter: math.lm2:33364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33364)

- [`math\linear\mf16_sub`](../../docs/core_catalog/bindings/math.lm2#L33333)

  **Call shape [`mf16_sub`](../../docs/core_catalog/bindings/math.lm2#L33333):**

  ```lm2
  math\linear\libfixmatrix\mf16_sub(input_dest input_a input_b)
  ```

  **C implementation:** [fixmatrix.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-167)

  Source: [fixmatrix.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-82) · [LMX adapter: math.lm2:33309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33309)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_8efd1b3e777d52e6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixmatrix.h:82 (libfixmatrix: mf16_sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-82) · [LMX adapter: math.lm2:33309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33309)

- [`math\linear\mf16_transpose`](../../docs/core_catalog/bindings/math.lm2#L33283)

  Operations on a single matrix matrix and dest can alias.

  **Call shape [`mf16_transpose`](../../docs/core_catalog/bindings/math.lm2#L33283):**

  ```lm2
  math\linear\libfixmatrix\mf16_transpose(input_dest input_matrix)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ******************************
  Operations on a single matrix *
  *******************************

  </details>

  **C implementation:** [fixmatrix.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-176)

  Source: [fixmatrix.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-172) · [fixmatrix.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-84) · [LMX adapter: math.lm2:33258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33258)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_19748d40ecea5ec3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixmatrix.h:86 (libfixmatrix: mf16_transpose)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-86) · [LMX adapter: math.lm2:33258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33258)

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
