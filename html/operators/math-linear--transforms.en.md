# Translation, rotation and scale

Translation, rotation and scale — the cglm library.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\linear`.

Translation, rotation and scaling build or modify a transformation matrix. Operations ending in `_to` write to a separate destination. When composing transformations, multiplication order determines the point's final position.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lm2) · [Example](../../docs/core_catalog/bindings/help/extras_cglm.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8826) | Vectors, matrices, quaternions and graphics transforms. |

<a id="purpose-transforms"></a>
## Translation, rotation and scale

Affine transformations and their translation, rotation and scale components.


<a id="family-decompose"></a>
### Parameters of an existing transform

| Arguments | Meaning and use |
| --- | --- |
| `m` | Source 4 × 4 transform. |
| `t`, `r`, `s` | Decomposition outputs: translation, rotation and scale; `s` holds three scale factors. |

- [`math\linear\decompose`](../../docs/core_catalog/bindings/math.lm2#L18620)

  decompose affine transform, TODO: extract shear factors. DON'T pass projected matrix here

  **Call shape [`glm_decompose`](../../docs/core_catalog/bindings/math.lm2#L18620):**

  ```lm2
  math\linear\cglm\decompose(input_m input_t input_r input_s)
  ```

  **Implementation in header:** [affine.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=en#line-230) · [LMX adapter: math.lm2:18609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18609)

  Source: [affine.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=en#line-219) · [LMX adapter: math.lm2:18609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18609) · [affine.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=en#line-230) · [LMX adapter: math.lm2:18609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18609)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ee4e3350297a7afc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\decompose_rs`](../../docs/core_catalog/bindings/math.lm2#L18265)

  decompose rotation matrix (mat4) and scale vector [Sx, Sy, Sz] DON'T pass projected matrix here

  **Call shape [`glm_decompose_rs`](../../docs/core_catalog/bindings/math.lm2#L18265):**

  ```lm2
  math\linear\cglm\decompose_rs(input_m input_r input_s)
  ```

  **Implementation in header:** [affine.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=en#line-190) · [LMX adapter: math.lm2:18257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18257)

  Source: [affine.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=en#line-180) · [LMX adapter: math.lm2:18257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18257) · [affine.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=en#line-190) · [LMX adapter: math.lm2:18257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18257)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0750098ddcf7d710).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\decompose_scalev`](../../docs/core_catalog/bindings/math.lm2#L18340)

  decompose scale vector

  **Call shape [`glm_decompose_scalev`](../../docs/core_catalog/bindings/math.lm2#L18340):**

  ```lm2
  math\linear\cglm\decompose_scalev(input_m input_s)
  ```

  **Implementation in header:** [affine.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=en#line-158) · [LMX adapter: math.lm2:18333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18333)

  Source: [affine.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=en#line-150) · [LMX adapter: math.lm2:18333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18333) · [affine.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=en#line-158) · [LMX adapter: math.lm2:18333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18333)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_765c65b6bb15f26e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_decompose`](../../docs/core_catalog/bindings/math.lm2#L18628)

  **Call shape [`glmc_decompose`](../../docs/core_catalog/bindings/math.lm2#L18628):**

  ```lm2
  math\linear\cglm\glmc_decompose(input_m input_t input_r input_s)
  ```

  **C implementation:** [affine.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-205)

  Source: [affine.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=en#line-102) · [LMX adapter: math.lm2:18609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18609) · [affine.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-205)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3236caa3369e151c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_decompose_rs`](../../docs/core_catalog/bindings/math.lm2#L18272)

  **Call shape [`glmc_decompose_rs`](../../docs/core_catalog/bindings/math.lm2#L18272):**

  ```lm2
  math\linear\cglm\glmc_decompose_rs(input_m input_r input_s)
  ```

  **C implementation:** [affine.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-133)

  Source: [affine.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=en#line-98) · [LMX adapter: math.lm2:18257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18257) · [affine.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-133)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_98925863688f663d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_decompose_scalev`](../../docs/core_catalog/bindings/math.lm2#L18346)

  **Call shape [`glmc_decompose_scalev`](../../docs/core_catalog/bindings/math.lm2#L18346):**

  ```lm2
  math\linear\cglm\glmc_decompose_scalev(input_m input_s)
  ```

  **C implementation:** [affine.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-121)

  Source: [affine.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=en#line-90) · [LMX adapter: math.lm2:18333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18333) · [affine.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-121)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cf7337b30664a723).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_decompose`](../../docs/core_catalog/bindings/math.lm2#L19610)

  decompose affine transform, TODO: extract shear factors. DON'T pass projected matrix here

  **Call shape [`glms_decompose`](../../docs/core_catalog/bindings/math.lm2#L19610):**

  ```lm2
  math\linear\cglm\glms_decompose(input_m input_t input_r input_s)
  ```

  **Implementation in header:** [affine.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=en#line-194) · [LMX adapter: math.lm2:19599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19599)

  Source: [affine.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=en#line-183) · [LMX adapter: math.lm2:19599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19599) · [affine.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=en#line-194) · [LMX adapter: math.lm2:19599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19599)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3966b093b128b866).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_decompose_rs`](../../docs/core_catalog/bindings/math.lm2#L19446)

  decompose rotation matrix (mat4) and scale vector [Sx, Sy, Sz] DON'T pass projected matrix here

  **Call shape [`glms_decompose_rs`](../../docs/core_catalog/bindings/math.lm2#L19446):**

  ```lm2
  math\linear\cglm\glms_decompose_rs(input_m input_r input_s)
  ```

  **Implementation in header:** [affine.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=en#line-179) · [LMX adapter: math.lm2:19437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19437)

  Source: [affine.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=en#line-169) · [LMX adapter: math.lm2:19437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19437) · [affine.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=en#line-179) · [LMX adapter: math.lm2:19437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19437)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c354b7e8d10cf671).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_decompose_scalev`](../../docs/core_catalog/bindings/math.lm2#L13115)

  decompose scale vector

  **Result:** scale vector (Sx, Sy, Sz)

  **Call shape [`glms_decompose_scalev`](../../docs/core_catalog/bindings/math.lm2#L13115):**

  ```lm2
  math\linear\cglm\glms_decompose_scalev(input_m)
  ```

  <a id="worked-capi_b88a7bfc8221aa22"></a>
  **LMX example · `glms_decompose_scalev`**

  Collect the inputs of `glms_decompose_scalev` in one method description.

  ```lm2
  ReadGlmsDecomposeScalev:
      math\linear\cglm\mat4s: m
      return: math\linear\cglm\vec3s
      run:
          return: math\linear\cglm\glms_decompose_scalev(m)
  ```

  Calling `run` yields a `vec3s` value that another method of the same input type can receive.

  **Implementation in header:** [affine.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=en#line-149) · [LMX adapter: math.lm2:13108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13108)

  Source: [affine.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=en#line-141) · [LMX adapter: math.lm2:13108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13108) · [affine.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=en#line-149) · [LMX adapter: math.lm2:13108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13108)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b88a7bfc8221aa22).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

<a id="family-rotation"></a>
### Rotation

| Arguments | Meaning and use |
| --- | --- |
| `m` | A 4 × 4 matrix (3 × 3 for `rotate2d`). Rotation forms without a separate destination modify it in place. |
| `angle`, `rad`, `angles` | An angle or three Euler angles in radians. |
| `axis`, `pivot` | Three-component rotation axis and pivot. |
| `ord` | Euler axis order for the operation that accepts an explicit order. |
| `dest` | Destination matrix; `glms_*` returns it by value. |

- [`math\linear\euler`](../../docs/core_catalog/bindings/math.lm2#L21338)

  build rotation matrix from euler angles

  **Call shape [`glm_euler`](../../docs/core_catalog/bindings/math.lm2#L21338):**

  ```lm2
  math\linear\cglm\euler(input_angles input_dest)
  ```

  **Implementation in header:** [euler.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-176) · [LMX adapter: math.lm2:21331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21331)

  Source: [euler.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-168) · [LMX adapter: math.lm2:21331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21331) · [euler.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-176) · [LMX adapter: math.lm2:21331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21331)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5b5a142f8a83dc26).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_angles`](../../docs/core_catalog/bindings/math.lm2#L18323)

  extract euler angles (in radians) using xyz order

  **Call shape [`glm_euler_angles`](../../docs/core_catalog/bindings/math.lm2#L18323):**

  ```lm2
  math\linear\cglm\euler_angles(input_m input_dest)
  ```

  **Implementation in header:** [euler.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-100) · [LMX adapter: math.lm2:18316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18316)

  Source: [euler.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-92) · [LMX adapter: math.lm2:18316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18316) · [euler.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-100) · [LMX adapter: math.lm2:18316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18316)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6e2bac74ff3f0483).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_by_order`](../../docs/core_catalog/bindings/math.lm2#L21282)

  build rotation matrix from euler angles

  **Call shape [`glm_euler_by_order`](../../docs/core_catalog/bindings/math.lm2#L21282):**

  ```lm2
  math\linear\cglm\euler_by_order(input_angles input_ord input_dest)
  ```

  **Implementation in header:** [euler.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-382) · [LMX adapter: math.lm2:21273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21273)

  Source: [euler.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-373) · [LMX adapter: math.lm2:21273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21273) · [euler.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-382) · [LMX adapter: math.lm2:21273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21273)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_25b0fb5a8eeaa8f2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_order`](../../docs/core_catalog/bindings/math.lm2#L10149)

  Types: enum glm_euler_seq

  **Call shape [`glm_euler_order`](../../docs/core_catalog/bindings/math.lm2#L10149):**

  ```lm2
  math\linear\cglm\euler_order(input_ord)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Functions:
  CGLM_INLINE glm_euler_seq glm_euler_order(int newOrder[3]);
  CGLM_INLINE void glm_euler_angles(mat4 m, vec3 dest);
  CGLM_INLINE void glm_euler(vec3 angles, mat4 dest);
  CGLM_INLINE void glm_euler_xyz(vec3 angles, mat4 dest);
  CGLM_INLINE void glm_euler_zyx(vec3 angles, mat4 dest);
  CGLM_INLINE void glm_euler_zxy(vec3 angles, mat4 dest);
  CGLM_INLINE void glm_euler_xzy(vec3 angles, mat4 dest);
  CGLM_INLINE void glm_euler_yzx(vec3 angles, mat4 dest);
  CGLM_INLINE void glm_euler_yxz(vec3 angles, mat4 dest);
  CGLM_INLINE void glm_euler_by_order(vec3         angles,
  glm_euler_seq ord,
  mat4         dest);
  CGLM_INLINE void glm_euler_xyz_quat(vec3 angles, versor dest);
  CGLM_INLINE void glm_euler_xzy_quat(vec3 angles, versor dest);
  CGLM_INLINE void glm_euler_yxz_quat(vec3 angles, versor dest);
  CGLM_INLINE void glm_euler_yzx_quat(vec3 angles, versor dest);
  CGLM_INLINE void glm_euler_zxy_quat(vec3 angles, versor dest);
  CGLM_INLINE void glm_euler_zyx_quat(vec3 angles, versor dest);

  </details>

  **Implementation in header:** [euler.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-88) · [LMX adapter: math.lm2:10143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10143)

  Source: [euler.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-16) · [LMX adapter: math.lm2:10143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10143) · [euler.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-88) · [LMX adapter: math.lm2:10143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10143)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2367eaea45e994ce).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_xyz`](../../docs/core_catalog/bindings/math.lm2#L21345)

  build rotation matrix from euler angles

  **Call shape [`glm_euler_xyz`](../../docs/core_catalog/bindings/math.lm2#L21345):**

  ```lm2
  math\linear\cglm\euler_xyz(input_angles input_dest)
  ```

  **Implementation in header:** [euler.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-138) · [LMX adapter: math.lm2:21331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21331)

  Source: [euler.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-130) · [LMX adapter: math.lm2:21331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21331) · [euler.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-138) · [LMX adapter: math.lm2:21331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21331)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cd73a15c2f8d075c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_xzy`](../../docs/core_catalog/bindings/math.lm2#L21352)

  build rotation matrix from euler angles

  **Call shape [`glm_euler_xzy`](../../docs/core_catalog/bindings/math.lm2#L21352):**

  ```lm2
  math\linear\cglm\euler_xzy(input_angles input_dest)
  ```

  **Implementation in header:** [euler.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-188) · [LMX adapter: math.lm2:21331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21331)

  Source: [euler.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-180) · [LMX adapter: math.lm2:21331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21331) · [euler.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-188) · [LMX adapter: math.lm2:21331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21331)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3151f28edabae23f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_yxz`](../../docs/core_catalog/bindings/math.lm2#L21359)

  build rotation matrix from euler angles

  **Call shape [`glm_euler_yxz`](../../docs/core_catalog/bindings/math.lm2#L21359):**

  ```lm2
  math\linear\cglm\euler_yxz(input_angles input_dest)
  ```

  **Implementation in header:** [euler.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-227) · [LMX adapter: math.lm2:21331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21331)

  Source: [euler.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-219) · [LMX adapter: math.lm2:21331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21331) · [euler.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-227) · [LMX adapter: math.lm2:21331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21331)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d61e19178f28b2ac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_yzx`](../../docs/core_catalog/bindings/math.lm2#L21366)

  build rotation matrix from euler angles

  **Call shape [`glm_euler_yzx`](../../docs/core_catalog/bindings/math.lm2#L21366):**

  ```lm2
  math\linear\cglm\euler_yzx(input_angles input_dest)
  ```

  **Implementation in header:** [euler.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-266) · [LMX adapter: math.lm2:21331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21331)

  Source: [euler.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-258) · [LMX adapter: math.lm2:21331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21331) · [euler.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-266) · [LMX adapter: math.lm2:21331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21331)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f12ffc562ae2e325).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_zxy`](../../docs/core_catalog/bindings/math.lm2#L21373)

  build rotation matrix from euler angles

  **Call shape [`glm_euler_zxy`](../../docs/core_catalog/bindings/math.lm2#L21373):**

  ```lm2
  math\linear\cglm\euler_zxy(input_angles input_dest)
  ```

  **Implementation in header:** [euler.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-305) · [LMX adapter: math.lm2:21331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21331)

  Source: [euler.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-297) · [LMX adapter: math.lm2:21331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21331) · [euler.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-305) · [LMX adapter: math.lm2:21331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21331)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_134aadb293e1d4c4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_zyx`](../../docs/core_catalog/bindings/math.lm2#L21380)

  build rotation matrix from euler angles

  **Call shape [`glm_euler_zyx`](../../docs/core_catalog/bindings/math.lm2#L21380):**

  ```lm2
  math\linear\cglm\euler_zyx(input_angles input_dest)
  ```

  **Implementation in header:** [euler.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-343) · [LMX adapter: math.lm2:21331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21331)

  Source: [euler.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-335) · [LMX adapter: math.lm2:21331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21331) · [euler.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-343) · [LMX adapter: math.lm2:21331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21331)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3d5f2c6009e708c3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\rotate`](../../docs/core_catalog/bindings/math.lm2#L18065)

  rotate existing transform matrix around given axis by angle at ORIGIN (0,0,0)

  **Call shape [`glm_rotate`](../../docs/core_catalog/bindings/math.lm2#L18065):**

  ```lm2
  math\linear\cglm\rotate(input_m input_angle input_axis)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  **❗️IMPORTANT ❗️**

  If you need to rotate object around itself e.g. center of object or at
  some point [of object] then `glm_rotate_at()` would be better choice to do so.

  Even if object's model transform is identity, rotation may not be around
  center of object if object does not lay out at ORIGIN perfectly.

  Using `glm_rotate_at()` with center of bounding shape ( AABB, Sphere ... )
  would be an easy option to rotate around object if object is not at origin.

  One another option to rotate around itself at any point is `glm_spin()`
  which is perfect if only rotating around model position is desired e.g. not
  specific point on model for instance center of geometry or center of mass,
  again if geometry is not perfectly centered at origin at identity transform,
  rotation may not be around geometry.

  </details>

  **Implementation in header:** [affine-pre.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-236) · [LMX adapter: math.lm2:18021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18021)

  Source: [affine-pre.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-209) · [LMX adapter: math.lm2:18021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18021) · [affine-pre.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-236) · [LMX adapter: math.lm2:18021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18021)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_674e797456f0faf7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\rotate2d`](../../docs/core_catalog/bindings/math.lm2#L16329)

  rotate existing 2d transform matrix around Z axis by angle and store result in same matrix

  **Call shape [`glm_rotate2d`](../../docs/core_catalog/bindings/math.lm2#L16329):**

  ```lm2
  math\linear\cglm\rotate2d(input_m input_angle)
  ```

  **Implementation in header:** [affine2d.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-218) · [LMX adapter: math.lm2:16310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16310)

  Source: [affine2d.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-209) · [LMX adapter: math.lm2:16310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16310) · [affine2d.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-218) · [LMX adapter: math.lm2:16310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16310)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f9961a304b5c67f7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\rotate2d_make`](../../docs/core_catalog/bindings/math.lm2#L16336)

  creates NEW rotation matrix by angle around Z axis

  **Call shape [`glm_rotate2d_make`](../../docs/core_catalog/bindings/math.lm2#L16336):**

  ```lm2
  math\linear\cglm\rotate2d_make(input_m input_angle)
  ```

  **Implementation in header:** [affine2d.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-190) · [LMX adapter: math.lm2:16310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16310)

  Source: [affine2d.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-182) · [LMX adapter: math.lm2:16310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16310) · [affine2d.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-190) · [LMX adapter: math.lm2:16310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16310)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3010c38543d4eac7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\rotate2d_to`](../../docs/core_catalog/bindings/math.lm2#L16453)

  rotate existing 2d transform matrix around Z axis by angle and store result in dest

  **Call shape [`glm_rotate2d_to`](../../docs/core_catalog/bindings/math.lm2#L16453):**

  ```lm2
  math\linear\cglm\rotate2d_to(input_m input_angle input_dest)
  ```

  **Implementation in header:** [affine2d.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-246) · [LMX adapter: math.lm2:16437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16437)

  Source: [affine2d.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-236) · [LMX adapter: math.lm2:16437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16437) · [affine2d.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-246) · [LMX adapter: math.lm2:16437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16437)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ca370cce394b41f2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\rotate_at`](../../docs/core_catalog/bindings/math.lm2#L18456)

  rotate existing transform around given axis by angle at given pivot point (rotation center)

  **Call shape [`glm_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L18456):**

  ```lm2
  math\linear\cglm\rotate_at(input_m input_pivot input_angle input_axis)
  ```

  **Implementation in header:** [affine-pre.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-253) · [LMX adapter: math.lm2:18421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18421)

  Source: [affine-pre.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-242) · [LMX adapter: math.lm2:18421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18421) · [affine-pre.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-253) · [LMX adapter: math.lm2:18421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18421)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_260c78ee7f12c095).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L18465)

  creates NEW rotation matrix by angle and axis at given point

  **Call shape [`glm_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L18465):**

  ```lm2
  math\linear\cglm\rotate_atm(input_m input_pivot input_angle input_axis)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this creates rotation matrix, it assumes you don't have a matrix

  this should work faster than glm_rotate_at because it reduces
  one glm_translate.

  </details>

  **Implementation in header:** [affine-pre.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-278) · [LMX adapter: math.lm2:18421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18421)

  Source: [affine-pre.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-263) · [LMX adapter: math.lm2:18421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18421) · [affine-pre.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-278) · [LMX adapter: math.lm2:18421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18421)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_994e77361ae3db02).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\rotate_make`](../../docs/core_catalog/bindings/math.lm2#L18073)

  creates NEW rotation matrix by angle and axis

  **Call shape [`glm_rotate_make`](../../docs/core_catalog/bindings/math.lm2#L18073):**

  ```lm2
  math\linear\cglm\rotate_make(input_m input_angle input_axis)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  axis will be normalized so you don't need to normalize it

  </details>

  **Implementation in header:** [affine.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=en#line-128) · [LMX adapter: math.lm2:18021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18021)

  Source: [affine.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=en#line-117) · [LMX adapter: math.lm2:18021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18021) · [affine.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=en#line-128) · [LMX adapter: math.lm2:18021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18021)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b1ec7a8aa41339ef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\rotate_x`](../../docs/core_catalog/bindings/math.lm2#L17435)

  rotate existing transform matrix around X axis by angle and store result in dest

  **Call shape [`glm_rotate_x`](../../docs/core_catalog/bindings/math.lm2#L17435):**

  ```lm2
  math\linear\cglm\rotate_x(input_m input_angle input_dest)
  ```

  **Implementation in header:** [affine-pre.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-144) · [LMX adapter: math.lm2:17405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17405)

  Source: [affine-pre.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-134) · [LMX adapter: math.lm2:17405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17405) · [affine-pre.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-144) · [LMX adapter: math.lm2:17405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17405)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8e8c1251aace1671).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\rotate_y`](../../docs/core_catalog/bindings/math.lm2#L17443)

  rotate existing transform matrix around Y axis by angle and store result in dest

  **Call shape [`glm_rotate_y`](../../docs/core_catalog/bindings/math.lm2#L17443):**

  ```lm2
  math\linear\cglm\rotate_y(input_m input_angle input_dest)
  ```

  **Implementation in header:** [affine-pre.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-169) · [LMX adapter: math.lm2:17405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17405)

  Source: [affine-pre.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-159) · [LMX adapter: math.lm2:17405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17405) · [affine-pre.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-169) · [LMX adapter: math.lm2:17405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17405)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_45dfe06757905527).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\rotate_z`](../../docs/core_catalog/bindings/math.lm2#L17451)

  rotate existing transform matrix around Z axis by angle and store result in dest

  **Call shape [`glm_rotate_z`](../../docs/core_catalog/bindings/math.lm2#L17451):**

  ```lm2
  math\linear\cglm\rotate_z(input_m input_angle input_dest)
  ```

  **Implementation in header:** [affine-pre.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-194) · [LMX adapter: math.lm2:17405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17405)

  Source: [affine-pre.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-184) · [LMX adapter: math.lm2:17405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17405) · [affine-pre.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-194) · [LMX adapter: math.lm2:17405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17405)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4b7f12150a81bf3d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\rotated`](../../docs/core_catalog/bindings/math.lm2#L18081)

  rotate existing transform matrix around given axis by angle

  **Call shape [`glm_rotated`](../../docs/core_catalog/bindings/math.lm2#L18081):**

  ```lm2
  math\linear\cglm\rotated(input_m input_angle input_axis)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this is POST transform, applies to existing transform as last transform

  </details>

  **Implementation in header:** [affine-post.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=en#line-201) · [LMX adapter: math.lm2:18021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18021)

  Source: [affine-post.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=en#line-190) · [LMX adapter: math.lm2:18021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18021) · [affine-post.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=en#line-201) · [LMX adapter: math.lm2:18021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18021)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_848fc83c8915ade9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\rotated2d`](../../docs/core_catalog/bindings/math.lm2#L16343)

  rotate existing transform matrix by angle

  **Call shape [`glm_rotated2d`](../../docs/core_catalog/bindings/math.lm2#L16343):**

  ```lm2
  math\linear\cglm\rotated2d(input_m input_angle)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this is POST transform, applies to existing transform as last transform

  </details>

  **Implementation in header:** [affine2d-post.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=en#line-76) · [LMX adapter: math.lm2:16310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16310)

  Source: [affine2d-post.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=en#line-66) · [LMX adapter: math.lm2:16310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16310) · [affine2d-post.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=en#line-76) · [LMX adapter: math.lm2:16310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16310)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_604e23129874b13a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\rotated_at`](../../docs/core_catalog/bindings/math.lm2#L18474)

  rotate existing transform around given axis by angle at given pivot point (rotation center)

  **Call shape [`glm_rotated_at`](../../docs/core_catalog/bindings/math.lm2#L18474):**

  ```lm2
  math\linear\cglm\rotated_at(input_m input_pivot input_angle input_axis)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this is POST transform, applies to existing transform as last transform

  </details>

  **Implementation in header:** [affine-post.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=en#line-220) · [LMX adapter: math.lm2:18421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18421)

  Source: [affine-post.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=en#line-207) · [LMX adapter: math.lm2:18421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18421) · [affine-post.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=en#line-220) · [LMX adapter: math.lm2:18421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18421)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c8cd8e0db8076921).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\rotated_x`](../../docs/core_catalog/bindings/math.lm2#L17459)

  rotate existing transform matrix around X axis by angle and store result in dest

  **Call shape [`glm_rotated_x`](../../docs/core_catalog/bindings/math.lm2#L17459):**

  ```lm2
  math\linear\cglm\rotated_x(input_m input_angle input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this is POST transform, applies to existing transform as last transform

  </details>

  **Implementation in header:** [affine-post.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=en#line-121) · [LMX adapter: math.lm2:17405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17405)

  Source: [affine-post.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=en#line-109) · [LMX adapter: math.lm2:17405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17405) · [affine-post.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=en#line-121) · [LMX adapter: math.lm2:17405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17405)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ced4a3765ba1660c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\rotated_y`](../../docs/core_catalog/bindings/math.lm2#L17467)

  rotate existing transform matrix around Y axis by angle and store result in dest

  **Call shape [`glm_rotated_y`](../../docs/core_catalog/bindings/math.lm2#L17467):**

  ```lm2
  math\linear\cglm\rotated_y(input_m input_angle input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this is POST transform, applies to existing transform as last transform

  </details>

  **Implementation in header:** [affine-post.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=en#line-148) · [LMX adapter: math.lm2:17405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17405)

  Source: [affine-post.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=en#line-136) · [LMX adapter: math.lm2:17405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17405) · [affine-post.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=en#line-148) · [LMX adapter: math.lm2:17405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17405)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4c082ad52be71356).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\rotated_z`](../../docs/core_catalog/bindings/math.lm2#L17475)

  rotate existing transform matrix around Z axis by angle and store result in dest

  **Call shape [`glm_rotated_z`](../../docs/core_catalog/bindings/math.lm2#L17475):**

  ```lm2
  math\linear\cglm\rotated_z(input_m input_angle input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this is POST transform, applies to existing transform as last transform

  </details>

  **Implementation in header:** [affine-post.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=en#line-175) · [LMX adapter: math.lm2:17405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17405)

  Source: [affine-post.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=en#line-163) · [LMX adapter: math.lm2:17405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17405) · [affine-post.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=en#line-175) · [LMX adapter: math.lm2:17405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17405)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e7c3f3854b4b6eec).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\spin`](../../docs/core_catalog/bindings/math.lm2#L18089)

  rotate existing transform matrix around given axis by angle around self (doesn't affected by position)

  **Call shape [`glm_spin`](../../docs/core_catalog/bindings/math.lm2#L18089):**

  ```lm2
  math\linear\cglm\spin(input_m input_angle input_axis)
  ```

  **Implementation in header:** [affine-pre.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-298) · [LMX adapter: math.lm2:18021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18021)

  Source: [affine-pre.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-288) · [LMX adapter: math.lm2:18021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18021) · [affine-pre.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-298) · [LMX adapter: math.lm2:18021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18021)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f188d36ef0d6a7e4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\spinned`](../../docs/core_catalog/bindings/math.lm2#L18097)

  rotate existing transform matrix around given axis by angle around self (doesn't affected by position)

  **Call shape [`glm_spinned`](../../docs/core_catalog/bindings/math.lm2#L18097):**

  ```lm2
  math\linear\cglm\spinned(input_m input_angle input_axis)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this is POST transform, applies to existing transform as last transform

  </details>

  **Implementation in header:** [affine-post.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=en#line-241) · [LMX adapter: math.lm2:18021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18021)

  Source: [affine-post.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=en#line-230) · [LMX adapter: math.lm2:18021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18021) · [affine-post.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=en#line-241) · [LMX adapter: math.lm2:18021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18021)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_79f97dce923f2325).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_euler`](../../docs/core_catalog/bindings/math.lm2#L21386)

  **Call shape [`glmc_euler`](../../docs/core_catalog/bindings/math.lm2#L21386):**

  ```lm2
  math\linear\cglm\glmc_euler(input_angles input_dest)
  ```

  **C implementation:** [euler.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-19)

  Source: [euler.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=en#line-22) · [LMX adapter: math.lm2:21331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21331) · [euler.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_24490ebfaa3b79b8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_euler_angles`](../../docs/core_catalog/bindings/math.lm2#L18329)

  **Call shape [`glmc_euler_angles`](../../docs/core_catalog/bindings/math.lm2#L18329):**

  ```lm2
  math\linear\cglm\glmc_euler_angles(input_m input_dest)
  ```

  **C implementation:** [euler.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-13)

  Source: [euler.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=en#line-18) · [LMX adapter: math.lm2:18316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18316) · [euler.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7bb82a22e4078e6d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_euler_by_order`](../../docs/core_catalog/bindings/math.lm2#L21269)

  **Call shape [`glmc_euler_by_order`](../../docs/core_catalog/bindings/math.lm2#L21269):**

  ```lm2
  math\linear\cglm\glmc_euler_by_order(input_angles input_axis input_dest)
  ```

  **C implementation:** [euler.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-61)

  Source: [euler.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=en#line-50) · [LMX adapter: math.lm2:21261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21261) · [euler.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-61)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_13687b33e6dd1e01).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_euler_xyz`](../../docs/core_catalog/bindings/math.lm2#L21392)

  **Call shape [`glmc_euler_xyz`](../../docs/core_catalog/bindings/math.lm2#L21392):**

  ```lm2
  math\linear\cglm\glmc_euler_xyz(input_angles input_dest)
  ```

  **C implementation:** [euler.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-25)

  Source: [euler.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=en#line-26) · [LMX adapter: math.lm2:21331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21331) · [euler.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3b94690fd3109323).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_euler_xzy`](../../docs/core_catalog/bindings/math.lm2#L21398)

  **Call shape [`glmc_euler_xzy`](../../docs/core_catalog/bindings/math.lm2#L21398):**

  ```lm2
  math\linear\cglm\glmc_euler_xzy(input_angles input_dest)
  ```

  **C implementation:** [euler.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-43)

  Source: [euler.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=en#line-38) · [LMX adapter: math.lm2:21331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21331) · [euler.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7cf29b3cc93f5966).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_euler_yxz`](../../docs/core_catalog/bindings/math.lm2#L21404)

  **Call shape [`glmc_euler_yxz`](../../docs/core_catalog/bindings/math.lm2#L21404):**

  ```lm2
  math\linear\cglm\glmc_euler_yxz(input_angles input_dest)
  ```

  **C implementation:** [euler.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-55)

  Source: [euler.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=en#line-46) · [LMX adapter: math.lm2:21331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21331) · [euler.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-55)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_089e817ecfbdadfd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_euler_yzx`](../../docs/core_catalog/bindings/math.lm2#L21410)

  **Call shape [`glmc_euler_yzx`](../../docs/core_catalog/bindings/math.lm2#L21410):**

  ```lm2
  math\linear\cglm\glmc_euler_yzx(input_angles input_dest)
  ```

  **C implementation:** [euler.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-49)

  Source: [euler.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=en#line-42) · [LMX adapter: math.lm2:21331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21331) · [euler.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7e5c23f59835ffd5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_euler_zxy`](../../docs/core_catalog/bindings/math.lm2#L21416)

  **Call shape [`glmc_euler_zxy`](../../docs/core_catalog/bindings/math.lm2#L21416):**

  ```lm2
  math\linear\cglm\glmc_euler_zxy(input_angles input_dest)
  ```

  **C implementation:** [euler.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-37)

  Source: [euler.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=en#line-34) · [LMX adapter: math.lm2:21331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21331) · [euler.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c9743ec23174a74f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_euler_zyx`](../../docs/core_catalog/bindings/math.lm2#L21422)

  **Call shape [`glmc_euler_zyx`](../../docs/core_catalog/bindings/math.lm2#L21422):**

  ```lm2
  math\linear\cglm\glmc_euler_zyx(input_angles input_dest)
  ```

  **C implementation:** [euler.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-31)

  Source: [euler.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=en#line-30) · [LMX adapter: math.lm2:21331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21331) · [euler.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_687f287b1d6a5af8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_rotate`](../../docs/core_catalog/bindings/math.lm2#L18029)

  **Call shape [`glmc_rotate`](../../docs/core_catalog/bindings/math.lm2#L18029):**

  ```lm2
  math\linear\cglm\glmc_rotate(input_m input_angle input_axis)
  ```

  **C implementation:** [affine.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-97)

  Source: [affine.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=en#line-74) · [LMX adapter: math.lm2:18021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18021) · [affine.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-97)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_504c959727116bc2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_rotate2d`](../../docs/core_catalog/bindings/math.lm2#L16316)

  **Call shape [`glmc_rotate2d`](../../docs/core_catalog/bindings/math.lm2#L16316):**

  ```lm2
  math\linear\cglm\glmc_rotate2d(input_m input_angle)
  ```

  **C implementation:** [affine2d.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=en#line-73)

  Source: [affine2d.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine2d.h&lang=en#line-58) · [LMX adapter: math.lm2:16310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16310) · [affine2d.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=en#line-73)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b7fde0eb18d3f0bd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_rotate2d_make`](../../docs/core_catalog/bindings/math.lm2#L16322)

  **Call shape [`glmc_rotate2d_make`](../../docs/core_catalog/bindings/math.lm2#L16322):**

  ```lm2
  math\linear\cglm\glmc_rotate2d_make(input_m input_angle)
  ```

  **C implementation:** [affine2d.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=en#line-67)

  Source: [affine2d.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine2d.h&lang=en#line-54) · [LMX adapter: math.lm2:16310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16310) · [affine2d.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=en#line-67)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9c8bcac42bcc748a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_rotate2d_to`](../../docs/core_catalog/bindings/math.lm2#L16445)

  **Call shape [`glmc_rotate2d_to`](../../docs/core_catalog/bindings/math.lm2#L16445):**

  ```lm2
  math\linear\cglm\glmc_rotate2d_to(input_m input_angle input_dest)
  ```

  **C implementation:** [affine2d.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=en#line-79)

  Source: [affine2d.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine2d.h&lang=en#line-62) · [LMX adapter: math.lm2:16437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16437) · [affine2d.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=en#line-79)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d229b74c5f2ac8a3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L18431)

  **Call shape [`glmc_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L18431):**

  ```lm2
  math\linear\cglm\glmc_rotate_at(input_m input_pivot input_angle input_axis)
  ```

  **C implementation:** [affine.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-103)

  Source: [affine.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=en#line-78) · [LMX adapter: math.lm2:18421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18421) · [affine.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-103)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_808010da50ff98e3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L18439)

  **Call shape [`glmc_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L18439):**

  ```lm2
  math\linear\cglm\glmc_rotate_atm(input_m input_pivot input_angle input_axis)
  ```

  **C implementation:** [affine.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-109)

  Source: [affine.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=en#line-82) · [LMX adapter: math.lm2:18421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18421) · [affine.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-109)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6e9a2e88d2151de5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_rotate_make`](../../docs/core_catalog/bindings/math.lm2#L18036)

  **Call shape [`glmc_rotate_make`](../../docs/core_catalog/bindings/math.lm2#L18036):**

  ```lm2
  math\linear\cglm\glmc_rotate_make(input_m input_angle input_axis)
  ```

  **C implementation:** [affine.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-91)

  Source: [affine.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=en#line-70) · [LMX adapter: math.lm2:18021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18021) · [affine.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-91)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1963a26a41ea9ba4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_rotate_x`](../../docs/core_catalog/bindings/math.lm2#L17487)

  **Call shape [`glmc_rotate_x`](../../docs/core_catalog/bindings/math.lm2#L17487):**

  ```lm2
  math\linear\cglm\glmc_rotate_x(input_m input_rad input_dest)
  ```

  **C implementation:** [affine.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-73)

  Source: [affine.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=en#line-58) · [LMX adapter: math.lm2:17479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17479) · [affine.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-73)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f3e1eb07abd48f16).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_rotate_y`](../../docs/core_catalog/bindings/math.lm2#L17494)

  **Call shape [`glmc_rotate_y`](../../docs/core_catalog/bindings/math.lm2#L17494):**

  ```lm2
  math\linear\cglm\glmc_rotate_y(input_m input_rad input_dest)
  ```

  **C implementation:** [affine.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-79)

  Source: [affine.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=en#line-62) · [LMX adapter: math.lm2:17479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17479) · [affine.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-79)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0c57e5bc4feafa26).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_rotate_z`](../../docs/core_catalog/bindings/math.lm2#L17501)

  **Call shape [`glmc_rotate_z`](../../docs/core_catalog/bindings/math.lm2#L17501):**

  ```lm2
  math\linear\cglm\glmc_rotate_z(input_m input_rad input_dest)
  ```

  **C implementation:** [affine.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-85)

  Source: [affine.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=en#line-66) · [LMX adapter: math.lm2:17479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17479) · [affine.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-85)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_448f311b0c170f38).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_rotated`](../../docs/core_catalog/bindings/math.lm2#L18043)

  **Call shape [`glmc_rotated`](../../docs/core_catalog/bindings/math.lm2#L18043):**

  ```lm2
  math\linear\cglm\glmc_rotated(input_m input_angle input_axis)
  ```

  **C implementation:** [affine.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-187)

  Source: [affine.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=en#line-140) · [LMX adapter: math.lm2:18021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18021) · [affine.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-187)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2d7ee7b4be4a50c5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_rotated_at`](../../docs/core_catalog/bindings/math.lm2#L18447)

  **Call shape [`glmc_rotated_at`](../../docs/core_catalog/bindings/math.lm2#L18447):**

  ```lm2
  math\linear\cglm\glmc_rotated_at(input_m input_pivot input_angle input_axis)
  ```

  **C implementation:** [affine.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-193)

  Source: [affine.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=en#line-144) · [LMX adapter: math.lm2:18421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18421) · [affine.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-193)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2c7bc5e0d695c0cb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_rotated_x`](../../docs/core_catalog/bindings/math.lm2#L17413)

  **Call shape [`glmc_rotated_x`](../../docs/core_catalog/bindings/math.lm2#L17413):**

  ```lm2
  math\linear\cglm\glmc_rotated_x(input_m input_angle input_dest)
  ```

  **C implementation:** [affine.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-169)

  Source: [affine.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=en#line-128) · [LMX adapter: math.lm2:17405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17405) · [affine.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-169)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e7f55c5a33a8f718).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_rotated_y`](../../docs/core_catalog/bindings/math.lm2#L17420)

  **Call shape [`glmc_rotated_y`](../../docs/core_catalog/bindings/math.lm2#L17420):**

  ```lm2
  math\linear\cglm\glmc_rotated_y(input_m input_angle input_dest)
  ```

  **C implementation:** [affine.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-175)

  Source: [affine.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=en#line-132) · [LMX adapter: math.lm2:17405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17405) · [affine.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-175)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1131a1cd357db59a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_rotated_z`](../../docs/core_catalog/bindings/math.lm2#L17427)

  **Call shape [`glmc_rotated_z`](../../docs/core_catalog/bindings/math.lm2#L17427):**

  ```lm2
  math\linear\cglm\glmc_rotated_z(input_m input_angle input_dest)
  ```

  **C implementation:** [affine.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-181)

  Source: [affine.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=en#line-136) · [LMX adapter: math.lm2:17405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17405) · [affine.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-181)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_faa3770f45edd9cc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_spin`](../../docs/core_catalog/bindings/math.lm2#L18050)

  **Call shape [`glmc_spin`](../../docs/core_catalog/bindings/math.lm2#L18050):**

  ```lm2
  math\linear\cglm\glmc_spin(input_m input_angle input_axis)
  ```

  **C implementation:** [affine.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-115)

  Source: [affine.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=en#line-86) · [LMX adapter: math.lm2:18021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18021) · [affine.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-115)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_53088fc0066ffbd7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_spinned`](../../docs/core_catalog/bindings/math.lm2#L18057)

  **Call shape [`glmc_spinned`](../../docs/core_catalog/bindings/math.lm2#L18057):**

  ```lm2
  math\linear\cglm\glmc_spinned(input_m input_angle input_axis)
  ```

  **C implementation:** [affine.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-199)

  Source: [affine.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=en#line-148) · [LMX adapter: math.lm2:18021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18021) · [affine.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-199)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_00ba0b6d639fe725).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_angles`](../../docs/core_catalog/bindings/math.lm2#L13122)

  extract euler angles (in radians) using xyz order

  **Result:** angles vector [x, y, z]

  **Call shape [`glms_euler_angles`](../../docs/core_catalog/bindings/math.lm2#L13122):**

  ```lm2
  math\linear\cglm\glms_euler_angles(input_m)
  ```

  **Implementation in header:** [euler.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-52) · [LMX adapter: math.lm2:13108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13108)

  Source: [euler.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-44) · [LMX adapter: math.lm2:13108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13108) · [euler.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-52) · [LMX adapter: math.lm2:13108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13108)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_03bd77ff589b850d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_by_order`](../../docs/core_catalog/bindings/math.lm2#L22764)

  build rotation matrix from euler angles

  **Result:** rotation matrix

  **Call shape [`glms_euler_by_order`](../../docs/core_catalog/bindings/math.lm2#L22764):**

  ```lm2
  math\linear\cglm\glms_euler_by_order(input_angles input_ord)
  ```

  **Implementation in header:** [euler.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-152) · [LMX adapter: math.lm2:22755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22755)

  Source: [euler.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-143) · [LMX adapter: math.lm2:22755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22755) · [euler.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-152) · [LMX adapter: math.lm2:22755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22755)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f1e22124add70ee9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_xyz`](../../docs/core_catalog/bindings/math.lm2#L27230)

  build rotation matrix from euler angles

  **Result:** rotation matrix

  **Call shape [`glms_euler_xyz`](../../docs/core_catalog/bindings/math.lm2#L27230):**

  ```lm2
  math\linear\cglm\glms_euler_xyz(input_angles)
  ```

  <a id="worked-capi_8aa101906f5ff035"></a>
  **LMX example · `glms_euler_xyz`**

  Collect the inputs of `glms_euler_xyz` in one method description.

  ```lm2
  ReadGlmsEulerXyz:
      math\linear\cglm\vec3s: angles
      return: math\linear\cglm\mat4s
      run:
          return: math\linear\cglm\glms_euler_xyz(angles)
  ```

  Calling `run` yields a `mat4s` value that another method of the same input type can receive.

  **Implementation in header:** [euler.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-66) · [LMX adapter: math.lm2:27223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27223)

  Source: [euler.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-58) · [LMX adapter: math.lm2:27223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27223) · [euler.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-66) · [LMX adapter: math.lm2:27223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27223)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8aa101906f5ff035).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_xzy`](../../docs/core_catalog/bindings/math.lm2#L27237)

  build rotation matrix from euler angles

  **Result:** rotation matrix

  **Call shape [`glms_euler_xzy`](../../docs/core_catalog/bindings/math.lm2#L27237):**

  ```lm2
  math\linear\cglm\glms_euler_xzy(input_angles)
  ```

  **Implementation in header:** [euler.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-80) · [LMX adapter: math.lm2:27223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27223)

  Source: [euler.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-72) · [LMX adapter: math.lm2:27223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27223) · [euler.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-80) · [LMX adapter: math.lm2:27223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27223)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_487f4d552ff46034).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_yxz`](../../docs/core_catalog/bindings/math.lm2#L27244)

  build rotation matrix from euler angles

  **Result:** rotation matrix

  **Call shape [`glms_euler_yxz`](../../docs/core_catalog/bindings/math.lm2#L27244):**

  ```lm2
  math\linear\cglm\glms_euler_yxz(input_angles)
  ```

  **Implementation in header:** [euler.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-95) · [LMX adapter: math.lm2:27223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27223)

  Source: [euler.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-87) · [LMX adapter: math.lm2:27223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27223) · [euler.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-95) · [LMX adapter: math.lm2:27223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27223)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_404231bc66f827bc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_yzx`](../../docs/core_catalog/bindings/math.lm2#L27251)

  build rotation matrix from euler angles

  **Result:** rotation matrix

  **Call shape [`glms_euler_yzx`](../../docs/core_catalog/bindings/math.lm2#L27251):**

  ```lm2
  math\linear\cglm\glms_euler_yzx(input_angles)
  ```

  **Implementation in header:** [euler.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-109) · [LMX adapter: math.lm2:27223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27223)

  Source: [euler.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-101) · [LMX adapter: math.lm2:27223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27223) · [euler.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-109) · [LMX adapter: math.lm2:27223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27223)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2f5e3d9d504a6c62).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_zxy`](../../docs/core_catalog/bindings/math.lm2#L27258)

  build rotation matrix from euler angles

  **Result:** rotation matrix

  **Call shape [`glms_euler_zxy`](../../docs/core_catalog/bindings/math.lm2#L27258):**

  ```lm2
  math\linear\cglm\glms_euler_zxy(input_angles)
  ```

  **Implementation in header:** [euler.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-123) · [LMX adapter: math.lm2:27223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27223)

  Source: [euler.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-115) · [LMX adapter: math.lm2:27223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27223) · [euler.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-123) · [LMX adapter: math.lm2:27223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27223)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1d25f7221f4843e6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_zyx`](../../docs/core_catalog/bindings/math.lm2#L27265)

  build rotation matrix from euler angles

  **Result:** rotation matrix

  **Call shape [`glms_euler_zyx`](../../docs/core_catalog/bindings/math.lm2#L27265):**

  ```lm2
  math\linear\cglm\glms_euler_zyx(input_angles)
  ```

  **Implementation in header:** [euler.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-137) · [LMX adapter: math.lm2:27223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27223)

  Source: [euler.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-129) · [LMX adapter: math.lm2:27223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27223) · [euler.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-137) · [LMX adapter: math.lm2:27223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27223)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4dca3d499e2d8e29).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_rotate`](../../docs/core_catalog/bindings/math.lm2#L19376)

  rotate existing transform matrix around given axis by angle

  **Result:** affine transform

  **Call shape [`glms_rotate`](../../docs/core_catalog/bindings/math.lm2#L19376):**

  ```lm2
  math\linear\cglm\glms_rotate(input_m input_angle input_axis)
  ```

  **Implementation in header:** [affine-pre.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=en#line-147) · [LMX adapter: math.lm2:19365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19365)

  Source: [affine-pre.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=en#line-137) · [LMX adapter: math.lm2:19365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19365) · [affine-pre.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=en#line-147) · [LMX adapter: math.lm2:19365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19365)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_79c1de3a9c9c3825).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_rotate2d`](../../docs/core_catalog/bindings/math.lm2#L16713)

  rotate existing 2d transform matrix around given axis by angle

  **Result:** affine transform

  **Call shape [`glms_rotate2d`](../../docs/core_catalog/bindings/math.lm2#L16713):**

  ```lm2
  math\linear\cglm\glms_rotate2d(input_m input_angle)
  ```

  **Implementation in header:** [affine2d.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=en#line-158) · [LMX adapter: math.lm2:16704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16704)

  Source: [affine2d.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=en#line-149) · [LMX adapter: math.lm2:16704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16704) · [affine2d.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=en#line-158) · [LMX adapter: math.lm2:16704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16704)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1761efb7885599e9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_rotate2d_make`](../../docs/core_catalog/bindings/math.lm2#L9094)

  creates NEW 2d rotation matrix by angle and axis

  **Result:** affine transform

  **Call shape [`glms_rotate2d_make`](../../docs/core_catalog/bindings/math.lm2#L9094):**

  ```lm2
  math\linear\cglm\glms_rotate2d_make(input_angle)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  axis will be normalized so you don't need to normalize it

  </details>

  **Implementation in header:** [affine2d.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=en#line-143) · [LMX adapter: math.lm2:9087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9087)

  Source: [affine2d.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=en#line-133) · [LMX adapter: math.lm2:9087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9087) · [affine2d.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=en#line-143) · [LMX adapter: math.lm2:9087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9087)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3acabfab1c23df1f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_rotate2d_to`](../../docs/core_catalog/bindings/math.lm2#L16721)

  rotate existing 2d transform matrix around given axis by angle

  **Result:** affine transform

  **Call shape [`glms_rotate2d_to`](../../docs/core_catalog/bindings/math.lm2#L16721):**

  ```lm2
  math\linear\cglm\glms_rotate2d_to(input_m input_angle)
  ```

  **Implementation in header:** [affine2d.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=en#line-172) · [LMX adapter: math.lm2:16704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16704)

  Source: [affine2d.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=en#line-163) · [LMX adapter: math.lm2:16704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16704) · [affine2d.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=en#line-172) · [LMX adapter: math.lm2:16704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16704)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0d3c88112b76ab2d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L19547)

  rotate existing transform around given axis by angle at given pivot point (rotation center)

  **Result:** affine transform

  **Call shape [`glms_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L19547):**

  ```lm2
  math\linear\cglm\glms_rotate_at(input_m input_pivot input_angle input_axis)
  ```

  **Implementation in header:** [affine-pre.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=en#line-164) · [LMX adapter: math.lm2:19534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19534)

  Source: [affine-pre.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=en#line-152) · [LMX adapter: math.lm2:19534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19534) · [affine-pre.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=en#line-164) · [LMX adapter: math.lm2:19534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19534)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6d1bf53f7ceb2572).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L22734)

  creates NEW rotation matrix by angle and axis at given point

  **Result:** affine transform

  **Call shape [`glms_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L22734):**

  ```lm2
  math\linear\cglm\glms_rotate_atm(input_pivot input_angle input_axis)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this creates rotation matrix, it assumes you don't have a matrix

  this should work faster than glm_rotate_at because it reduces
  one glm_translate.

  </details>

  **Implementation in header:** [affine.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=en#line-135) · [LMX adapter: math.lm2:22723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22723)

  Source: [affine.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=en#line-120) · [LMX adapter: math.lm2:22723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22723) · [affine.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=en#line-135) · [LMX adapter: math.lm2:22723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22723)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8d03a608364ab0b2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_rotate_make`](../../docs/core_catalog/bindings/math.lm2#L14596)

  creates NEW rotation matrix by angle and axis

  **Result:** affine transform

  **Call shape [`glms_rotate_make`](../../docs/core_catalog/bindings/math.lm2#L14596):**

  ```lm2
  math\linear\cglm\glms_rotate_make(input_angle input_axis)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  axis will be normalized so you don't need to normalize it

  </details>

  **Implementation in header:** [affine.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=en#line-114) · [LMX adapter: math.lm2:14587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14587)

  Source: [affine.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=en#line-103) · [LMX adapter: math.lm2:14587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14587) · [affine.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=en#line-114) · [LMX adapter: math.lm2:14587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14587)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_abc30726c7edb673).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_rotate_x`](../../docs/core_catalog/bindings/math.lm2#L18757)

  rotate existing transform matrix around X axis by angle and store result in dest

  **Result:** rotated matrix

  **Call shape [`glms_rotate_x`](../../docs/core_catalog/bindings/math.lm2#L18757):**

  ```lm2
  math\linear\cglm\glms_rotate_x(input_m input_angle)
  ```

  **Implementation in header:** [affine-pre.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=en#line-99) · [LMX adapter: math.lm2:18748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18748)

  Source: [affine-pre.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=en#line-89) · [LMX adapter: math.lm2:18748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18748) · [affine-pre.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=en#line-99) · [LMX adapter: math.lm2:18748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18748)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_640cac6493bc0d69).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_rotate_y`](../../docs/core_catalog/bindings/math.lm2#L18765)

  rotate existing transform matrix around Y axis by angle and store result in dest

  **Result:** rotated matrix

  **Call shape [`glms_rotate_y`](../../docs/core_catalog/bindings/math.lm2#L18765):**

  ```lm2
  math\linear\cglm\glms_rotate_y(input_m input_angle)
  ```

  **Implementation in header:** [affine-pre.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=en#line-115) · [LMX adapter: math.lm2:18748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18748)

  Source: [affine-pre.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=en#line-105) · [LMX adapter: math.lm2:18748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18748) · [affine-pre.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=en#line-115) · [LMX adapter: math.lm2:18748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18748)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4ad2dadf2660013d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_rotate_z`](../../docs/core_catalog/bindings/math.lm2#L18773)

  rotate existing transform matrix around Z axis by angle and store result in dest

  **Result:** rotated matrix

  **Call shape [`glms_rotate_z`](../../docs/core_catalog/bindings/math.lm2#L18773):**

  ```lm2
  math\linear\cglm\glms_rotate_z(input_m input_angle)
  ```

  **Implementation in header:** [affine-pre.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=en#line-131) · [LMX adapter: math.lm2:18748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18748)

  Source: [affine-pre.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=en#line-121) · [LMX adapter: math.lm2:18748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18748) · [affine-pre.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=en#line-131) · [LMX adapter: math.lm2:18748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18748)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7dce83d7b211f764).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_rotated`](../../docs/core_catalog/bindings/math.lm2#L19385)

  rotate existing transform matrix around given axis by angle

  **Result:** affine transform

  **Call shape [`glms_rotated`](../../docs/core_catalog/bindings/math.lm2#L19385):**

  ```lm2
  math\linear\cglm\glms_rotated(input_m input_angle input_axis)
  ```

  **Implementation in header:** [affine-post.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=en#line-147) · [LMX adapter: math.lm2:19365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19365)

  Source: [affine-post.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=en#line-137) · [LMX adapter: math.lm2:19365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19365) · [affine-post.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=en#line-147) · [LMX adapter: math.lm2:19365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19365)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5f4738b9e1ffee8c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_rotated_at`](../../docs/core_catalog/bindings/math.lm2#L19557)

  rotate existing transform around given axis by angle at given pivot point (rotation center)

  **Result:** affine transform

  **Call shape [`glms_rotated_at`](../../docs/core_catalog/bindings/math.lm2#L19557):**

  ```lm2
  math\linear\cglm\glms_rotated_at(input_m input_pivot input_angle input_axis)
  ```

  **Implementation in header:** [affine-post.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=en#line-164) · [LMX adapter: math.lm2:19534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19534)

  Source: [affine-post.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=en#line-152) · [LMX adapter: math.lm2:19534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19534) · [affine-post.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=en#line-164) · [LMX adapter: math.lm2:19534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19534)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f78dacd289a42016).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_rotated_x`](../../docs/core_catalog/bindings/math.lm2#L18781)

  rotate existing transform matrix around X axis by angle and store result in dest

  **Result:** rotated matrix

  **Call shape [`glms_rotated_x`](../../docs/core_catalog/bindings/math.lm2#L18781):**

  ```lm2
  math\linear\cglm\glms_rotated_x(input_m input_angle)
  ```

  **Implementation in header:** [affine-post.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=en#line-99) · [LMX adapter: math.lm2:18748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18748)

  Source: [affine-post.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=en#line-89) · [LMX adapter: math.lm2:18748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18748) · [affine-post.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=en#line-99) · [LMX adapter: math.lm2:18748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18748)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_95cb96c9ffc1b0a5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_rotated_y`](../../docs/core_catalog/bindings/math.lm2#L18789)

  rotate existing transform matrix around Y axis by angle and store result in dest

  **Result:** rotated matrix

  **Call shape [`glms_rotated_y`](../../docs/core_catalog/bindings/math.lm2#L18789):**

  ```lm2
  math\linear\cglm\glms_rotated_y(input_m input_angle)
  ```

  **Implementation in header:** [affine-post.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=en#line-115) · [LMX adapter: math.lm2:18748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18748)

  Source: [affine-post.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=en#line-105) · [LMX adapter: math.lm2:18748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18748) · [affine-post.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=en#line-115) · [LMX adapter: math.lm2:18748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18748)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fccbb0076ad6baf4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_rotated_z`](../../docs/core_catalog/bindings/math.lm2#L18797)

  rotate existing transform matrix around Z axis by angle and store result in dest

  **Result:** rotated matrix

  **Call shape [`glms_rotated_z`](../../docs/core_catalog/bindings/math.lm2#L18797):**

  ```lm2
  math\linear\cglm\glms_rotated_z(input_m input_angle)
  ```

  **Implementation in header:** [affine-post.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=en#line-131) · [LMX adapter: math.lm2:18748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18748)

  Source: [affine-post.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=en#line-121) · [LMX adapter: math.lm2:18748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18748) · [affine-post.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=en#line-131) · [LMX adapter: math.lm2:18748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18748)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7e3d114dbc78b828).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_spin`](../../docs/core_catalog/bindings/math.lm2#L19394)

  rotate existing transform matrix around given axis by angle around self (doesn't affected by position)

  **Result:** affine transform

  **Call shape [`glms_spin`](../../docs/core_catalog/bindings/math.lm2#L19394):**

  ```lm2
  math\linear\cglm\glms_spin(input_m input_angle input_axis)
  ```

  **Implementation in header:** [affine-pre.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=en#line-179) · [LMX adapter: math.lm2:19365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19365)

  Source: [affine-pre.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=en#line-169) · [LMX adapter: math.lm2:19365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19365) · [affine-pre.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=en#line-179) · [LMX adapter: math.lm2:19365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19365)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_26a958d89488bff9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_spinned`](../../docs/core_catalog/bindings/math.lm2#L19403)

  rotate existing transform matrix around given axis by angle around self (doesn't affected by position)

  **Result:** affine transform

  **Call shape [`glms_spinned`](../../docs/core_catalog/bindings/math.lm2#L19403):**

  ```lm2
  math\linear\cglm\glms_spinned(input_m input_angle input_axis)
  ```

  **Implementation in header:** [affine-post.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=en#line-179) · [LMX adapter: math.lm2:19365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19365)

  Source: [affine-post.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=en#line-169) · [LMX adapter: math.lm2:19365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19365) · [affine-post.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=en#line-179) · [LMX adapter: math.lm2:19365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19365)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0071dd236521fa80).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

<a id="family-composition"></a>
### Composing and inverting transforms

| Arguments | Meaning and use |
| --- | --- |
| `m1`, `m2` | 4 × 4 transforms multiplied in the order `m1 × m2`. |
| `dest` | Destination matrix; `glms_*` returns a structure by value. |
| `mat`, `m` | Matrix to invert in place. Fast rigid-transform forms expect rotation and translation. |

- [`math\linear\inv_tr`](../../docs/core_catalog/bindings/math.lm2#L12893)

  inverse orthonormal rotation + translation matrix (ridig-body)

  **Upstream example:**

  ```c
  X = | R  T |   X' = | R' -R'T |
      | 0  1 |        | 0     1 |
  ```

  **Call shape [`glm_inv_tr`](../../docs/core_catalog/bindings/math.lm2#L12893):**

  ```lm2
  math\linear\cglm\inv_tr(input_mat)
  ```

  **Implementation in header:** [affine-mat.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-mat.h&lang=en#line-167) · [LMX adapter: math.lm2:12873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12873)

  Source: [affine-mat.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-mat.h&lang=en#line-155) · [LMX adapter: math.lm2:12873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12873) · [affine-mat.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-mat.h&lang=en#line-167) · [LMX adapter: math.lm2:12873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12873)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_19e57f9925f5bc06).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\mul`](../../docs/core_catalog/bindings/math.lm2#L12696)

  this is similar to glm_mat4_mul but specialized to affine transform

  **Call shape [`glm_mul`](../../docs/core_catalog/bindings/math.lm2#L12696):**

  ```lm2
  math\linear\cglm\mul(input_m1 input_m2 input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Matrix format should be:
  R  R  R  X
  R  R  R  Y
  R  R  R  Z
  0  0  0  W

  this reduces some multiplications. It should be faster than mat4_mul.
  if you are not sure about matrix format then DON'T use this! use mat4_mul

  </details>

  **Implementation in header:** [affine-mat.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-mat.h&lang=en#line-56) · [LMX adapter: math.lm2:12659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12659)

  Source: [affine-mat.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-mat.h&lang=en#line-38) · [LMX adapter: math.lm2:12659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12659) · [affine-mat.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-mat.h&lang=en#line-56) · [LMX adapter: math.lm2:12659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12659)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_abb128b2e2eccbd4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\mul_rot`](../../docs/core_catalog/bindings/math.lm2#L12704)

  this is similar to glm_mat4_mul but specialized to affine transform

  **Call shape [`glm_mul_rot`](../../docs/core_catalog/bindings/math.lm2#L12704):**

  ```lm2
  math\linear\cglm\mul_rot(input_m1 input_m2 input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Right Matrix format should be:
  R  R  R  0
  R  R  R  0
  R  R  R  0
  0  0  0  1

  this reduces some multiplications. It should be faster than mat4_mul.
  if you are not sure about matrix format then DON'T use this! use mat4_mul

  </details>

  **Implementation in header:** [affine-mat.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-mat.h&lang=en#line-116) · [LMX adapter: math.lm2:12659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12659)

  Source: [affine-mat.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-mat.h&lang=en#line-98) · [LMX adapter: math.lm2:12659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12659) · [affine-mat.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-mat.h&lang=en#line-116) · [LMX adapter: math.lm2:12659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12659)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8b22350a52c100b7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_inv_tr`](../../docs/core_catalog/bindings/math.lm2#L12877)

  **Call shape [`glmc_inv_tr`](../../docs/core_catalog/bindings/math.lm2#L12877):**

  ```lm2
  math\linear\cglm\glmc_inv_tr(input_mat)
  ```

  **C implementation:** [affine.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-223)

  Source: [affine.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=en#line-162) · [LMX adapter: math.lm2:12873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12873) · [affine.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-223)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a0b5fd4429197724).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_mul`](../../docs/core_catalog/bindings/math.lm2#L12673)

  affine-mat

  **Call shape [`glmc_mul`](../../docs/core_catalog/bindings/math.lm2#L12673):**

  ```lm2
  math\linear\cglm\glmc_mul(input_m1 input_m2 input_dest)
  ```

  **C implementation:** [affine.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-211)

  Source: [affine.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=en#line-150) · [LMX adapter: math.lm2:12659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12659) · [affine.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=en#line-154) · [LMX adapter: math.lm2:12659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12659)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_467db865ea87fa70).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_mul_rot`](../../docs/core_catalog/bindings/math.lm2#L12680)

  **Call shape [`glmc_mul_rot`](../../docs/core_catalog/bindings/math.lm2#L12680):**

  ```lm2
  math\linear\cglm\glmc_mul_rot(input_m1 input_m2 input_dest)
  ```

  **C implementation:** [affine.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-217)

  Source: [affine.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=en#line-158) · [LMX adapter: math.lm2:12659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12659) · [affine.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-217)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d60c1167076b0276).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_inv_tr`](../../docs/core_catalog/bindings/math.lm2#L13048)

  inverse orthonormal rotation + translation matrix (ridig-body)

  **Result:** destination matrix

  **Upstream example:**

  ```c
  X = | R  T |   X' = | R' -R'T |
      | 0  1 |        | 0     1 |
  ```

  **Call shape [`glms_inv_tr`](../../docs/core_catalog/bindings/math.lm2#L13048):**

  ```lm2
  math\linear\cglm\glms_inv_tr(input_m)
  ```

  <a id="worked-capi_4d67d01b3093a633"></a>
  **LMX example · `glms_inv_tr`**

  Collect the inputs of `glms_inv_tr` in one method description.

  ```lm2
  ReadGlmsInvTr:
      math\linear\cglm\mat4s: m
      return: math\linear\cglm\mat4s
      run:
          return: math\linear\cglm\glms_inv_tr(m)
  ```

  Calling `run` yields a `mat4s` value that another method of the same input type can receive.

  **Implementation in header:** [affine-mat.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-mat.h&lang=en#line-86) · [LMX adapter: math.lm2:13041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13041)

  Source: [affine-mat.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-mat.h&lang=en#line-73) · [LMX adapter: math.lm2:13041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13041) · [affine-mat.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-mat.h&lang=en#line-86) · [LMX adapter: math.lm2:13041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13041)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4d67d01b3093a633).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mul`](../../docs/core_catalog/bindings/math.lm2#L13071)

  this is similar to glms_mat4_mul but specialized to affine transform

  **Result:** destination matrix

  **Call shape [`glms_mul`](../../docs/core_catalog/bindings/math.lm2#L13071):**

  ```lm2
  math\linear\cglm\glms_mul(input_m1 input_m2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Matrix format should be:
  R  R  R  X
  R  R  R  Y
  R  R  R  Z
  0  0  0  W

  this reduces some multiplications. It should be faster than mat4_mul.
  if you are not sure about matrix format then DON'T use this! use mat4_mul

  </details>

  **Implementation in header:** [affine-mat.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-mat.h&lang=en#line-43) · [LMX adapter: math.lm2:13057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13057)

  Source: [affine-mat.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-mat.h&lang=en#line-25) · [LMX adapter: math.lm2:13057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13057) · [affine-mat.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-mat.h&lang=en#line-43) · [LMX adapter: math.lm2:13057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13057)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b3d8c2fae79ca6db).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mul_rot`](../../docs/core_catalog/bindings/math.lm2#L13079)

  this is similar to glm_mat4_mul but specialized to affine transform

  **Result:** destination matrix

  **Call shape [`glms_mul_rot`](../../docs/core_catalog/bindings/math.lm2#L13079):**

  ```lm2
  math\linear\cglm\glms_mul_rot(input_m1 input_m2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Right Matrix format should be:
  R  R  R  0
  R  R  R  0
  R  R  R  0
  0  0  0  1

  this reduces some multiplications. It should be faster than mat4_mul.
  if you are not sure about matrix format then DON'T use this! use mat4_mul

  </details>

  **Implementation in header:** [affine-mat.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-mat.h&lang=en#line-67) · [LMX adapter: math.lm2:13057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13057)

  Source: [affine-mat.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-mat.h&lang=en#line-49) · [LMX adapter: math.lm2:13057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13057) · [affine-mat.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-mat.h&lang=en#line-67) · [LMX adapter: math.lm2:13057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13057)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9694c76070b73a7d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

<a id="family-scaling"></a>
### Scaling

| Arguments | Meaning and use |
| --- | --- |
| `m` | Transform matrix; `scale` modifies it in place and `scale_make` constructs a scale matrix. |
| `v`, `s` | `v` specifies per-axis scaling (two or three components); `s` applies one scale to all axes. |
| `dest` | Separate destination in `_to` forms; `glms_*` returns the matrix by value. |

- [`math\linear\scale`](../../docs/core_catalog/bindings/math.lm2#L18388)

  scales existing transform matrix by v vector and stores result in same matrix

  **Call shape [`glm_scale`](../../docs/core_catalog/bindings/math.lm2#L18388):**

  ```lm2
  math\linear\cglm\scale(input_m input_v)
  ```

  **Implementation in header:** [affine.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=en#line-99) · [LMX adapter: math.lm2:18350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18350)

  Source: [affine.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=en#line-90) · [LMX adapter: math.lm2:18350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18350) · [affine.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=en#line-99) · [LMX adapter: math.lm2:18350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18350)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_53c148b2166e98da).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\scale2d`](../../docs/core_catalog/bindings/math.lm2#L16564)

  scales existing 2d transform matrix by v vector and stores result in same matrix

  **Call shape [`glm_scale2d`](../../docs/core_catalog/bindings/math.lm2#L16564):**

  ```lm2
  math\linear\cglm\scale2d(input_m input_v)
  ```

  **Implementation in header:** [affine2d.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-153) · [LMX adapter: math.lm2:16533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16533)

  Source: [affine2d.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-144) · [LMX adapter: math.lm2:16533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16533) · [affine2d.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-153) · [LMX adapter: math.lm2:16533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16533)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_af764a2fede23380).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\scale2d_make`](../../docs/core_catalog/bindings/math.lm2#L16571)

  creates NEW 2d scale matrix by v vector

  **Call shape [`glm_scale2d_make`](../../docs/core_catalog/bindings/math.lm2#L16571):**

  ```lm2
  math\linear\cglm\scale2d_make(input_m input_v)
  ```

  **Implementation in header:** [affine2d.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-138) · [LMX adapter: math.lm2:16533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16533)

  Source: [affine2d.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-130) · [LMX adapter: math.lm2:16533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16533) · [affine2d.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-138) · [LMX adapter: math.lm2:16533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16533)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f612b2ae40f1dfd9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\scale2d_to`](../../docs/core_catalog/bindings/math.lm2#L16627)

  scale existing 2d transform matrix by v vector and store result in dest

  **Call shape [`glm_scale2d_to`](../../docs/core_catalog/bindings/math.lm2#L16627):**

  ```lm2
  math\linear\cglm\scale2d_to(input_m input_v input_dest)
  ```

  **Implementation in header:** [affine2d.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-116) · [LMX adapter: math.lm2:16604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16604)

  Source: [affine2d.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-106) · [LMX adapter: math.lm2:16604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16604) · [affine2d.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-116) · [LMX adapter: math.lm2:16604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16604)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_644c881e932eb184).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\scale2d_uni`](../../docs/core_catalog/bindings/math.lm2#L16389)

  applies uniform scale to existing 2d transform matrix v = [s, s] and stores result in same matrix

  **Call shape [`glm_scale2d_uni`](../../docs/core_catalog/bindings/math.lm2#L16389):**

  ```lm2
  math\linear\cglm\scale2d_uni(input_m input_s)
  ```

  **Implementation in header:** [affine2d.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-172) · [LMX adapter: math.lm2:16363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16363)

  Source: [affine2d.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-163) · [LMX adapter: math.lm2:16363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16363) · [affine2d.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-172) · [LMX adapter: math.lm2:16363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16363)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9a02c47a1c0722a2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\scale_make`](../../docs/core_catalog/bindings/math.lm2#L18395)

  creates NEW scale matrix by v vector

  **Call shape [`glm_scale_make`](../../docs/core_catalog/bindings/math.lm2#L18395):**

  ```lm2
  math\linear\cglm\scale_make(input_m input_v)
  ```

  **Implementation in header:** [affine.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=en#line-83) · [LMX adapter: math.lm2:18350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18350)

  Source: [affine.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=en#line-75) · [LMX adapter: math.lm2:18350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18350) · [affine.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=en#line-83) · [LMX adapter: math.lm2:18350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18350)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1806d00676d6abb3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\scale_to`](../../docs/core_catalog/bindings/math.lm2#L18532)

  scale existing transform matrix by v vector and store result in dest

  **Call shape [`glm_scale_to`](../../docs/core_catalog/bindings/math.lm2#L18532):**

  ```lm2
  math\linear\cglm\scale_to(input_m input_v input_dest)
  ```

  **Implementation in header:** [affine.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=en#line-67) · [LMX adapter: math.lm2:18502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18502)

  Source: [affine.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=en#line-57) · [LMX adapter: math.lm2:18502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18502) · [affine.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=en#line-67) · [LMX adapter: math.lm2:18502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18502)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_aa01f282a4e5bb3d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\scale_uni`](../../docs/core_catalog/bindings/math.lm2#L17181)

  applies uniform scale to existing transform matrix v = [s, s, s] and stores result in same matrix

  **Call shape [`glm_scale_uni`](../../docs/core_catalog/bindings/math.lm2#L17181):**

  ```lm2
  math\linear\cglm\scale_uni(input_m input_s)
  ```

  **Implementation in header:** [affine.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=en#line-112) · [LMX adapter: math.lm2:17142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17142)

  Source: [affine.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=en#line-103) · [LMX adapter: math.lm2:17142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17142) · [affine.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=en#line-112) · [LMX adapter: math.lm2:17142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17142)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d9e31e8b46e60768).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\scaled2d`](../../docs/core_catalog/bindings/math.lm2#L16578)

  scale existing 2d transform matrix by v vector

  **Call shape [`glm_scaled2d`](../../docs/core_catalog/bindings/math.lm2#L16578):**

  ```lm2
  math\linear\cglm\scaled2d(input_m input_v)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this is POST transform, applies to existing transform as last transform

  </details>

  **Implementation in header:** [affine2d-post.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=en#line-102) · [LMX adapter: math.lm2:16533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16533)

  Source: [affine2d-post.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=en#line-92) · [LMX adapter: math.lm2:16533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16533) · [affine2d-post.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=en#line-102) · [LMX adapter: math.lm2:16533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16533)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_61f65cd24444f256).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\scaled2d_uni`](../../docs/core_catalog/bindings/math.lm2#L16396)

  applies uniform scale to existing 2d transform matrix v = [s, s]

  **Call shape [`glm_scaled2d_uni`](../../docs/core_catalog/bindings/math.lm2#L16396):**

  ```lm2
  math\linear\cglm\scaled2d_uni(input_m input_s)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this is POST transform, applies to existing transform as last transform

  </details>

  **Implementation in header:** [affine2d-post.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=en#line-122) · [LMX adapter: math.lm2:16363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16363)

  Source: [affine2d-post.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=en#line-112) · [LMX adapter: math.lm2:16363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16363) · [affine2d-post.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=en#line-122) · [LMX adapter: math.lm2:16363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16363)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e36ea5fbefbd1031).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\uniscaled`](../../docs/core_catalog/bindings/math.lm2#L12731)

  returns true if matrix is uniform scaled. This is helpful for creating normal matrix.

  **Result:** boolean

  **Call shape [`glm_uniscaled`](../../docs/core_catalog/bindings/math.lm2#L12731):**

  ```lm2
  math\linear\cglm\uniscaled(input_m)
  ```

  **Implementation in header:** [affine.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=en#line-174) · [LMX adapter: math.lm2:12724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12724)

  Source: [affine.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=en#line-164) · [LMX adapter: math.lm2:12724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12724) · [affine.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=en#line-174) · [LMX adapter: math.lm2:12724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12724)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7929aedc1cfbbc4a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_scale`](../../docs/core_catalog/bindings/math.lm2#L18356)

  **Call shape [`glmc_scale`](../../docs/core_catalog/bindings/math.lm2#L18356):**

  ```lm2
  math\linear\cglm\glmc_scale(input_m input_v)
  ```

  **C implementation:** [affine.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-61)

  Source: [affine.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=en#line-50) · [LMX adapter: math.lm2:18350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18350) · [affine.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-61)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a432ef5d8e387e80).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_scale2d`](../../docs/core_catalog/bindings/math.lm2#L16539)

  **Call shape [`glmc_scale2d`](../../docs/core_catalog/bindings/math.lm2#L16539):**

  ```lm2
  math\linear\cglm\glmc_scale2d(input_m input_v)
  ```

  **C implementation:** [affine2d.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=en#line-55)

  Source: [affine2d.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine2d.h&lang=en#line-46) · [LMX adapter: math.lm2:16533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16533) · [affine2d.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=en#line-55)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_81f8ab0a30082520).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_scale2d_make`](../../docs/core_catalog/bindings/math.lm2#L16545)

  **Call shape [`glmc_scale2d_make`](../../docs/core_catalog/bindings/math.lm2#L16545):**

  ```lm2
  math\linear\cglm\glmc_scale2d_make(input_m input_v)
  ```

  **C implementation:** [affine2d.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=en#line-49)

  Source: [affine2d.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine2d.h&lang=en#line-42) · [LMX adapter: math.lm2:16533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16533) · [affine2d.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2c9ed47d4995d312).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_scale2d_to`](../../docs/core_catalog/bindings/math.lm2#L16612)

  **Call shape [`glmc_scale2d_to`](../../docs/core_catalog/bindings/math.lm2#L16612):**

  ```lm2
  math\linear\cglm\glmc_scale2d_to(input_m input_v input_dest)
  ```

  **C implementation:** [affine2d.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=en#line-43)

  Source: [affine2d.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine2d.h&lang=en#line-38) · [LMX adapter: math.lm2:16604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16604) · [affine2d.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0ebec7ec98570fd7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_scale2d_uni`](../../docs/core_catalog/bindings/math.lm2#L16375)

  **Call shape [`glmc_scale2d_uni`](../../docs/core_catalog/bindings/math.lm2#L16375):**

  ```lm2
  math\linear\cglm\glmc_scale2d_uni(input_m input_s)
  ```

  **C implementation:** [affine2d.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=en#line-61)

  Source: [affine2d.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine2d.h&lang=en#line-50) · [LMX adapter: math.lm2:16363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16363) · [affine2d.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=en#line-61)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0236246fc67a950c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_scale_make`](../../docs/core_catalog/bindings/math.lm2#L18362)

  **Call shape [`glmc_scale_make`](../../docs/core_catalog/bindings/math.lm2#L18362):**

  ```lm2
  math\linear\cglm\glmc_scale_make(input_m input_v)
  ```

  **C implementation:** [affine.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-49)

  Source: [affine.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=en#line-42) · [LMX adapter: math.lm2:18350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18350) · [affine.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_24ef697dae90c37c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_scale_to`](../../docs/core_catalog/bindings/math.lm2#L18510)

  **Call shape [`glmc_scale_to`](../../docs/core_catalog/bindings/math.lm2#L18510):**

  ```lm2
  math\linear\cglm\glmc_scale_to(input_m input_v input_dest)
  ```

  **C implementation:** [affine.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-55)

  Source: [affine.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=en#line-46) · [LMX adapter: math.lm2:18502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18502) · [affine.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-55)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fe216667d0ac2873).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_scale_uni`](../../docs/core_catalog/bindings/math.lm2#L17160)

  **Call shape [`glmc_scale_uni`](../../docs/core_catalog/bindings/math.lm2#L17160):**

  ```lm2
  math\linear\cglm\glmc_scale_uni(input_m input_s)
  ```

  **C implementation:** [affine.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-67)

  Source: [affine.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=en#line-54) · [LMX adapter: math.lm2:17142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17142) · [affine.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-67)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a472e6c47cfed6bd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_uniscaled`](../../docs/core_catalog/bindings/math.lm2#L12766)

  **Call shape [`glmc_uniscaled`](../../docs/core_catalog/bindings/math.lm2#L12766):**

  ```lm2
  math\linear\cglm\glmc_uniscaled(input_m)
  ```

  <a id="worked-capi_195f22cde9da583d"></a>
  **LMX example · `glmc_uniscaled`**

  Record the answer from `glmc_uniscaled` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := math\linear\cglm\glmc_uniscaled(m)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [affine.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-127)

  Source: [affine.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=en#line-94) · [LMX adapter: math.lm2:12761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12761) · [affine.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-127)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_195f22cde9da583d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_scale`](../../docs/core_catalog/bindings/math.lm2#L19485)

  scales existing transform matrix by v vector and stores result in same matrix

  **Result:** affine transform

  **Call shape [`glms_scale`](../../docs/core_catalog/bindings/math.lm2#L19485):**

  ```lm2
  math\linear\cglm\glms_scale(input_m input_v)
  ```

  **Implementation in header:** [affine.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=en#line-82) · [LMX adapter: math.lm2:19476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19476)

  Source: [affine.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=en#line-72) · [LMX adapter: math.lm2:19476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19476) · [affine.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=en#line-82) · [LMX adapter: math.lm2:19476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19476)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fed5eb83a6784dbf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_scale2d`](../../docs/core_catalog/bindings/math.lm2#L16835)

  scales existing 2d transform matrix by v vector and stores result in same matrix

  **Result:** affine transform

  **Call shape [`glms_scale2d`](../../docs/core_catalog/bindings/math.lm2#L16835):**

  ```lm2
  math\linear\cglm\glms_scale2d(input_m input_v)
  ```

  **Implementation in header:** [affine2d.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=en#line-112) · [LMX adapter: math.lm2:16826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16826)

  Source: [affine2d.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=en#line-102) · [LMX adapter: math.lm2:16826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16826) · [affine2d.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=en#line-112) · [LMX adapter: math.lm2:16826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16826)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_82d880d21bb4516a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_scale2d_make`](../../docs/core_catalog/bindings/math.lm2#L25917)

  creates NEW 2d scale matrix by v vector

  **Result:** affine transform

  **Call shape [`glms_scale2d_make`](../../docs/core_catalog/bindings/math.lm2#L25917):**

  ```lm2
  math\linear\cglm\glms_scale2d_make(input_v)
  ```

  **Implementation in header:** [affine2d.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=en#line-96) · [LMX adapter: math.lm2:25910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25910)

  Source: [affine2d.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=en#line-88) · [LMX adapter: math.lm2:25910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25910) · [affine2d.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=en#line-96) · [LMX adapter: math.lm2:25910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25910)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f04a5aa719e6c3c2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_scale2d_uni`](../../docs/core_catalog/bindings/math.lm2#L16740)

  applies uniform scale to existing 2d transform matrix v = [s, s, s] and stores result in same matrix

  **Result:** affine transform

  **Call shape [`glms_scale2d_uni`](../../docs/core_catalog/bindings/math.lm2#L16740):**

  ```lm2
  math\linear\cglm\glms_scale2d_uni(input_m input_s)
  ```

  **Implementation in header:** [affine2d.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=en#line-128) · [LMX adapter: math.lm2:16725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16725)

  Source: [affine2d.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=en#line-118) · [LMX adapter: math.lm2:16725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16725) · [affine2d.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=en#line-128) · [LMX adapter: math.lm2:16725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16725)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_85a6d8baf3b65bf6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_scale_make`](../../docs/core_catalog/bindings/math.lm2#L27759)

  creates NEW scale matrix by v vector

  **Result:** affine transform

  **Call shape [`glms_scale_make`](../../docs/core_catalog/bindings/math.lm2#L27759):**

  ```lm2
  math\linear\cglm\glms_scale_make(input_v)
  ```

  **Implementation in header:** [affine.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=en#line-66) · [LMX adapter: math.lm2:27752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27752)

  Source: [affine.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=en#line-58) · [LMX adapter: math.lm2:27752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27752) · [affine.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=en#line-66) · [LMX adapter: math.lm2:27752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27752)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5f169d768f25403c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_scale_uni`](../../docs/core_catalog/bindings/math.lm2#L18822)

  applies uniform scale to existing transform matrix v = [s, s, s] and stores result in same matrix

  **Result:** affine transform

  **Call shape [`glms_scale_uni`](../../docs/core_catalog/bindings/math.lm2#L18822):**

  ```lm2
  math\linear\cglm\glms_scale_uni(input_m input_s)
  ```

  **Implementation in header:** [affine.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=en#line-98) · [LMX adapter: math.lm2:18801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18801)

  Source: [affine.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=en#line-88) · [LMX adapter: math.lm2:18801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18801) · [affine.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=en#line-98) · [LMX adapter: math.lm2:18801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18801)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_04121f8d10bfe9b5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_uniscaled`](../../docs/core_catalog/bindings/math.lm2#L13090)

  returns true if matrix is uniform scaled. This is helpful for creating normal matrix.

  **Result:** boolean

  **Call shape [`glms_uniscaled`](../../docs/core_catalog/bindings/math.lm2#L13090):**

  ```lm2
  math\linear\cglm\glms_uniscaled(input_m)
  ```

  **Implementation in header:** [affine.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=en#line-165) · [LMX adapter: math.lm2:13083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13083)

  Source: [affine.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=en#line-155) · [LMX adapter: math.lm2:13083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13083) · [affine.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=en#line-165) · [LMX adapter: math.lm2:13083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13083)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0cfef64aeab8a4a4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

<a id="family-translation"></a>
### Translation

| Arguments | Meaning and use |
| --- | --- |
| `m` | A 4 × 4 matrix (3 × 3 for 2D forms), extended with translation or filled by `_make`. |
| `v`, `x`, `y`, `z` | Translation vector or its component along the selected axis. |
| `dest`, `to` | Separate destination. Forms without one modify `m`; `glms_*` returns a matrix by value. |

- [`math\linear\translate`](../../docs/core_catalog/bindings/math.lm2#L18402)

  translate existing transform matrix by v vector and stores result in same matrix

  **Call shape [`glm_translate`](../../docs/core_catalog/bindings/math.lm2#L18402):**

  ```lm2
  math\linear\cglm\translate(input_m input_v)
  ```

  **Implementation in header:** [affine-pre.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-43) · [LMX adapter: math.lm2:18350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18350)

  Source: [affine-pre.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-34) · [LMX adapter: math.lm2:18350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18350) · [affine-pre.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-43) · [LMX adapter: math.lm2:18350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18350)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6d6eba2295d625e1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\translate2d`](../../docs/core_catalog/bindings/math.lm2#L16585)

  translate existing 2d transform matrix by v vector and stores result in same matrix

  **Call shape [`glm_translate2d`](../../docs/core_catalog/bindings/math.lm2#L16585):**

  ```lm2
  math\linear\cglm\translate2d(input_m input_v)
  ```

  **Implementation in header:** [affine2d.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-41) · [LMX adapter: math.lm2:16533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16533)

  Source: [affine2d.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-32) · [LMX adapter: math.lm2:16533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16533) · [affine2d.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-41) · [LMX adapter: math.lm2:16533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16533)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bf53858322cb7a59).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\translate2d_make`](../../docs/core_catalog/bindings/math.lm2#L16592)

  creates NEW translate 2d transform matrix by v vector

  **Call shape [`glm_translate2d_make`](../../docs/core_catalog/bindings/math.lm2#L16592):**

  ```lm2
  math\linear\cglm\translate2d_make(input_m input_v)
  ```

  **Implementation in header:** [affine2d.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-100) · [LMX adapter: math.lm2:16533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16533)

  Source: [affine2d.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-92) · [LMX adapter: math.lm2:16533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16533) · [affine2d.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-100) · [LMX adapter: math.lm2:16533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16533)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c32cb9303e1c645a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\translate2d_to`](../../docs/core_catalog/bindings/math.lm2#L16635)

  translate existing 2d transform matrix by v vector and store result in dest

  **Call shape [`glm_translate2d_to`](../../docs/core_catalog/bindings/math.lm2#L16635):**

  ```lm2
  math\linear\cglm\translate2d_to(input_m input_v input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  source matrix will remain same

  </details>

  **Implementation in header:** [affine2d.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-59) · [LMX adapter: math.lm2:16604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16604)

  Source: [affine2d.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-47) · [LMX adapter: math.lm2:16604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16604) · [affine2d.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-59) · [LMX adapter: math.lm2:16604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16604)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e2f67c42317f5a28).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\translate2d_x`](../../docs/core_catalog/bindings/math.lm2#L16407)

  translate existing 2d transform matrix by x factor

  **Call shape [`glm_translate2d_x`](../../docs/core_catalog/bindings/math.lm2#L16407):**

  ```lm2
  math\linear\cglm\translate2d_x(input_m input_x)
  ```

  **Implementation in header:** [affine2d.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-72) · [LMX adapter: math.lm2:16400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16400)

  Source: [affine2d.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-64) · [LMX adapter: math.lm2:16400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16400) · [affine2d.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-72) · [LMX adapter: math.lm2:16400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16400)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_12a1f0b3e72f4dd9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\translate2d_y`](../../docs/core_catalog/bindings/math.lm2#L16425)

  translate existing 2d transform matrix by y factor

  **Call shape [`glm_translate2d_y`](../../docs/core_catalog/bindings/math.lm2#L16425):**

  ```lm2
  math\linear\cglm\translate2d_y(input_m input_y)
  ```

  **Implementation in header:** [affine2d.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-86) · [LMX adapter: math.lm2:16418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16418)

  Source: [affine2d.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-78) · [LMX adapter: math.lm2:16418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16418) · [affine2d.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-86) · [LMX adapter: math.lm2:16418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16418)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ab024df03c027cd9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\translate_make`](../../docs/core_catalog/bindings/math.lm2#L18409)

  creates NEW translate transform matrix by v vector

  **Call shape [`glm_translate_make`](../../docs/core_catalog/bindings/math.lm2#L18409):**

  ```lm2
  math\linear\cglm\translate_make(input_m input_v)
  ```

  **Implementation in header:** [affine.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=en#line-52) · [LMX adapter: math.lm2:18350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18350)

  Source: [affine.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=en#line-44) · [LMX adapter: math.lm2:18350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18350) · [affine.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=en#line-52) · [LMX adapter: math.lm2:18350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18350)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_269d58050d17e405).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\translate_to`](../../docs/core_catalog/bindings/math.lm2#L18540)

  translate existing transform matrix by v vector and store result in dest

  **Call shape [`glm_translate_to`](../../docs/core_catalog/bindings/math.lm2#L18540):**

  ```lm2
  math\linear\cglm\translate_to(input_m input_v input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  source matrix will remain same

  </details>

  **Implementation in header:** [affine-pre.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-75) · [LMX adapter: math.lm2:18502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18502)

  Source: [affine-pre.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-63) · [LMX adapter: math.lm2:18502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18502) · [affine-pre.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-75) · [LMX adapter: math.lm2:18502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18502)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5905c7f19f905f37).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\translate_x`](../../docs/core_catalog/bindings/math.lm2#L17198)

  translate existing transform matrix by x factor

  **Call shape [`glm_translate_x`](../../docs/core_catalog/bindings/math.lm2#L17198):**

  ```lm2
  math\linear\cglm\translate_x(input_m input_x)
  ```

  **Implementation in header:** [affine-pre.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-88) · [LMX adapter: math.lm2:17185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17185)

  Source: [affine-pre.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-80) · [LMX adapter: math.lm2:17185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17185) · [affine-pre.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-88) · [LMX adapter: math.lm2:17185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17185)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_96053cbb0178f46e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\translate_y`](../../docs/core_catalog/bindings/math.lm2#L17222)

  translate existing transform matrix by y factor

  **Call shape [`glm_translate_y`](../../docs/core_catalog/bindings/math.lm2#L17222):**

  ```lm2
  math\linear\cglm\translate_y(input_m input_y)
  ```

  **Implementation in header:** [affine-pre.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-106) · [LMX adapter: math.lm2:17209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17209)

  Source: [affine-pre.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-98) · [LMX adapter: math.lm2:17209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17209) · [affine-pre.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-106) · [LMX adapter: math.lm2:17209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17209)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e0309d1552b5e9b6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\translate_z`](../../docs/core_catalog/bindings/math.lm2#L17246)

  translate existing transform matrix by z factor

  **Call shape [`glm_translate_z`](../../docs/core_catalog/bindings/math.lm2#L17246):**

  ```lm2
  math\linear\cglm\translate_z(input_m input_z)
  ```

  **Implementation in header:** [affine-pre.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-124) · [LMX adapter: math.lm2:17233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17233)

  Source: [affine-pre.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-116) · [LMX adapter: math.lm2:17233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17233) · [affine-pre.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-124) · [LMX adapter: math.lm2:17233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17233)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_869f8c2fa412b8ac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\translated`](../../docs/core_catalog/bindings/math.lm2#L18416)

  translate existing transform matrix by v vector and stores result in same matrix

  **Call shape [`glm_translated`](../../docs/core_catalog/bindings/math.lm2#L18416):**

  ```lm2
  math\linear\cglm\translated(input_m input_v)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this is POST transform, applies to existing transform as last transform

  </details>

  **Implementation in header:** [affine-post.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=en#line-44) · [LMX adapter: math.lm2:18350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18350)

  Source: [affine-post.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=en#line-33) · [LMX adapter: math.lm2:18350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18350) · [affine-post.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=en#line-44) · [LMX adapter: math.lm2:18350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18350)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8b77c48ea2eda439).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\translated2d`](../../docs/core_catalog/bindings/math.lm2#L16599)

  translate existing transform matrix by v vector and store result in same matrix

  **Call shape [`glm_translated2d`](../../docs/core_catalog/bindings/math.lm2#L16599):**

  ```lm2
  math\linear\cglm\translated2d(input_m input_v)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this is POST transform, applies to existing transform as last transform

  </details>

  **Implementation in header:** [affine2d-post.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=en#line-34) · [LMX adapter: math.lm2:16533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16533)

  Source: [affine2d-post.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=en#line-23) · [LMX adapter: math.lm2:16533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16533) · [affine2d-post.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=en#line-34) · [LMX adapter: math.lm2:16533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16533)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_622923ed467b06ed).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\translated2d_x`](../../docs/core_catalog/bindings/math.lm2#L16414)

  translate existing transform matrix by x factor

  **Call shape [`glm_translated2d_x`](../../docs/core_catalog/bindings/math.lm2#L16414):**

  ```lm2
  math\linear\cglm\translated2d_x(input_m input_x)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this is POST transform, applies to existing transform as last transform

  </details>

  **Implementation in header:** [affine2d-post.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=en#line-48) · [LMX adapter: math.lm2:16400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16400)

  Source: [affine2d-post.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=en#line-38) · [LMX adapter: math.lm2:16400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16400) · [affine2d-post.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=en#line-48) · [LMX adapter: math.lm2:16400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16400)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7bc28884ff3271e9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\translated2d_y`](../../docs/core_catalog/bindings/math.lm2#L16432)

  translate existing transform matrix by y factor

  **Call shape [`glm_translated2d_y`](../../docs/core_catalog/bindings/math.lm2#L16432):**

  ```lm2
  math\linear\cglm\translated2d_y(input_m input_y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this is POST transform, applies to existing transform as last transform

  </details>

  **Implementation in header:** [affine2d-post.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=en#line-62) · [LMX adapter: math.lm2:16418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16418)

  Source: [affine2d-post.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=en#line-52) · [LMX adapter: math.lm2:16418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16418) · [affine2d-post.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=en#line-62) · [LMX adapter: math.lm2:16418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16418)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f31467360826740e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\translated_to`](../../docs/core_catalog/bindings/math.lm2#L18548)

  translate existing transform matrix by v vector and store result in dest

  **Call shape [`glm_translated_to`](../../docs/core_catalog/bindings/math.lm2#L18548):**

  ```lm2
  math\linear\cglm\translated_to(input_m input_v input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  source matrix will remain same

  this is POST transform, applies to existing transform as last transform

  </details>

  **Implementation in header:** [affine-post.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=en#line-62) · [LMX adapter: math.lm2:18502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18502)

  Source: [affine-post.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=en#line-48) · [LMX adapter: math.lm2:18502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18502) · [affine-post.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=en#line-62) · [LMX adapter: math.lm2:18502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18502)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a2879d0e2e9fb865).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\translated_x`](../../docs/core_catalog/bindings/math.lm2#L17205)

  translate existing transform matrix by x factor

  **Call shape [`glm_translated_x`](../../docs/core_catalog/bindings/math.lm2#L17205):**

  ```lm2
  math\linear\cglm\translated_x(input_m input_x)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this is POST transform, applies to existing transform as last transform

  </details>

  **Implementation in header:** [affine-post.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=en#line-77) · [LMX adapter: math.lm2:17185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17185)

  Source: [affine-post.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=en#line-67) · [LMX adapter: math.lm2:17185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17185) · [affine-post.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=en#line-77) · [LMX adapter: math.lm2:17185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17185)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cf8e2fbdadb74f6c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\translated_y`](../../docs/core_catalog/bindings/math.lm2#L17229)

  translate existing transform matrix by y factor

  **Call shape [`glm_translated_y`](../../docs/core_catalog/bindings/math.lm2#L17229):**

  ```lm2
  math\linear\cglm\translated_y(input_m input_y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this is POST transform, applies to existing transform as last transform

  </details>

  **Implementation in header:** [affine-post.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=en#line-91) · [LMX adapter: math.lm2:17209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17209)

  Source: [affine-post.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=en#line-81) · [LMX adapter: math.lm2:17209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17209) · [affine-post.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=en#line-91) · [LMX adapter: math.lm2:17209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17209)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_aa5a1f8259f59dff).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\translated_z`](../../docs/core_catalog/bindings/math.lm2#L17253)

  translate existing transform matrix by z factor

  **Call shape [`glm_translated_z`](../../docs/core_catalog/bindings/math.lm2#L17253):**

  ```lm2
  math\linear\cglm\translated_z(input_m input_z)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this is POST transform, applies to existing transform as last transform

  </details>

  **Implementation in header:** [affine-post.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=en#line-105) · [LMX adapter: math.lm2:17233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17233)

  Source: [affine-post.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=en#line-95) · [LMX adapter: math.lm2:17233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17233) · [affine-post.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=en#line-105) · [LMX adapter: math.lm2:17233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17233)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_aaacc16b130be81d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translate`](../../docs/core_catalog/bindings/math.lm2#L18368)

  **Call shape [`glmc_translate`](../../docs/core_catalog/bindings/math.lm2#L18368):**

  ```lm2
  math\linear\cglm\glmc_translate(input_m input_v)
  ```

  **C implementation:** [affine.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-25)

  Source: [affine.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=en#line-26) · [LMX adapter: math.lm2:18350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18350) · [affine.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cc07e9b43767bd3e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translate2d`](../../docs/core_catalog/bindings/math.lm2#L16551)

  **Call shape [`glmc_translate2d`](../../docs/core_catalog/bindings/math.lm2#L16551):**

  ```lm2
  math\linear\cglm\glmc_translate2d(input_m input_v)
  ```

  **C implementation:** [affine2d.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=en#line-25)

  Source: [affine2d.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine2d.h&lang=en#line-26) · [LMX adapter: math.lm2:16533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16533) · [affine2d.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1edda1cfe74a2ec9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translate2d_make`](../../docs/core_catalog/bindings/math.lm2#L16557)

  **Call shape [`glmc_translate2d_make`](../../docs/core_catalog/bindings/math.lm2#L16557):**

  ```lm2
  math\linear\cglm\glmc_translate2d_make(input_m input_v)
  ```

  **C implementation:** [affine2d.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=en#line-13)

  Source: [affine2d.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine2d.h&lang=en#line-18) · [LMX adapter: math.lm2:16533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16533) · [affine2d.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9e57098fa87b3d7c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translate2d_to`](../../docs/core_catalog/bindings/math.lm2#L16619)

  **Call shape [`glmc_translate2d_to`](../../docs/core_catalog/bindings/math.lm2#L16619):**

  ```lm2
  math\linear\cglm\glmc_translate2d_to(input_m input_v input_dest)
  ```

  **C implementation:** [affine2d.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=en#line-19)

  Source: [affine2d.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine2d.h&lang=en#line-22) · [LMX adapter: math.lm2:16604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16604) · [affine2d.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2448c015c737cf0d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translate2d_x`](../../docs/core_catalog/bindings/math.lm2#L16353)

  **Call shape [`glmc_translate2d_x`](../../docs/core_catalog/bindings/math.lm2#L16353):**

  ```lm2
  math\linear\cglm\glmc_translate2d_x(input_m input_to)
  ```

  **C implementation:** [affine2d.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=en#line-31)

  Source: [affine2d.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine2d.h&lang=en#line-30) · [LMX adapter: math.lm2:16347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16347) · [affine2d.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1abaf2af04240436).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translate2d_y`](../../docs/core_catalog/bindings/math.lm2#L16359)

  **Call shape [`glmc_translate2d_y`](../../docs/core_catalog/bindings/math.lm2#L16359):**

  ```lm2
  math\linear\cglm\glmc_translate2d_y(input_m input_to)
  ```

  **C implementation:** [affine2d.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=en#line-37)

  Source: [affine2d.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine2d.h&lang=en#line-34) · [LMX adapter: math.lm2:16347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16347) · [affine2d.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3650a98de0db1ae2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translate_make`](../../docs/core_catalog/bindings/math.lm2#L18374)

  **Call shape [`glmc_translate_make`](../../docs/core_catalog/bindings/math.lm2#L18374):**

  ```lm2
  math\linear\cglm\glmc_translate_make(input_m input_v)
  ```

  **C implementation:** [affine.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-13)

  Source: [affine.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=en#line-18) · [LMX adapter: math.lm2:18350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18350) · [affine.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c06d15c43334fa7b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translate_to`](../../docs/core_catalog/bindings/math.lm2#L18517)

  **Call shape [`glmc_translate_to`](../../docs/core_catalog/bindings/math.lm2#L18517):**

  ```lm2
  math\linear\cglm\glmc_translate_to(input_m input_v input_dest)
  ```

  **C implementation:** [affine.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-19)

  Source: [affine.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=en#line-22) · [LMX adapter: math.lm2:18502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18502) · [affine.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2c44fcfa634d90e3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translate_x`](../../docs/core_catalog/bindings/math.lm2#L17126)

  **Call shape [`glmc_translate_x`](../../docs/core_catalog/bindings/math.lm2#L17126):**

  ```lm2
  math\linear\cglm\glmc_translate_x(input_m input_to)
  ```

  **C implementation:** [affine.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-31)

  Source: [affine.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=en#line-30) · [LMX adapter: math.lm2:17120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17120) · [affine.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9a269feda1b43e05).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translate_y`](../../docs/core_catalog/bindings/math.lm2#L17132)

  **Call shape [`glmc_translate_y`](../../docs/core_catalog/bindings/math.lm2#L17132):**

  ```lm2
  math\linear\cglm\glmc_translate_y(input_m input_to)
  ```

  **C implementation:** [affine.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-37)

  Source: [affine.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=en#line-34) · [LMX adapter: math.lm2:17120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17120) · [affine.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_93989e2951d06c47).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translate_z`](../../docs/core_catalog/bindings/math.lm2#L17138)

  **Call shape [`glmc_translate_z`](../../docs/core_catalog/bindings/math.lm2#L17138):**

  ```lm2
  math\linear\cglm\glmc_translate_z(input_m input_to)
  ```

  **C implementation:** [affine.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-43)

  Source: [affine.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=en#line-38) · [LMX adapter: math.lm2:17120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17120) · [affine.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9ee71809b0b329ca).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translated`](../../docs/core_catalog/bindings/math.lm2#L18381)

  affine-post

  **Call shape [`glmc_translated`](../../docs/core_catalog/bindings/math.lm2#L18381):**

  ```lm2
  math\linear\cglm\glmc_translated(input_m input_v)
  ```

  **C implementation:** [affine.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-139)

  Source: [affine.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=en#line-104) · [LMX adapter: math.lm2:18350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18350) · [affine.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=en#line-108) · [LMX adapter: math.lm2:18350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18350)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1e6670757ec7485a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translated_to`](../../docs/core_catalog/bindings/math.lm2#L18524)

  **Call shape [`glmc_translated_to`](../../docs/core_catalog/bindings/math.lm2#L18524):**

  ```lm2
  math\linear\cglm\glmc_translated_to(input_m input_v input_dest)
  ```

  **C implementation:** [affine.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-145)

  Source: [affine.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=en#line-112) · [LMX adapter: math.lm2:18502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18502) · [affine.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-145)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c99153b3189874a9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translated_x`](../../docs/core_catalog/bindings/math.lm2#L17191)

  **Call shape [`glmc_translated_x`](../../docs/core_catalog/bindings/math.lm2#L17191):**

  ```lm2
  math\linear\cglm\glmc_translated_x(input_m input_x)
  ```

  **C implementation:** [affine.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-151)

  Source: [affine.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=en#line-116) · [LMX adapter: math.lm2:17185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17185) · [affine.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-151)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3d8a343d7b275064).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translated_y`](../../docs/core_catalog/bindings/math.lm2#L17215)

  **Call shape [`glmc_translated_y`](../../docs/core_catalog/bindings/math.lm2#L17215):**

  ```lm2
  math\linear\cglm\glmc_translated_y(input_m input_y)
  ```

  **C implementation:** [affine.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-157)

  Source: [affine.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=en#line-120) · [LMX adapter: math.lm2:17209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17209) · [affine.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-157)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c543366b2ec1334c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translated_z`](../../docs/core_catalog/bindings/math.lm2#L17239)

  **Call shape [`glmc_translated_z`](../../docs/core_catalog/bindings/math.lm2#L17239):**

  ```lm2
  math\linear\cglm\glmc_translated_z(input_m input_z)
  ```

  **C implementation:** [affine.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-163)

  Source: [affine.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=en#line-124) · [LMX adapter: math.lm2:17233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17233) · [affine.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-163)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_153af0186915b98a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_translate`](../../docs/core_catalog/bindings/math.lm2#L19493)

  translate existing transform matrix by v vector and stores result in same matrix

  **Result:** affine transform

  **Call shape [`glms_translate`](../../docs/core_catalog/bindings/math.lm2#L19493):**

  ```lm2
  math\linear\cglm\glms_translate(input_m input_v)
  ```

  **Implementation in header:** [affine-pre.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=en#line-42) · [LMX adapter: math.lm2:19476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19476)

  Source: [affine-pre.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=en#line-32) · [LMX adapter: math.lm2:19476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19476) · [affine-pre.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=en#line-42) · [LMX adapter: math.lm2:19476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19476)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d01a2e10164b7ff6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_translate2d`](../../docs/core_catalog/bindings/math.lm2#L16843)

  translate existing 2d transform matrix by v vector and stores result in same matrix

  **Result:** affine transform

  **Call shape [`glms_translate2d`](../../docs/core_catalog/bindings/math.lm2#L16843):**

  ```lm2
  math\linear\cglm\glms_translate2d(input_m input_v)
  ```

  **Implementation in header:** [affine2d.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=en#line-41) · [LMX adapter: math.lm2:16826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16826)

  Source: [affine2d.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=en#line-31) · [LMX adapter: math.lm2:16826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16826) · [affine2d.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=en#line-41) · [LMX adapter: math.lm2:16826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16826)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_86988cb2dbcd8703).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_translate2d_make`](../../docs/core_catalog/bindings/math.lm2#L25924)

  creates NEW translate 2d transform matrix by v vector

  **Result:** affine transform

  **Call shape [`glms_translate2d_make`](../../docs/core_catalog/bindings/math.lm2#L25924):**

  ```lm2
  math\linear\cglm\glms_translate2d_make(input_v)
  ```

  **Implementation in header:** [affine2d.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=en#line-82) · [LMX adapter: math.lm2:25910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25910)

  Source: [affine2d.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=en#line-74) · [LMX adapter: math.lm2:25910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25910) · [affine2d.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=en#line-82) · [LMX adapter: math.lm2:25910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25910)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5c62b9eb5c544293).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_translate2d_x`](../../docs/core_catalog/bindings/math.lm2#L16753)

  translate existing 2d transform matrix by x factor

  **Result:** affine transform

  **Call shape [`glms_translate2d_x`](../../docs/core_catalog/bindings/math.lm2#L16753):**

  ```lm2
  math\linear\cglm\glms_translate2d_x(input_m input_x)
  ```

  **Implementation in header:** [affine2d.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=en#line-55) · [LMX adapter: math.lm2:16744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16744)

  Source: [affine2d.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=en#line-46) · [LMX adapter: math.lm2:16744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16744) · [affine2d.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=en#line-55) · [LMX adapter: math.lm2:16744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16744)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e55aa34951ca891d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_translate2d_y`](../../docs/core_catalog/bindings/math.lm2#L16766)

  translate existing 2d transform matrix by y factor

  **Result:** affine transform

  **Call shape [`glms_translate2d_y`](../../docs/core_catalog/bindings/math.lm2#L16766):**

  ```lm2
  math\linear\cglm\glms_translate2d_y(input_m input_y)
  ```

  **Implementation in header:** [affine2d.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=en#line-69) · [LMX adapter: math.lm2:16757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16757)

  Source: [affine2d.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=en#line-60) · [LMX adapter: math.lm2:16757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16757) · [affine2d.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=en#line-69) · [LMX adapter: math.lm2:16757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16757)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cbeaf44c40af8181).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_translate_make`](../../docs/core_catalog/bindings/math.lm2#L27766)

  creates NEW translate transform matrix by v vector

  **Result:** affine transform

  **Call shape [`glms_translate_make`](../../docs/core_catalog/bindings/math.lm2#L27766):**

  ```lm2
  math\linear\cglm\glms_translate_make(input_v)
  ```

  <a id="worked-capi_e49c93bffbd907de"></a>
  **LMX example · `glms_translate_make`**

  Collect the inputs of `glms_translate_make` in one method description.

  ```lm2
  ReadGlmsTranslateMake:
      math\linear\cglm\vec3s: v
      return: math\linear\cglm\mat4s
      run:
          return: math\linear\cglm\glms_translate_make(v)
  ```

  Calling `run` yields a `mat4s` value that another method of the same input type can receive.

  **Implementation in header:** [affine.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=en#line-52) · [LMX adapter: math.lm2:27752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27752)

  Source: [affine.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=en#line-44) · [LMX adapter: math.lm2:27752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27752) · [affine.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=en#line-52) · [LMX adapter: math.lm2:27752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27752)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e49c93bffbd907de).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_translate_x`](../../docs/core_catalog/bindings/math.lm2#L18835)

  translate existing transform matrix by x factor

  **Result:** affine transform

  **Call shape [`glms_translate_x`](../../docs/core_catalog/bindings/math.lm2#L18835):**

  ```lm2
  math\linear\cglm\glms_translate_x(input_m input_x)
  ```

  **Implementation in header:** [affine-pre.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=en#line-56) · [LMX adapter: math.lm2:18826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18826)

  Source: [affine-pre.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=en#line-47) · [LMX adapter: math.lm2:18826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18826) · [affine-pre.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=en#line-56) · [LMX adapter: math.lm2:18826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18826)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_243df55e019c91d6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_translate_y`](../../docs/core_catalog/bindings/math.lm2#L18856)

  translate existing transform matrix by y factor

  **Result:** affine transform

  **Call shape [`glms_translate_y`](../../docs/core_catalog/bindings/math.lm2#L18856):**

  ```lm2
  math\linear\cglm\glms_translate_y(input_m input_y)
  ```

  **Implementation in header:** [affine-pre.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=en#line-70) · [LMX adapter: math.lm2:18847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18847)

  Source: [affine-pre.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=en#line-61) · [LMX adapter: math.lm2:18847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18847) · [affine-pre.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=en#line-70) · [LMX adapter: math.lm2:18847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18847)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_129aaeb9b483c224).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_translate_z`](../../docs/core_catalog/bindings/math.lm2#L18877)

  translate existing transform matrix by z factor

  **Result:** affine transform

  **Call shape [`glms_translate_z`](../../docs/core_catalog/bindings/math.lm2#L18877):**

  ```lm2
  math\linear\cglm\glms_translate_z(input_m input_z)
  ```

  **Implementation in header:** [affine-pre.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=en#line-84) · [LMX adapter: math.lm2:18868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18868)

  Source: [affine-pre.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=en#line-75) · [LMX adapter: math.lm2:18868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18868) · [affine-pre.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=en#line-84) · [LMX adapter: math.lm2:18868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18868)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_85193743e88f4089).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_translated`](../../docs/core_catalog/bindings/math.lm2#L19501)

  translate existing transform matrix by v vector and stores result in same matrix

  **Result:** affine transform

  **Call shape [`glms_translated`](../../docs/core_catalog/bindings/math.lm2#L19501):**

  ```lm2
  math\linear\cglm\glms_translated(input_m input_v)
  ```

  **Implementation in header:** [affine-post.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=en#line-42) · [LMX adapter: math.lm2:19476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19476)

  Source: [affine-post.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=en#line-32) · [LMX adapter: math.lm2:19476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19476) · [affine-post.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=en#line-42) · [LMX adapter: math.lm2:19476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19476)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6e26d4ad76d05854).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_translated_x`](../../docs/core_catalog/bindings/math.lm2#L18843)

  translate existing transform matrix by x factor

  **Result:** affine transform

  **Call shape [`glms_translated_x`](../../docs/core_catalog/bindings/math.lm2#L18843):**

  ```lm2
  math\linear\cglm\glms_translated_x(input_m input_x)
  ```

  **Implementation in header:** [affine-post.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=en#line-56) · [LMX adapter: math.lm2:18826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18826)

  Source: [affine-post.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=en#line-47) · [LMX adapter: math.lm2:18826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18826) · [affine-post.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=en#line-56) · [LMX adapter: math.lm2:18826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18826)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a54bd45f8d4f5004).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_translated_y`](../../docs/core_catalog/bindings/math.lm2#L18864)

  translate existing transform matrix by y factor

  **Result:** affine transform

  **Call shape [`glms_translated_y`](../../docs/core_catalog/bindings/math.lm2#L18864):**

  ```lm2
  math\linear\cglm\glms_translated_y(input_m input_y)
  ```

  **Implementation in header:** [affine-post.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=en#line-70) · [LMX adapter: math.lm2:18847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18847)

  Source: [affine-post.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=en#line-61) · [LMX adapter: math.lm2:18847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18847) · [affine-post.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=en#line-70) · [LMX adapter: math.lm2:18847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18847)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_57c8221e2cd33fb9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_translated_z`](../../docs/core_catalog/bindings/math.lm2#L18885)

  translate existing transform matrix by z factor

  **Result:** affine transform

  **Call shape [`glms_translated_z`](../../docs/core_catalog/bindings/math.lm2#L18885):**

  ```lm2
  math\linear\cglm\glms_translated_z(input_m input_z)
  ```

  **Implementation in header:** [affine-post.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=en#line-84) · [LMX adapter: math.lm2:18868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18868)

  Source: [affine-post.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=en#line-75) · [LMX adapter: math.lm2:18868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18868) · [affine-post.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=en#line-84) · [LMX adapter: math.lm2:18868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18868)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b7783bbbafc73ef7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
