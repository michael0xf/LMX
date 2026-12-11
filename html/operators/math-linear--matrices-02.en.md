# Matrices and linear systems — 2

Matrices and linear systems — the cglm, libfixmatrix and linmath.h libraries.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\linear`.

Matrix dimensions are explicit. In cglm names, `matCxR` means C columns and R rows; `mat4` is a 4 × 4 matrix. Matrix multiplication respects the inner dimension and factor order; transposition exchanges rows and columns.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| linmath.h | [Help](../../docs/core_catalog/bindings/base_linmath.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_linmath.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L34179) | Small float vector, matrix and quaternion operations. |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lm2) · [Example](../../docs/core_catalog/bindings/help/extras_cglm.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8980) | Vectors, matrices, quaternions and graphics transforms. |
| libfixmatrix | [Help](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lm2) · [Example](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L33366) | Small matrices, vectors and quaternions built on libfixmath Q16.16 values. |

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

- [`math\linear\glms_mat4x2_`](../../docs/core_catalog/bindings/math.lm2#L30288)

  Zero out the mat4x2s (dest).

  **Result:** [out] dest constructed mat4x2s from raw pointer

  **Call shape [`glms_mat4x2_`](../../docs/core_catalog/bindings/math.lm2#L30288):**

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

  - [mat4x2.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-45)
  - [mat4x2.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-59)
  - [mat4x2.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-78)
  - [mat4x2.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-93)
  - [mat4x2.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-107)
  - [mat4x2.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-121)

  </details>

  Source: [mat4x2.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x2.h#L38) · [mat4x2.h:45](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x2.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1c23da14ac49a9b6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mat4x2_make`](../../docs/core_catalog/bindings/math.lm2#L9132)

  **Call shape [`glms_mat4x2_make`](../../docs/core_catalog/bindings/math.lm2#L9132):**

  ```lm2
  math\linear\cglm\glms_mat4x2_make(input_src)
  ```

  **Implementation in header:** [mat4x2.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-59)

  Source: [mat4x2.h:59](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x2.h#L59) · [mat4x2.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4x2.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6b31b5564da5c6ed).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mat4x2_mul`](../../docs/core_catalog/bindings/math.lm2#L20160)

  **Call shape [`glms_mat4x2_mul`](../../docs/core_catalog/bindings/math.lm2#L20160):**

  ```lm2
  math\linear\cglm\glms_mat4x2_mul(input_m1 input_m2)
  ```

  **Implementation in header:** [mat4x2.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-78)

  Source: [mat4x2.h:78](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x2.h#L78) · [mat4x2.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4x2.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6586f8a41405bbc6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mat4x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L20174)

  **Call shape [`glms_mat4x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L20174):**

  ```lm2
  math\linear\cglm\glms_mat4x2_mulv(input_m input_v)
  ```

  **Implementation in header:** [mat4x2.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-93)

  Source: [mat4x2.h:93](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x2.h#L93) · [mat4x2.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4x2.h#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3e953267f579c313).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mat4x2_scale`](../../docs/core_catalog/bindings/math.lm2#L20147)

  **Call shape [`glms_mat4x2_scale`](../../docs/core_catalog/bindings/math.lm2#L20147):**

  ```lm2
  math\linear\cglm\glms_mat4x2_scale(input_m input_s)
  ```

  **Implementation in header:** [mat4x2.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-121)

  Source: [mat4x2.h:121](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x2.h#L121) · [mat4x2.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4x2.h#L116)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_410664c1e958edfa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mat4x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L13656)

  **Call shape [`glms_mat4x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L13656):**

  ```lm2
  math\linear\cglm\glms_mat4x2_transpose(input_m)
  ```

  **Implementation in header:** [mat4x2.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-107)

  Source: [mat4x2.h:107](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x2.h#L107) · [mat4x2.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4x2.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_49a88a16153fcd14).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mat4x2_zero`](../../docs/core_catalog/bindings/math.lm2#L24947)

  **Call shape [`glms_mat4x2_zero`](../../docs/core_catalog/bindings/math.lm2#L24947):**

  ```lm2
  math\linear\cglm\glms_mat4x2_zero()
  ```

  **Implementation in header:** [mat4x2.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=en#line-45)

  Source: [mat4x2.h:45](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x2.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_022077fd22a8c29e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mat4x3_`](../../docs/core_catalog/bindings/math.lm2#L30299)

  Zero out the mat4x3s (dest).

  **Result:** [out] dest constructed mat4x3s from raw pointer

  **Call shape [`glms_mat4x3_`](../../docs/core_catalog/bindings/math.lm2#L30299):**

  ```lm2
  math\linear\cglm\glms_mat4x3_(input_arg1)
  ```

  <details>
  <summary>Implementation in header — source variants (6)</summary>

  - [mat4x3.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-44)
  - [mat4x3.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-58)
  - [mat4x3.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-77)
  - [mat4x3.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-92)
  - [mat4x3.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-106)
  - [mat4x3.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-120)

  </details>

  Source: [mat4x3.h:37](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x3.h#L37) · [mat4x3.h:44](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x3.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_53bdcf1bd000a97d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mat4x3_make`](../../docs/core_catalog/bindings/math.lm2#L9142)

  **Call shape [`glms_mat4x3_make`](../../docs/core_catalog/bindings/math.lm2#L9142):**

  ```lm2
  math\linear\cglm\glms_mat4x3_make(input_src)
  ```

  **Implementation in header:** [mat4x3.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-58)

  Source: [mat4x3.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x3.h#L58) · [mat4x3.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4x3.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bcaf2da18de9ec99).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mat4x3_mul`](../../docs/core_catalog/bindings/math.lm2#L20278)

  **Call shape [`glms_mat4x3_mul`](../../docs/core_catalog/bindings/math.lm2#L20278):**

  ```lm2
  math\linear\cglm\glms_mat4x3_mul(input_m1 input_m2)
  ```

  **Implementation in header:** [mat4x3.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-77)

  Source: [mat4x3.h:77](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x3.h#L77) · [mat4x3.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4x3.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e0899c66149c37fb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mat4x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L20292)

  **Call shape [`glms_mat4x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L20292):**

  ```lm2
  math\linear\cglm\glms_mat4x3_mulv(input_m input_v)
  ```

  **Implementation in header:** [mat4x3.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-92)

  Source: [mat4x3.h:92](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x3.h#L92) · [mat4x3.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4x3.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_458d2de486e547b7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mat4x3_scale`](../../docs/core_catalog/bindings/math.lm2#L20265)

  **Call shape [`glms_mat4x3_scale`](../../docs/core_catalog/bindings/math.lm2#L20265):**

  ```lm2
  math\linear\cglm\glms_mat4x3_scale(input_m input_s)
  ```

  **Implementation in header:** [mat4x3.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-120)

  Source: [mat4x3.h:120](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x3.h#L120) · [mat4x3.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4x3.h#L115)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c8a797436cc2610a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mat4x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L13718)

  **Call shape [`glms_mat4x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L13718):**

  ```lm2
  math\linear\cglm\glms_mat4x3_transpose(input_m)
  ```

  **Implementation in header:** [mat4x3.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-106)

  Source: [mat4x3.h:106](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x3.h#L106) · [mat4x3.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/mat4x3.h#L101)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4603411aef22a3c4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mat4x3_zero`](../../docs/core_catalog/bindings/math.lm2#L24955)

  **Call shape [`glms_mat4x3_zero`](../../docs/core_catalog/bindings/math.lm2#L24955):**

  ```lm2
  math\linear\cglm\glms_mat4x3_zero()
  ```

  **Implementation in header:** [mat4x3.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=en#line-44)

  Source: [mat4x3.h:44](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x3.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_645daca3d2a3cfa1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\mat4x4_add`](../../docs/core_catalog/bindings/math.lm2#L34409)

  **Call shape [`mat4x4_add`](../../docs/core_catalog/bindings/math.lm2#L34409):**

  ```lm2
  math\linear\linmath\mat4x4_add(input_M input_a input_b)
  ```

  **Implementation in header:** [linmath.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-140)

  Source: [linmath.h:140](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_a91b25f97bef8e88).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: mat4x4_add](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L140)

- [`math\linear\mat4x4_arcball`](../../docs/core_catalog/bindings/math.lm2#L34453)

  **Call shape [`mat4x4_arcball`](../../docs/core_catalog/bindings/math.lm2#L34453):**

  ```lm2
  math\linear\linmath\mat4x4_arcball(input_R input_M input__a input__b input_s)
  ```

  **Implementation in header:** [linmath.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-576)

  Source: [linmath.h:576](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L576)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_8ccb6d15de0c0dc7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: mat4x4_arcball](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L576)

- [`math\linear\mat4x4_col`](../../docs/core_catalog/bindings/math.lm2#L34721)

  **Call shape [`mat4x4_col`](../../docs/core_catalog/bindings/math.lm2#L34721):**

  ```lm2
  math\linear\linmath\mat4x4_col(input_r input_M input_i)
  ```

  **Implementation in header:** [linmath.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-125)

  Source: [linmath.h:125](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L125)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_09c54dc7816ec8e4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: mat4x4_col](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L125)

- [`math\linear\mat4x4_dup`](../../docs/core_catalog/bindings/math.lm2#L34295)

  **Call shape [`mat4x4_dup`](../../docs/core_catalog/bindings/math.lm2#L34295):**

  ```lm2
  math\linear\linmath\mat4x4_dup(input_M input_N)
  ```

  **Implementation in header:** [linmath.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-113)

  Source: [linmath.h:113](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L113)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_8dea46093a5fda1a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: mat4x4_dup](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L113)

- [`math\linear\mat4x4_from_vec3_mul_outer`](../../docs/core_catalog/bindings/math.lm2#L34477)

  **Call shape [`mat4x4_from_vec3_mul_outer`](../../docs/core_catalog/bindings/math.lm2#L34477):**

  ```lm2
  math\linear\linmath\mat4x4_from_vec3_mul_outer(input_M input_a input_b)
  ```

  **Implementation in header:** [linmath.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-202)

  Source: [linmath.h:202](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L202)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_9b2da424afddb6fa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: mat4x4_from_vec3_mul_outer](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L202)

- [`math\linear\mat4x4_frustum`](../../docs/core_catalog/bindings/math.lm2#L34273)

  **Call shape [`mat4x4_frustum`](../../docs/core_catalog/bindings/math.lm2#L34273):**

  ```lm2
  math\linear\linmath\mat4x4_frustum(input_M input_l input_r input_b input_t input_n input_f)
  ```

  **Implementation in header:** [linmath.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-342)

  Source: [linmath.h:342](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L342)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_c977f362f4cc7b41).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: linmath: mat4x4_frustum](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L342)

- [`math\linear\mat4x4_identity`](../../docs/core_catalog/bindings/math.lm2#L34196)

  **Call shape [`mat4x4_identity`](../../docs/core_catalog/bindings/math.lm2#L34196):**

  ```lm2
  math\linear\linmath\mat4x4_identity(input_M)
  ```

  **Implementation in header:** [linmath.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-106)

  Source: [linmath.h:106](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L106)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_8afa026c8a3953bb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: mat4x4_identity](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L106)

- [`math\linear\mat4x4_invert`](../../docs/core_catalog/bindings/math.lm2#L34321)

  **Call shape [`mat4x4_invert`](../../docs/core_catalog/bindings/math.lm2#L34321):**

  ```lm2
  math\linear\linmath\mat4x4_invert(input_T input_M)
  ```

  **Implementation in header:** [linmath.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-278)

  Source: [linmath.h:278](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L278)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_dd82e666a6bd6b54).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: mat4x4_invert](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L278)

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
          math\linear\linmath\vec4: local [1.0, 2.0, 3.0, 1.0]
          math\linear\linmath\vec4: world [0.0, 0.0, 0.0, 0.0]
          math\linear\linmath\vec4: restored [0.0, 0.0, 0.0, 0.0]
          math\linear\mat4x4_translate(transform, 10.0, -2.0, 5.0)
          math\linear\mat4x4_mul_vec4(world transform local)
          math\linear\mat4x4_invert(inverse transform)
          math\linear\mat4x4_mul_vec4(restored inverse world)
          Standard\assert(world[0] = 11.0)
          Standard\assert(world[1] = 0.0)
          Standard\assert(world[2] = 8.0)
          Standard\assert(world[3] = 1.0)
          int: i 0
          while: i < 4
              Standard\assert(math\fabs(restored[i] - local[i]) < 1e-6)
              i := i + 1
          Standard\puts("world = (11, 0, 8); local point restored")
          return: 0
  ```

  The world position is (11,0,8). The inverse transformation restores all four original coordinates.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-transform-roundtrip.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-transform-roundtrip.lm3&lang=en&ref=main#line-1)

- [`math\linear\mat4x4_look_at`](../../docs/core_catalog/bindings/math.lm2#L34492)

  **Call shape [`mat4x4_look_at`](../../docs/core_catalog/bindings/math.lm2#L34492):**

  ```lm2
  math\linear\linmath\mat4x4_look_at(input_m input_eye input_center input_up)
  ```

  **Implementation in header:** [linmath.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-400)

  Source: [linmath.h:400](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L400)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_6ad1151670490ac7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: linmath: mat4x4_look_at](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L400)

- [`math\linear\mat4x4_mul`](../../docs/core_catalog/bindings/math.lm2#L34416)

  **Call shape [`mat4x4_mul`](../../docs/core_catalog/bindings/math.lm2#L34416):**

  ```lm2
  math\linear\linmath\mat4x4_mul(input_M input_a input_b)
  ```

  **Implementation in header:** [linmath.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-165)

  Source: [linmath.h:165](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_7597625fb04e8871).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: mat4x4_mul](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L165)

- [`math\linear\mat4x4_mul_vec4`](../../docs/core_catalog/bindings/math.lm2#L34741)

  **Call shape [`mat4x4_mul_vec4`](../../docs/core_catalog/bindings/math.lm2#L34741):**

  ```lm2
  math\linear\linmath\mat4x4_mul_vec4(input_r input_M input_v)
  ```

  **Implementation in header:** [linmath.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-176)

  Source: [linmath.h:176](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L176)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_7b5a96bd2f0100e4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: mat4x4_mul_vec4](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L176)

- [`math\linear\mat4x4_ortho`](../../docs/core_catalog/bindings/math.lm2#L34284)

  **Call shape [`mat4x4_ortho`](../../docs/core_catalog/bindings/math.lm2#L34284):**

  ```lm2
  math\linear\linmath\mat4x4_ortho(input_M input_l input_r input_b input_t input_n input_f)
  ```

  **Implementation in header:** [linmath.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-358)

  Source: [linmath.h:358](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L358)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_b1084dc8db452964).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: linmath: mat4x4_ortho](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L358)

- [`math\linear\mat4x4_orthonormalize`](../../docs/core_catalog/bindings/math.lm2#L34311)

  **Call shape [`mat4x4_orthonormalize`](../../docs/core_catalog/bindings/math.lm2#L34311):**

  ```lm2
  math\linear\linmath\mat4x4_orthonormalize(input_R input_M)
  ```

  **Implementation in header:** [linmath.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-319)

  Source: [linmath.h:319](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L319)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_6d4d0c7a2a64debd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: mat4x4_orthonormalize](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L319)

- [`math\linear\mat4x4_perspective`](../../docs/core_catalog/bindings/math.lm2#L34252)

  **Call shape [`mat4x4_perspective`](../../docs/core_catalog/bindings/math.lm2#L34252):**

  ```lm2
  math\linear\linmath\mat4x4_perspective(input_m input_y_fov input_aspect input_n input_f)
  ```

  **Implementation in header:** [linmath.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-374)

  Source: [linmath.h:374](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L374)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_3faf16e0c33c8372).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: linmath: mat4x4_perspective](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L374)

- [`math\linear\mat4x4_rotate`](../../docs/core_catalog/bindings/math.lm2#L34396)

  **Call shape [`mat4x4_rotate`](../../docs/core_catalog/bindings/math.lm2#L34396):**

  ```lm2
  math\linear\linmath\mat4x4_rotate(input_R input_M input_x input_y input_z input_angle)
  ```

  **Implementation in header:** [linmath.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-208)

  Source: [linmath.h:208](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L208)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_a590700f113d9380).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: mat4x4_rotate](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L208)

- [`math\linear\mat4x4_rotate_X`](../../docs/core_catalog/bindings/math.lm2#L34346)

  **Call shape [`mat4x4_rotate_X`](../../docs/core_catalog/bindings/math.lm2#L34346):**

  ```lm2
  math\linear\linmath\mat4x4_rotate_X(input_Q input_M input_angle)
  ```

  **Implementation in header:** [linmath.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-242)

  Source: [linmath.h:242](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L242)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_a778bbc83299b418).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: mat4x4_rotate_X](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L242)

- [`math\linear\mat4x4_rotate_Y`](../../docs/core_catalog/bindings/math.lm2#L34353)

  **Call shape [`mat4x4_rotate_Y`](../../docs/core_catalog/bindings/math.lm2#L34353):**

  ```lm2
  math\linear\linmath\mat4x4_rotate_Y(input_Q input_M input_angle)
  ```

  **Implementation in header:** [linmath.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-254)

  Source: [linmath.h:254](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L254)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_9f9f4d15de279a44).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: mat4x4_rotate_Y](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L254)

- [`math\linear\mat4x4_rotate_Z`](../../docs/core_catalog/bindings/math.lm2#L34360)

  **Call shape [`mat4x4_rotate_Z`](../../docs/core_catalog/bindings/math.lm2#L34360):**

  ```lm2
  math\linear\linmath\mat4x4_rotate_Z(input_Q input_M input_angle)
  ```

  **Implementation in header:** [linmath.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-266)

  Source: [linmath.h:266](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L266)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_e789b9cc963d2cd5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: mat4x4_rotate_Z](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L266)

- [`math\linear\mat4x4_row`](../../docs/core_catalog/bindings/math.lm2#L34728)

  **Call shape [`mat4x4_row`](../../docs/core_catalog/bindings/math.lm2#L34728):**

  ```lm2
  math\linear\linmath\mat4x4_row(input_r input_M input_i)
  ```

  **Implementation in header:** [linmath.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-119)

  Source: [linmath.h:119](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L119)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_2a297bc79c9925f4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: mat4x4_row](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L119)

- [`math\linear\mat4x4_scale`](../../docs/core_catalog/bindings/math.lm2#L34334)

  **Call shape [`mat4x4_scale`](../../docs/core_catalog/bindings/math.lm2#L34334):**

  ```lm2
  math\linear\linmath\mat4x4_scale(input_M input_a input_k)
  ```

  **Implementation in header:** [linmath.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-152)

  Source: [linmath.h:152](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L152)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_e83854fb6389a433).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: mat4x4_scale](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L152)

- [`math\linear\mat4x4_scale_aniso`](../../docs/core_catalog/bindings/math.lm2#L34377)

  **Call shape [`mat4x4_scale_aniso`](../../docs/core_catalog/bindings/math.lm2#L34377):**

  ```lm2
  math\linear\linmath\mat4x4_scale_aniso(input_M input_a input_x input_y input_z)
  ```

  **Implementation in header:** [linmath.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-158)

  Source: [linmath.h:158](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L158)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_7dbff20d15e52dc9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: mat4x4_scale_aniso](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L158)

- [`math\linear\mat4x4_sub`](../../docs/core_catalog/bindings/math.lm2#L34423)

  **Call shape [`mat4x4_sub`](../../docs/core_catalog/bindings/math.lm2#L34423):**

  ```lm2
  math\linear\linmath\mat4x4_sub(input_M input_a input_b)
  ```

  **Implementation in header:** [linmath.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-146)

  Source: [linmath.h:146](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L146)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_73a57e9e7bcc3072).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: mat4x4_sub](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L146)

- [`math\linear\mat4x4_translate`](../../docs/core_catalog/bindings/math.lm2#L34235)

  **Call shape [`mat4x4_translate`](../../docs/core_catalog/bindings/math.lm2#L34235):**

  ```lm2
  math\linear\linmath\mat4x4_translate(input_T input_x input_y input_z)
  ```

  **Implementation in header:** [linmath.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-185)

  Source: [linmath.h:185](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L185)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_6fad30afe3ef34b2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: mat4x4_translate](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L185)

- [`math\linear\mat4x4_translate_in_place`](../../docs/core_catalog/bindings/math.lm2#L34221)

  **Call shape [`mat4x4_translate_in_place`](../../docs/core_catalog/bindings/math.lm2#L34221):**

  ```lm2
  math\linear\linmath\mat4x4_translate_in_place(input_M input_x input_y input_z)
  ```

  **Implementation in header:** [linmath.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-192)

  Source: [linmath.h:192](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L192)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_eb22c9b9f7de5934).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: mat4x4_translate_in_place](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L192)

- [`math\linear\mat4x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L34301)

  **Call shape [`mat4x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L34301):**

  ```lm2
  math\linear\linmath\mat4x4_transpose(input_M input_N)
  ```

  **Implementation in header:** [linmath.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-131)

  Source: [linmath.h:131](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_8468552a2a3fa44b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: mat4x4_transpose](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L131)

<a id="family-matrix4"></a>
### 4 × 4 matrices

| Arguments | Meaning and use |
| --- | --- |
| `center`, `size` | Center `[x, y]` and size `[width, height]` of the window picking region. |
| `vp` | Viewport `[x, y, width, height]`; the result maps the picking region to the entire viewport. |

- [`math\linear\glms_pickmatrix`](../../docs/core_catalog/bindings/math.lm2#L21014)

  define a picking region

  **Result:** projected coordinates

  **Call shape [`glms_pickmatrix`](../../docs/core_catalog/bindings/math.lm2#L21014):**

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

  **Implementation in header:** [project.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=en#line-156)

  Source: [project.h:146](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/project.h#L146) · [project.h:156](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/project.h#L156)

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

- [`math\linear\mf16_add`](../../docs/core_catalog/bindings/math.lm2#L33628)

  In addition and subtraction, a = dest and b = dest are allowed.

  **Call shape [`mf16_add`](../../docs/core_catalog/bindings/math.lm2#L33628):**

  ```lm2
  math\linear\libfixmatrix\mf16_add(input_dest input_a input_b)
  ```

  **C implementation:** [fixmatrix.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-162)

  Source: [fixmatrix.h:80](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L80) · [fixmatrix.h:81](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_9b5f724e8d4e66de).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: mf16_add](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L81)

- [`math\linear\mf16_cholesky`](../../docs/core_catalog/bindings/math.lm2#L33579)

  Cholesky decomposition of a symmetric positive-definite matrix (matrix square root)

  **Call shape [`mf16_cholesky`](../../docs/core_catalog/bindings/math.lm2#L33579):**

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

  Source: [fixmatrix.c:406](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.c#L406) · [fixmatrix.h:125](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L125)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_eeddb47ff9c38534).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: mf16_cholesky](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L139)

- [`math\linear\mf16_div_s`](../../docs/core_catalog/bindings/math.lm2#L33606)

  **Call shape [`mf16_div_s`](../../docs/core_catalog/bindings/math.lm2#L33606):**

  ```lm2
  math\linear\libfixmatrix\mf16_div_s(input_dest input_matrix input_scalar)
  ```

  **C implementation:** [fixmatrix.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-247)

  Source: [fixmatrix.h:91](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_8fe3b7524ccf3b09).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: mf16_div_s](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L91)

- [`math\linear\mf16_fill`](../../docs/core_catalog/bindings/math.lm2#L33560)

  Initialization functions. These expect rows and column counts to be set be the caller, everything else is initialized by the functions.

  **Call shape [`mf16_fill`](../../docs/core_catalog/bindings/math.lm2#L33560):**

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

  Source: [fixmatrix.c:4](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.c#L4) · [fixmatrix.h:62](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_d47daf5b099cb261).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: mf16_fill](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L66)

- [`math\linear\mf16_fill_diagonal`](../../docs/core_catalog/bindings/math.lm2#L33567)

  Fill the diagonal entries with the given value and everything else with zeroes, and clear error status.

  **Call shape [`mf16_fill_diagonal`](../../docs/core_catalog/bindings/math.lm2#L33567):**

  ```lm2
  math\linear\libfixmatrix\mf16_fill_diagonal(input_dest input_value)
  ```

  **C implementation:** [fixmatrix.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-22)

  Source: [fixmatrix.h:68](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L68) · [fixmatrix.h:69](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_815efb4ef6d87d4e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: mf16_fill_diagonal](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L69)

- [`math\linear\mf16_invert_lt`](../../docs/core_catalog/bindings/math.lm2#L33586)

  Matrix inversion of a matrix through its lower triangular decomposition.

  **Call shape [`mf16_invert_lt`](../../docs/core_catalog/bindings/math.lm2#L33586):**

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

  Source: [fixmatrix.c:484](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.c#L484) · [fixmatrix.h:141](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L141)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_dabeddf574585582).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: mf16_invert_lt](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L152)

- [`math\linear\mf16_mul`](../../docs/core_catalog/bindings/math.lm2#L33636)

  Operations between two matrices

  **Call shape [`mf16_mul`](../../docs/core_catalog/bindings/math.lm2#L33636):**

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

  Source: [fixmatrix.c:35](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.c#L35) · [fixmatrix.h:71](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_6cf9b89544559a6a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: mf16_mul](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L72)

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

- [`math\linear\mf16_mul_at`](../../docs/core_catalog/bindings/math.lm2#L33669)

  Multiply transpose of at with b

  **Call shape [`mf16_mul_at`](../../docs/core_catalog/bindings/math.lm2#L33669):**

  ```lm2
  math\linear\libfixmatrix\mf16_mul_at(input_dest input_at input_b)
  ```

  **C implementation:** [fixmatrix.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-71)

  Source: [fixmatrix.c:70](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.c#L70) · [fixmatrix.h:74](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_1b658dde67f7005f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: mf16_mul_at](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L75)

- [`math\linear\mf16_mul_bt`](../../docs/core_catalog/bindings/math.lm2#L33656)

  Multiply a with transpose of bt

  **Call shape [`mf16_mul_bt`](../../docs/core_catalog/bindings/math.lm2#L33656):**

  ```lm2
  math\linear\libfixmatrix\mf16_mul_bt(input_dest input_a input_bt)
  ```

  **C implementation:** [fixmatrix.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-102)

  Source: [fixmatrix.h:77](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L77) · [fixmatrix.h:78](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_e750a3b914e05c59).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: mf16_mul_bt](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L78)

- [`math\linear\mf16_mul_s`](../../docs/core_catalog/bindings/math.lm2#L33614)

  Operations of a matrix and a scalar matrix and dest can alias.

  **Call shape [`mf16_mul_s`](../../docs/core_catalog/bindings/math.lm2#L33614):**

  ```lm2
  math\linear\libfixmatrix\mf16_mul_s(input_dest input_matrix input_scalar)
  ```

  **C implementation:** [fixmatrix.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-242)

  Source: [fixmatrix.h:88](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L88) · [fixmatrix.h:90](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_8b99ed3c63cc877c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: mf16_mul_s](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L90)

- [`math\linear\mf16_qr_decomposition`](../../docs/core_catalog/bindings/math.lm2#L33716)

  QR-decomposition of a matrix

  **Call shape [`mf16_qr_decomposition`](../../docs/core_catalog/bindings/math.lm2#L33716):**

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

  Source: [fixmatrix.h:93](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L93) · [fixmatrix.h:112](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L112)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_430c6b6cd34a0b11).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: mf16_qr_decomposition](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L112)

- [`math\linear\mf16_solve`](../../docs/core_catalog/bindings/math.lm2#L33688)

  Solving a system of linear equations Ax = b, or equivalently, left division A\b, using QR-decomposition. matrix is the b and x is stored to dest. Dest can alias with matrix or q, but not with r. matrix may have multiple columns, which are then solved independently. If you really really want and think that it is a good idea to invert matrices, you can do it by passing identity matrix as 'matrix'.

  **Call shape [`mf16_solve`](../../docs/core_catalog/bindings/math.lm2#L33688):**

  ```lm2
  math\linear\libfixmatrix\mf16_solve(input_dest input_q input_r input_matrix)
  ```

  **C implementation:** [fixmatrix.c:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-352)

  Source: [fixmatrix.h:114](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L114) · [fixmatrix.h:123](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L123)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_3ad3cbe1f15c479f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: mf16_solve](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L123)

- [`math\linear\mf16_sub`](../../docs/core_catalog/bindings/math.lm2#L33643)

  **Call shape [`mf16_sub`](../../docs/core_catalog/bindings/math.lm2#L33643):**

  ```lm2
  math\linear\libfixmatrix\mf16_sub(input_dest input_a input_b)
  ```

  **C implementation:** [fixmatrix.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-167)

  Source: [fixmatrix.h:82](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_8efd1b3e777d52e6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: mf16_sub](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L82)

- [`math\linear\mf16_transpose`](../../docs/core_catalog/bindings/math.lm2#L33593)

  Operations on a single matrix matrix and dest can alias.

  **Call shape [`mf16_transpose`](../../docs/core_catalog/bindings/math.lm2#L33593):**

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

  Source: [fixmatrix.c:172](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.c#L172) · [fixmatrix.h:84](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_19748d40ecea5ec3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: mf16_transpose](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L86)

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
