# Translation, rotation and scale

Translation, rotation and scale — the cglm library.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\linear`.

Translation, rotation and scaling build or modify a transformation matrix. Operations ending in `_to` write to a separate destination. When composing transformations, multiplication order determines the point's final position.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lm2) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8980) | Vectors, matrices, quaternions and graphics transforms. |

<a id="purpose-transforms"></a>
## Translation, rotation and scale

Affine transformations and their translation, rotation and scale components.


<a id="family-decompose"></a>
### Parameters of an existing transform

| Arguments | Meaning and use |
| --- | --- |
| `m` | Source 4 × 4 transform. |
| `t`, `r`, `s` | Decomposition outputs: translation, rotation and scale; `s` holds three scale factors. |

- [`math\linear\decompose`](../../docs/core_catalog/bindings/math.lm2#L19021)

  decompose affine transform, TODO: extract shear factors. DON'T pass projected matrix here

  **Call shape [`glm_decompose`](../../docs/core_catalog/bindings/math.lm2#L19021):**

  ```lm2
  math\linear\cglm\decompose(input_m input_t input_r input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=en#line-230)

  Source: [affine.h:219](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine.h#L219) · [affine.h:230](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine.h#L230)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ee4e3350297a7afc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\decompose_rs`](../../docs/core_catalog/bindings/math.lm2#L18665)

  decompose rotation matrix (mat4) and scale vector [Sx, Sy, Sz] DON'T pass projected matrix here

  **Call shape [`glm_decompose_rs`](../../docs/core_catalog/bindings/math.lm2#L18665):**

  ```lm2
  math\linear\cglm\decompose_rs(input_m input_r input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=en#line-190)

  Source: [affine.h:180](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine.h#L180) · [affine.h:190](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine.h#L190)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0750098ddcf7d710).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\decompose_scalev`](../../docs/core_catalog/bindings/math.lm2#L18740)

  decompose scale vector

  **Call shape [`glm_decompose_scalev`](../../docs/core_catalog/bindings/math.lm2#L18740):**

  ```lm2
  math\linear\cglm\decompose_scalev(input_m input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=en#line-158)

  Source: [affine.h:150](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine.h#L150) · [affine.h:158](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine.h#L158)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_765c65b6bb15f26e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_decompose`](../../docs/core_catalog/bindings/math.lm2#L19029)

  **Call shape [`glmc_decompose`](../../docs/core_catalog/bindings/math.lm2#L19029):**

  ```lm2
  math\linear\cglm\glmc_decompose(input_m input_t input_r input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-205)

  Source: [affine.h:102](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L102) · [affine.c:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L205)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3236caa3369e151c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_decompose_rs`](../../docs/core_catalog/bindings/math.lm2#L18672)

  **Call shape [`glmc_decompose_rs`](../../docs/core_catalog/bindings/math.lm2#L18672):**

  ```lm2
  math\linear\cglm\glmc_decompose_rs(input_m input_r input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-133)

  Source: [affine.h:98](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L98) · [affine.c:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L133)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_98925863688f663d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_decompose_scalev`](../../docs/core_catalog/bindings/math.lm2#L18746)

  **Call shape [`glmc_decompose_scalev`](../../docs/core_catalog/bindings/math.lm2#L18746):**

  ```lm2
  math\linear\cglm\glmc_decompose_scalev(input_m input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-121)

  Source: [affine.h:90](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L90) · [affine.c:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cf7337b30664a723).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_decompose`](../../docs/core_catalog/bindings/math.lm2#L20022)

  decompose affine transform, TODO: extract shear factors. DON'T pass projected matrix here

  **Call shape [`glms_decompose`](../../docs/core_catalog/bindings/math.lm2#L20022):**

  ```lm2
  math\linear\cglm\glms_decompose(input_m input_t input_r input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=en#line-194)

  Source: [affine.h:183](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine.h#L183) · [affine.h:194](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine.h#L194)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3966b093b128b866).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_decompose_rs`](../../docs/core_catalog/bindings/math.lm2#L19858)

  decompose rotation matrix (mat4) and scale vector [Sx, Sy, Sz] DON'T pass projected matrix here

  **Call shape [`glms_decompose_rs`](../../docs/core_catalog/bindings/math.lm2#L19858):**

  ```lm2
  math\linear\cglm\glms_decompose_rs(input_m input_r input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=en#line-179)

  Source: [affine.h:169](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine.h#L169) · [affine.h:179](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine.h#L179)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c354b7e8d10cf671).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_decompose_scalev`](../../docs/core_catalog/bindings/math.lm2#L13443)

  decompose scale vector

  **Result:** scale vector (Sx, Sy, Sz)

  **Call shape [`glms_decompose_scalev`](../../docs/core_catalog/bindings/math.lm2#L13443):**

  ```lm2
  math\linear\cglm\glms_decompose_scalev(input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=en#line-149)

  Source: [affine.h:141](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine.h#L141) · [affine.h:149](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine.h#L149)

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

- [`math\linear\euler`](../../docs/core_catalog/bindings/math.lm2#L21758)

  build rotation matrix from euler angles

  **Call shape [`glm_euler`](../../docs/core_catalog/bindings/math.lm2#L21758):**

  ```lm2
  math\linear\cglm\euler(input_angles input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-176)

  Source: [euler.h:168](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L168) · [euler.h:176](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L176)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5b5a142f8a83dc26).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_angles`](../../docs/core_catalog/bindings/math.lm2#L18723)

  extract euler angles (in radians) using xyz order

  **Call shape [`glm_euler_angles`](../../docs/core_catalog/bindings/math.lm2#L18723):**

  ```lm2
  math\linear\cglm\euler_angles(input_m input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-100)

  Source: [euler.h:92](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L92) · [euler.h:100](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6e2bac74ff3f0483).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_by_order`](../../docs/core_catalog/bindings/math.lm2#L21702)

  build rotation matrix from euler angles

  **Call shape [`glm_euler_by_order`](../../docs/core_catalog/bindings/math.lm2#L21702):**

  ```lm2
  math\linear\cglm\euler_by_order(input_angles input_ord input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-382)

  Source: [euler.h:373](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L373) · [euler.h:382](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L382)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_25b0fb5a8eeaa8f2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_order`](../../docs/core_catalog/bindings/math.lm2#L10343)

  Types: enum glm_euler_seq

  **Call shape [`glm_euler_order`](../../docs/core_catalog/bindings/math.lm2#L10343):**

  ```lm2
  math\linear\cglm\euler_order(input_ord)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-88)

  Source: [euler.h:16](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L16) · [euler.h:88](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2367eaea45e994ce).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_xyz`](../../docs/core_catalog/bindings/math.lm2#L21765)

  build rotation matrix from euler angles

  **Call shape [`glm_euler_xyz`](../../docs/core_catalog/bindings/math.lm2#L21765):**

  ```lm2
  math\linear\cglm\euler_xyz(input_angles input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-138)

  Source: [euler.h:130](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L130) · [euler.h:138](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cd73a15c2f8d075c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_xzy`](../../docs/core_catalog/bindings/math.lm2#L21772)

  build rotation matrix from euler angles

  **Call shape [`glm_euler_xzy`](../../docs/core_catalog/bindings/math.lm2#L21772):**

  ```lm2
  math\linear\cglm\euler_xzy(input_angles input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-188)

  Source: [euler.h:180](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L180) · [euler.h:188](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L188)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3151f28edabae23f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_yxz`](../../docs/core_catalog/bindings/math.lm2#L21779)

  build rotation matrix from euler angles

  **Call shape [`glm_euler_yxz`](../../docs/core_catalog/bindings/math.lm2#L21779):**

  ```lm2
  math\linear\cglm\euler_yxz(input_angles input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-227)

  Source: [euler.h:219](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L219) · [euler.h:227](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L227)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d61e19178f28b2ac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_yzx`](../../docs/core_catalog/bindings/math.lm2#L21786)

  build rotation matrix from euler angles

  **Call shape [`glm_euler_yzx`](../../docs/core_catalog/bindings/math.lm2#L21786):**

  ```lm2
  math\linear\cglm\euler_yzx(input_angles input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-266)

  Source: [euler.h:258](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L258) · [euler.h:266](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L266)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f12ffc562ae2e325).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_zxy`](../../docs/core_catalog/bindings/math.lm2#L21793)

  build rotation matrix from euler angles

  **Call shape [`glm_euler_zxy`](../../docs/core_catalog/bindings/math.lm2#L21793):**

  ```lm2
  math\linear\cglm\euler_zxy(input_angles input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-305)

  Source: [euler.h:297](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L297) · [euler.h:305](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L305)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_134aadb293e1d4c4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_zyx`](../../docs/core_catalog/bindings/math.lm2#L21800)

  build rotation matrix from euler angles

  **Call shape [`glm_euler_zyx`](../../docs/core_catalog/bindings/math.lm2#L21800):**

  ```lm2
  math\linear\cglm\euler_zyx(input_angles input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=en#line-343)

  Source: [euler.h:335](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L335) · [euler.h:343](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L343)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3d5f2c6009e708c3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\rotate`](../../docs/core_catalog/bindings/math.lm2#L18462)

  rotate existing transform matrix around given axis by angle at ORIGIN (0,0,0)

  **Call shape [`glm_rotate`](../../docs/core_catalog/bindings/math.lm2#L18462):**

  ```lm2
  math\linear\cglm\rotate(input_m input_angle input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-pre.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-236)

  Source: [affine-pre.h:209](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L209) · [affine-pre.h:236](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L236)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_674e797456f0faf7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\rotate2d`](../../docs/core_catalog/bindings/math.lm2#L16713)

  rotate existing 2d transform matrix around Z axis by angle and store result in same matrix

  **Call shape [`glm_rotate2d`](../../docs/core_catalog/bindings/math.lm2#L16713):**

  ```lm2
  math\linear\cglm\rotate2d(input_m input_angle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine2d.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-218)

  Source: [affine2d.h:209](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L209) · [affine2d.h:218](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L218)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f9961a304b5c67f7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\rotate2d_make`](../../docs/core_catalog/bindings/math.lm2#L16720)

  creates NEW rotation matrix by angle around Z axis

  **Call shape [`glm_rotate2d_make`](../../docs/core_catalog/bindings/math.lm2#L16720):**

  ```lm2
  math\linear\cglm\rotate2d_make(input_m input_angle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine2d.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-190)

  Source: [affine2d.h:182](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L182) · [affine2d.h:190](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L190)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3010c38543d4eac7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\rotate2d_to`](../../docs/core_catalog/bindings/math.lm2#L16837)

  rotate existing 2d transform matrix around Z axis by angle and store result in dest

  **Call shape [`glm_rotate2d_to`](../../docs/core_catalog/bindings/math.lm2#L16837):**

  ```lm2
  math\linear\cglm\rotate2d_to(input_m input_angle input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine2d.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-246)

  Source: [affine2d.h:236](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L236) · [affine2d.h:246](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L246)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ca370cce394b41f2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\rotate_at`](../../docs/core_catalog/bindings/math.lm2#L18856)

  rotate existing transform around given axis by angle at given pivot point (rotation center)

  **Call shape [`glm_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L18856):**

  ```lm2
  math\linear\cglm\rotate_at(input_m input_pivot input_angle input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-pre.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-253)

  Source: [affine-pre.h:242](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L242) · [affine-pre.h:253](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L253)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_260c78ee7f12c095).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L18865)

  creates NEW rotation matrix by angle and axis at given point

  **Call shape [`glm_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L18865):**

  ```lm2
  math\linear\cglm\rotate_atm(input_m input_pivot input_angle input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-pre.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-278)

  Source: [affine-pre.h:263](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L263) · [affine-pre.h:278](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L278)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_994e77361ae3db02).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\rotate_make`](../../docs/core_catalog/bindings/math.lm2#L18470)

  creates NEW rotation matrix by angle and axis

  **Call shape [`glm_rotate_make`](../../docs/core_catalog/bindings/math.lm2#L18470):**

  ```lm2
  math\linear\cglm\rotate_make(input_m input_angle input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=en#line-128)

  Source: [affine.h:117](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine.h#L117) · [affine.h:128](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine.h#L128)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b1ec7a8aa41339ef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\rotate_x`](../../docs/core_catalog/bindings/math.lm2#L17824)

  rotate existing transform matrix around X axis by angle and store result in dest

  **Call shape [`glm_rotate_x`](../../docs/core_catalog/bindings/math.lm2#L17824):**

  ```lm2
  math\linear\cglm\rotate_x(input_m input_angle input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-pre.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-144)

  Source: [affine-pre.h:134](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L134) · [affine-pre.h:144](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L144)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8e8c1251aace1671).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\rotate_y`](../../docs/core_catalog/bindings/math.lm2#L17832)

  rotate existing transform matrix around Y axis by angle and store result in dest

  **Call shape [`glm_rotate_y`](../../docs/core_catalog/bindings/math.lm2#L17832):**

  ```lm2
  math\linear\cglm\rotate_y(input_m input_angle input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-pre.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-169)

  Source: [affine-pre.h:159](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L159) · [affine-pre.h:169](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L169)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_45dfe06757905527).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\rotate_z`](../../docs/core_catalog/bindings/math.lm2#L17840)

  rotate existing transform matrix around Z axis by angle and store result in dest

  **Call shape [`glm_rotate_z`](../../docs/core_catalog/bindings/math.lm2#L17840):**

  ```lm2
  math\linear\cglm\rotate_z(input_m input_angle input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-pre.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-194)

  Source: [affine-pre.h:184](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L184) · [affine-pre.h:194](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L194)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4b7f12150a81bf3d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\rotated`](../../docs/core_catalog/bindings/math.lm2#L18478)

  rotate existing transform matrix around given axis by angle

  **Call shape [`glm_rotated`](../../docs/core_catalog/bindings/math.lm2#L18478):**

  ```lm2
  math\linear\cglm\rotated(input_m input_angle input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-post.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=en#line-201)

  Source: [affine-post.h:190](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-post.h#L190) · [affine-post.h:201](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-post.h#L201)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_848fc83c8915ade9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\rotated2d`](../../docs/core_catalog/bindings/math.lm2#L16727)

  rotate existing transform matrix by angle

  **Call shape [`glm_rotated2d`](../../docs/core_catalog/bindings/math.lm2#L16727):**

  ```lm2
  math\linear\cglm\rotated2d(input_m input_angle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine2d-post.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=en#line-76)

  Source: [affine2d-post.h:66](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d-post.h#L66) · [affine2d-post.h:76](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d-post.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_604e23129874b13a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\rotated_at`](../../docs/core_catalog/bindings/math.lm2#L18874)

  rotate existing transform around given axis by angle at given pivot point (rotation center)

  **Call shape [`glm_rotated_at`](../../docs/core_catalog/bindings/math.lm2#L18874):**

  ```lm2
  math\linear\cglm\rotated_at(input_m input_pivot input_angle input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-post.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=en#line-220)

  Source: [affine-post.h:207](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-post.h#L207) · [affine-post.h:220](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-post.h#L220)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c8cd8e0db8076921).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\rotated_x`](../../docs/core_catalog/bindings/math.lm2#L17848)

  rotate existing transform matrix around X axis by angle and store result in dest

  **Call shape [`glm_rotated_x`](../../docs/core_catalog/bindings/math.lm2#L17848):**

  ```lm2
  math\linear\cglm\rotated_x(input_m input_angle input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-post.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=en#line-121)

  Source: [affine-post.h:109](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-post.h#L109) · [affine-post.h:121](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-post.h#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ced4a3765ba1660c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\rotated_y`](../../docs/core_catalog/bindings/math.lm2#L17856)

  rotate existing transform matrix around Y axis by angle and store result in dest

  **Call shape [`glm_rotated_y`](../../docs/core_catalog/bindings/math.lm2#L17856):**

  ```lm2
  math\linear\cglm\rotated_y(input_m input_angle input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-post.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=en#line-148)

  Source: [affine-post.h:136](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-post.h#L136) · [affine-post.h:148](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-post.h#L148)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4c082ad52be71356).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\rotated_z`](../../docs/core_catalog/bindings/math.lm2#L17864)

  rotate existing transform matrix around Z axis by angle and store result in dest

  **Call shape [`glm_rotated_z`](../../docs/core_catalog/bindings/math.lm2#L17864):**

  ```lm2
  math\linear\cglm\rotated_z(input_m input_angle input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-post.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=en#line-175)

  Source: [affine-post.h:163](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-post.h#L163) · [affine-post.h:175](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-post.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e7c3f3854b4b6eec).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\spin`](../../docs/core_catalog/bindings/math.lm2#L18486)

  rotate existing transform matrix around given axis by angle around self (doesn't affected by position)

  **Call shape [`glm_spin`](../../docs/core_catalog/bindings/math.lm2#L18486):**

  ```lm2
  math\linear\cglm\spin(input_m input_angle input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-pre.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-298)

  Source: [affine-pre.h:288](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L288) · [affine-pre.h:298](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L298)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f188d36ef0d6a7e4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\spinned`](../../docs/core_catalog/bindings/math.lm2#L18494)

  rotate existing transform matrix around given axis by angle around self (doesn't affected by position)

  **Call shape [`glm_spinned`](../../docs/core_catalog/bindings/math.lm2#L18494):**

  ```lm2
  math\linear\cglm\spinned(input_m input_angle input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-post.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=en#line-241)

  Source: [affine-post.h:230](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-post.h#L230) · [affine-post.h:241](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-post.h#L241)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_79f97dce923f2325).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_euler`](../../docs/core_catalog/bindings/math.lm2#L21806)

  **Call shape [`glmc_euler`](../../docs/core_catalog/bindings/math.lm2#L21806):**

  ```lm2
  math\linear\cglm\glmc_euler(input_angles input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [euler.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-19)

  Source: [euler.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/euler.h#L22) · [euler.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/euler.c#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_24490ebfaa3b79b8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_euler_angles`](../../docs/core_catalog/bindings/math.lm2#L18729)

  **Call shape [`glmc_euler_angles`](../../docs/core_catalog/bindings/math.lm2#L18729):**

  ```lm2
  math\linear\cglm\glmc_euler_angles(input_m input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [euler.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-13)

  Source: [euler.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/euler.h#L18) · [euler.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/euler.c#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7bb82a22e4078e6d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_euler_by_order`](../../docs/core_catalog/bindings/math.lm2#L21689)

  **Call shape [`glmc_euler_by_order`](../../docs/core_catalog/bindings/math.lm2#L21689):**

  ```lm2
  math\linear\cglm\glmc_euler_by_order(input_angles input_axis input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [euler.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-61)

  Source: [euler.h:50](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/euler.h#L50) · [euler.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/euler.c#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_13687b33e6dd1e01).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_euler_xyz`](../../docs/core_catalog/bindings/math.lm2#L21812)

  **Call shape [`glmc_euler_xyz`](../../docs/core_catalog/bindings/math.lm2#L21812):**

  ```lm2
  math\linear\cglm\glmc_euler_xyz(input_angles input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [euler.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-25)

  Source: [euler.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/euler.h#L26) · [euler.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/euler.c#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3b94690fd3109323).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_euler_xzy`](../../docs/core_catalog/bindings/math.lm2#L21818)

  **Call shape [`glmc_euler_xzy`](../../docs/core_catalog/bindings/math.lm2#L21818):**

  ```lm2
  math\linear\cglm\glmc_euler_xzy(input_angles input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [euler.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-43)

  Source: [euler.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/euler.h#L38) · [euler.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/euler.c#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7cf29b3cc93f5966).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_euler_yxz`](../../docs/core_catalog/bindings/math.lm2#L21824)

  **Call shape [`glmc_euler_yxz`](../../docs/core_catalog/bindings/math.lm2#L21824):**

  ```lm2
  math\linear\cglm\glmc_euler_yxz(input_angles input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [euler.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-55)

  Source: [euler.h:46](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/euler.h#L46) · [euler.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/euler.c#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_089e817ecfbdadfd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_euler_yzx`](../../docs/core_catalog/bindings/math.lm2#L21830)

  **Call shape [`glmc_euler_yzx`](../../docs/core_catalog/bindings/math.lm2#L21830):**

  ```lm2
  math\linear\cglm\glmc_euler_yzx(input_angles input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [euler.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-49)

  Source: [euler.h:42](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/euler.h#L42) · [euler.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/euler.c#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7e5c23f59835ffd5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_euler_zxy`](../../docs/core_catalog/bindings/math.lm2#L21836)

  **Call shape [`glmc_euler_zxy`](../../docs/core_catalog/bindings/math.lm2#L21836):**

  ```lm2
  math\linear\cglm\glmc_euler_zxy(input_angles input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [euler.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-37)

  Source: [euler.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/euler.h#L34) · [euler.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/euler.c#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c9743ec23174a74f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_euler_zyx`](../../docs/core_catalog/bindings/math.lm2#L21842)

  **Call shape [`glmc_euler_zyx`](../../docs/core_catalog/bindings/math.lm2#L21842):**

  ```lm2
  math\linear\cglm\glmc_euler_zyx(input_angles input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [euler.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=en#line-31)

  Source: [euler.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/euler.h#L30) · [euler.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/euler.c#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_687f287b1d6a5af8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_rotate`](../../docs/core_catalog/bindings/math.lm2#L18426)

  **Call shape [`glmc_rotate`](../../docs/core_catalog/bindings/math.lm2#L18426):**

  ```lm2
  math\linear\cglm\glmc_rotate(input_m input_angle input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-97)

  Source: [affine.h:74](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L74) · [affine.c:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_504c959727116bc2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_rotate2d`](../../docs/core_catalog/bindings/math.lm2#L16700)

  **Call shape [`glmc_rotate2d`](../../docs/core_catalog/bindings/math.lm2#L16700):**

  ```lm2
  math\linear\cglm\glmc_rotate2d(input_m input_angle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine2d.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=en#line-73)

  Source: [affine2d.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine2d.h#L58) · [affine2d.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine2d.c#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b7fde0eb18d3f0bd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_rotate2d_make`](../../docs/core_catalog/bindings/math.lm2#L16706)

  **Call shape [`glmc_rotate2d_make`](../../docs/core_catalog/bindings/math.lm2#L16706):**

  ```lm2
  math\linear\cglm\glmc_rotate2d_make(input_m input_angle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine2d.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=en#line-67)

  Source: [affine2d.h:54](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine2d.h#L54) · [affine2d.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine2d.c#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9c8bcac42bcc748a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_rotate2d_to`](../../docs/core_catalog/bindings/math.lm2#L16829)

  **Call shape [`glmc_rotate2d_to`](../../docs/core_catalog/bindings/math.lm2#L16829):**

  ```lm2
  math\linear\cglm\glmc_rotate2d_to(input_m input_angle input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine2d.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=en#line-79)

  Source: [affine2d.h:62](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine2d.h#L62) · [affine2d.c:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine2d.c#L79)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d229b74c5f2ac8a3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L18831)

  **Call shape [`glmc_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L18831):**

  ```lm2
  math\linear\cglm\glmc_rotate_at(input_m input_pivot input_angle input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-103)

  Source: [affine.h:78](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L78) · [affine.c:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L103)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_808010da50ff98e3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L18839)

  **Call shape [`glmc_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L18839):**

  ```lm2
  math\linear\cglm\glmc_rotate_atm(input_m input_pivot input_angle input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-109)

  Source: [affine.h:82](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L82) · [affine.c:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L109)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6e9a2e88d2151de5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_rotate_make`](../../docs/core_catalog/bindings/math.lm2#L18433)

  **Call shape [`glmc_rotate_make`](../../docs/core_catalog/bindings/math.lm2#L18433):**

  ```lm2
  math\linear\cglm\glmc_rotate_make(input_m input_angle input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-91)

  Source: [affine.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L70) · [affine.c:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1963a26a41ea9ba4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_rotate_x`](../../docs/core_catalog/bindings/math.lm2#L17876)

  **Call shape [`glmc_rotate_x`](../../docs/core_catalog/bindings/math.lm2#L17876):**

  ```lm2
  math\linear\cglm\glmc_rotate_x(input_m input_rad input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-73)

  Source: [affine.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L58) · [affine.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f3e1eb07abd48f16).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_rotate_y`](../../docs/core_catalog/bindings/math.lm2#L17883)

  **Call shape [`glmc_rotate_y`](../../docs/core_catalog/bindings/math.lm2#L17883):**

  ```lm2
  math\linear\cglm\glmc_rotate_y(input_m input_rad input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-79)

  Source: [affine.h:62](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L62) · [affine.c:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L79)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0c57e5bc4feafa26).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_rotate_z`](../../docs/core_catalog/bindings/math.lm2#L17890)

  **Call shape [`glmc_rotate_z`](../../docs/core_catalog/bindings/math.lm2#L17890):**

  ```lm2
  math\linear\cglm\glmc_rotate_z(input_m input_rad input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-85)

  Source: [affine.h:66](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L66) · [affine.c:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_448f311b0c170f38).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_rotated`](../../docs/core_catalog/bindings/math.lm2#L18440)

  **Call shape [`glmc_rotated`](../../docs/core_catalog/bindings/math.lm2#L18440):**

  ```lm2
  math\linear\cglm\glmc_rotated(input_m input_angle input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-187)

  Source: [affine.h:140](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L140) · [affine.c:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L187)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2d7ee7b4be4a50c5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_rotated_at`](../../docs/core_catalog/bindings/math.lm2#L18847)

  **Call shape [`glmc_rotated_at`](../../docs/core_catalog/bindings/math.lm2#L18847):**

  ```lm2
  math\linear\cglm\glmc_rotated_at(input_m input_pivot input_angle input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-193)

  Source: [affine.h:144](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L144) · [affine.c:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L193)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2c7bc5e0d695c0cb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_rotated_x`](../../docs/core_catalog/bindings/math.lm2#L17802)

  **Call shape [`glmc_rotated_x`](../../docs/core_catalog/bindings/math.lm2#L17802):**

  ```lm2
  math\linear\cglm\glmc_rotated_x(input_m input_angle input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-169)

  Source: [affine.h:128](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L128) · [affine.c:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L169)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e7f55c5a33a8f718).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_rotated_y`](../../docs/core_catalog/bindings/math.lm2#L17809)

  **Call shape [`glmc_rotated_y`](../../docs/core_catalog/bindings/math.lm2#L17809):**

  ```lm2
  math\linear\cglm\glmc_rotated_y(input_m input_angle input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-175)

  Source: [affine.h:132](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L132) · [affine.c:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1131a1cd357db59a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_rotated_z`](../../docs/core_catalog/bindings/math.lm2#L17816)

  **Call shape [`glmc_rotated_z`](../../docs/core_catalog/bindings/math.lm2#L17816):**

  ```lm2
  math\linear\cglm\glmc_rotated_z(input_m input_angle input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-181)

  Source: [affine.h:136](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L136) · [affine.c:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L181)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_faa3770f45edd9cc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_spin`](../../docs/core_catalog/bindings/math.lm2#L18447)

  **Call shape [`glmc_spin`](../../docs/core_catalog/bindings/math.lm2#L18447):**

  ```lm2
  math\linear\cglm\glmc_spin(input_m input_angle input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-115)

  Source: [affine.h:86](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L86) · [affine.c:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L115)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_53088fc0066ffbd7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_spinned`](../../docs/core_catalog/bindings/math.lm2#L18454)

  **Call shape [`glmc_spinned`](../../docs/core_catalog/bindings/math.lm2#L18454):**

  ```lm2
  math\linear\cglm\glmc_spinned(input_m input_angle input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-199)

  Source: [affine.h:148](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L148) · [affine.c:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L199)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_00ba0b6d639fe725).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_angles`](../../docs/core_catalog/bindings/math.lm2#L13450)

  extract euler angles (in radians) using xyz order

  **Result:** angles vector [x, y, z]

  **Call shape [`glms_euler_angles`](../../docs/core_catalog/bindings/math.lm2#L13450):**

  ```lm2
  math\linear\cglm\glms_euler_angles(input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-52)

  Source: [euler.h:44](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L44) · [euler.h:52](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_03bd77ff589b850d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_by_order`](../../docs/core_catalog/bindings/math.lm2#L23208)

  build rotation matrix from euler angles

  **Result:** rotation matrix

  **Call shape [`glms_euler_by_order`](../../docs/core_catalog/bindings/math.lm2#L23208):**

  ```lm2
  math\linear\cglm\glms_euler_by_order(input_angles input_ord)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-152)

  Source: [euler.h:143](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L143) · [euler.h:152](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L152)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f1e22124add70ee9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_xyz`](../../docs/core_catalog/bindings/math.lm2#L27775)

  build rotation matrix from euler angles

  **Result:** rotation matrix

  **Call shape [`glms_euler_xyz`](../../docs/core_catalog/bindings/math.lm2#L27775):**

  ```lm2
  math\linear\cglm\glms_euler_xyz(input_angles)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-66)

  Source: [euler.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L58) · [euler.h:66](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8aa101906f5ff035).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_xzy`](../../docs/core_catalog/bindings/math.lm2#L27782)

  build rotation matrix from euler angles

  **Result:** rotation matrix

  **Call shape [`glms_euler_xzy`](../../docs/core_catalog/bindings/math.lm2#L27782):**

  ```lm2
  math\linear\cglm\glms_euler_xzy(input_angles)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-80)

  Source: [euler.h:72](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L72) · [euler.h:80](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_487f4d552ff46034).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_yxz`](../../docs/core_catalog/bindings/math.lm2#L27789)

  build rotation matrix from euler angles

  **Result:** rotation matrix

  **Call shape [`glms_euler_yxz`](../../docs/core_catalog/bindings/math.lm2#L27789):**

  ```lm2
  math\linear\cglm\glms_euler_yxz(input_angles)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-95)

  Source: [euler.h:87](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L87) · [euler.h:95](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_404231bc66f827bc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_yzx`](../../docs/core_catalog/bindings/math.lm2#L27796)

  build rotation matrix from euler angles

  **Result:** rotation matrix

  **Call shape [`glms_euler_yzx`](../../docs/core_catalog/bindings/math.lm2#L27796):**

  ```lm2
  math\linear\cglm\glms_euler_yzx(input_angles)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-109)

  Source: [euler.h:101](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L101) · [euler.h:109](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L109)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2f5e3d9d504a6c62).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_zxy`](../../docs/core_catalog/bindings/math.lm2#L27803)

  build rotation matrix from euler angles

  **Result:** rotation matrix

  **Call shape [`glms_euler_zxy`](../../docs/core_catalog/bindings/math.lm2#L27803):**

  ```lm2
  math\linear\cglm\glms_euler_zxy(input_angles)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-123)

  Source: [euler.h:115](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L115) · [euler.h:123](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L123)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1d25f7221f4843e6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_zyx`](../../docs/core_catalog/bindings/math.lm2#L27810)

  build rotation matrix from euler angles

  **Result:** rotation matrix

  **Call shape [`glms_euler_zyx`](../../docs/core_catalog/bindings/math.lm2#L27810):**

  ```lm2
  math\linear\cglm\glms_euler_zyx(input_angles)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [euler.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=en#line-137)

  Source: [euler.h:129](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L129) · [euler.h:137](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L137)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4dca3d499e2d8e29).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_rotate`](../../docs/core_catalog/bindings/math.lm2#L19786)

  rotate existing transform matrix around given axis by angle

  **Result:** affine transform

  **Call shape [`glms_rotate`](../../docs/core_catalog/bindings/math.lm2#L19786):**

  ```lm2
  math\linear\cglm\glms_rotate(input_m input_angle input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-pre.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=en#line-147)

  Source: [affine-pre.h:137](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-pre.h#L137) · [affine-pre.h:147](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-pre.h#L147)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_79c1de3a9c9c3825).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_rotate2d`](../../docs/core_catalog/bindings/math.lm2#L17100)

  rotate existing 2d transform matrix around given axis by angle

  **Result:** affine transform

  **Call shape [`glms_rotate2d`](../../docs/core_catalog/bindings/math.lm2#L17100):**

  ```lm2
  math\linear\cglm\glms_rotate2d(input_m input_angle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine2d.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=en#line-158)

  Source: [affine2d.h:149](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine2d.h#L149) · [affine2d.h:158](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine2d.h#L158)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1761efb7885599e9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_rotate2d_make`](../../docs/core_catalog/bindings/math.lm2#L9247)

  creates NEW 2d rotation matrix by angle and axis

  **Result:** affine transform

  **Call shape [`glms_rotate2d_make`](../../docs/core_catalog/bindings/math.lm2#L9247):**

  ```lm2
  math\linear\cglm\glms_rotate2d_make(input_angle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine2d.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=en#line-143)

  Source: [affine2d.h:133](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine2d.h#L133) · [affine2d.h:143](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine2d.h#L143)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3acabfab1c23df1f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_rotate2d_to`](../../docs/core_catalog/bindings/math.lm2#L17108)

  rotate existing 2d transform matrix around given axis by angle

  **Result:** affine transform

  **Call shape [`glms_rotate2d_to`](../../docs/core_catalog/bindings/math.lm2#L17108):**

  ```lm2
  math\linear\cglm\glms_rotate2d_to(input_m input_angle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine2d.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=en#line-172)

  Source: [affine2d.h:163](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine2d.h#L163) · [affine2d.h:172](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine2d.h#L172)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0d3c88112b76ab2d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L19959)

  rotate existing transform around given axis by angle at given pivot point (rotation center)

  **Result:** affine transform

  **Call shape [`glms_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L19959):**

  ```lm2
  math\linear\cglm\glms_rotate_at(input_m input_pivot input_angle input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-pre.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=en#line-164)

  Source: [affine-pre.h:152](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-pre.h#L152) · [affine-pre.h:164](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-pre.h#L164)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6d1bf53f7ceb2572).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L23178)

  creates NEW rotation matrix by angle and axis at given point

  **Result:** affine transform

  **Call shape [`glms_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L23178):**

  ```lm2
  math\linear\cglm\glms_rotate_atm(input_pivot input_angle input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=en#line-135)

  Source: [affine.h:120](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine.h#L120) · [affine.h:135](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8d03a608364ab0b2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_rotate_make`](../../docs/core_catalog/bindings/math.lm2#L14968)

  creates NEW rotation matrix by angle and axis

  **Result:** affine transform

  **Call shape [`glms_rotate_make`](../../docs/core_catalog/bindings/math.lm2#L14968):**

  ```lm2
  math\linear\cglm\glms_rotate_make(input_angle input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=en#line-114)

  Source: [affine.h:103](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine.h#L103) · [affine.h:114](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_abc30726c7edb673).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_rotate_x`](../../docs/core_catalog/bindings/math.lm2#L19159)

  rotate existing transform matrix around X axis by angle and store result in dest

  **Result:** rotated matrix

  **Call shape [`glms_rotate_x`](../../docs/core_catalog/bindings/math.lm2#L19159):**

  ```lm2
  math\linear\cglm\glms_rotate_x(input_m input_angle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-pre.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=en#line-99)

  Source: [affine-pre.h:89](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-pre.h#L89) · [affine-pre.h:99](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-pre.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_640cac6493bc0d69).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_rotate_y`](../../docs/core_catalog/bindings/math.lm2#L19167)

  rotate existing transform matrix around Y axis by angle and store result in dest

  **Result:** rotated matrix

  **Call shape [`glms_rotate_y`](../../docs/core_catalog/bindings/math.lm2#L19167):**

  ```lm2
  math\linear\cglm\glms_rotate_y(input_m input_angle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-pre.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=en#line-115)

  Source: [affine-pre.h:105](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-pre.h#L105) · [affine-pre.h:115](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-pre.h#L115)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4ad2dadf2660013d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_rotate_z`](../../docs/core_catalog/bindings/math.lm2#L19175)

  rotate existing transform matrix around Z axis by angle and store result in dest

  **Result:** rotated matrix

  **Call shape [`glms_rotate_z`](../../docs/core_catalog/bindings/math.lm2#L19175):**

  ```lm2
  math\linear\cglm\glms_rotate_z(input_m input_angle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-pre.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=en#line-131)

  Source: [affine-pre.h:121](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-pre.h#L121) · [affine-pre.h:131](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-pre.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7dce83d7b211f764).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_rotated`](../../docs/core_catalog/bindings/math.lm2#L19795)

  rotate existing transform matrix around given axis by angle

  **Result:** affine transform

  **Call shape [`glms_rotated`](../../docs/core_catalog/bindings/math.lm2#L19795):**

  ```lm2
  math\linear\cglm\glms_rotated(input_m input_angle input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-post.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=en#line-147)

  Source: [affine-post.h:137](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-post.h#L137) · [affine-post.h:147](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-post.h#L147)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5f4738b9e1ffee8c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_rotated_at`](../../docs/core_catalog/bindings/math.lm2#L19969)

  rotate existing transform around given axis by angle at given pivot point (rotation center)

  **Result:** affine transform

  **Call shape [`glms_rotated_at`](../../docs/core_catalog/bindings/math.lm2#L19969):**

  ```lm2
  math\linear\cglm\glms_rotated_at(input_m input_pivot input_angle input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-post.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=en#line-164)

  Source: [affine-post.h:152](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-post.h#L152) · [affine-post.h:164](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-post.h#L164)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f78dacd289a42016).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_rotated_x`](../../docs/core_catalog/bindings/math.lm2#L19183)

  rotate existing transform matrix around X axis by angle and store result in dest

  **Result:** rotated matrix

  **Call shape [`glms_rotated_x`](../../docs/core_catalog/bindings/math.lm2#L19183):**

  ```lm2
  math\linear\cglm\glms_rotated_x(input_m input_angle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-post.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=en#line-99)

  Source: [affine-post.h:89](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-post.h#L89) · [affine-post.h:99](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-post.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_95cb96c9ffc1b0a5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_rotated_y`](../../docs/core_catalog/bindings/math.lm2#L19191)

  rotate existing transform matrix around Y axis by angle and store result in dest

  **Result:** rotated matrix

  **Call shape [`glms_rotated_y`](../../docs/core_catalog/bindings/math.lm2#L19191):**

  ```lm2
  math\linear\cglm\glms_rotated_y(input_m input_angle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-post.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=en#line-115)

  Source: [affine-post.h:105](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-post.h#L105) · [affine-post.h:115](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-post.h#L115)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fccbb0076ad6baf4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_rotated_z`](../../docs/core_catalog/bindings/math.lm2#L19199)

  rotate existing transform matrix around Z axis by angle and store result in dest

  **Result:** rotated matrix

  **Call shape [`glms_rotated_z`](../../docs/core_catalog/bindings/math.lm2#L19199):**

  ```lm2
  math\linear\cglm\glms_rotated_z(input_m input_angle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-post.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=en#line-131)

  Source: [affine-post.h:121](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-post.h#L121) · [affine-post.h:131](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-post.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7e3d114dbc78b828).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_spin`](../../docs/core_catalog/bindings/math.lm2#L19804)

  rotate existing transform matrix around given axis by angle around self (doesn't affected by position)

  **Result:** affine transform

  **Call shape [`glms_spin`](../../docs/core_catalog/bindings/math.lm2#L19804):**

  ```lm2
  math\linear\cglm\glms_spin(input_m input_angle input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-pre.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=en#line-179)

  Source: [affine-pre.h:169](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-pre.h#L169) · [affine-pre.h:179](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-pre.h#L179)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_26a958d89488bff9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_spinned`](../../docs/core_catalog/bindings/math.lm2#L19813)

  rotate existing transform matrix around given axis by angle around self (doesn't affected by position)

  **Result:** affine transform

  **Call shape [`glms_spinned`](../../docs/core_catalog/bindings/math.lm2#L19813):**

  ```lm2
  math\linear\cglm\glms_spinned(input_m input_angle input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-post.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=en#line-179)

  Source: [affine-post.h:169](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-post.h#L169) · [affine-post.h:179](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-post.h#L179)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0071dd236521fa80).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

<a id="family-composition"></a>
### Composing and inverting transforms

| Arguments | Meaning and use |
| --- | --- |
| `m1`, `m2` | 4 × 4 transforms multiplied in the order `m1 × m2`. |
| `dest` | Destination matrix; `glms_*` returns a structure by value. |
| `mat`, `m` | Matrix to invert in place. Fast rigid-transform forms expect rotation and translation. |

- [`math\linear\inv_tr`](../../docs/core_catalog/bindings/math.lm2#L13202)

  inverse orthonormal rotation + translation matrix (ridig-body)

  **Upstream example:**

  ```c
  X = | R  T |   X' = | R' -R'T |
      | 0  1 |        | 0     1 |
  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`glm_inv_tr`](../../docs/core_catalog/bindings/math.lm2#L13202):**

  ```lm2
  math\linear\cglm\inv_tr(input_mat)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-mat.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-mat.h&lang=en#line-167)

  Source: [affine-mat.h:155](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-mat.h#L155) · [affine-mat.h:167](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-mat.h#L167)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_19e57f9925f5bc06).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\mul`](../../docs/core_catalog/bindings/math.lm2#L13003)

  this is similar to glm_mat4_mul but specialized to affine transform

  **Call shape [`glm_mul`](../../docs/core_catalog/bindings/math.lm2#L13003):**

  ```lm2
  math\linear\cglm\mul(input_m1 input_m2 input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-mat.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-mat.h&lang=en#line-56)

  Source: [affine-mat.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-mat.h#L38) · [affine-mat.h:56](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-mat.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_abb128b2e2eccbd4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\mul_rot`](../../docs/core_catalog/bindings/math.lm2#L13011)

  this is similar to glm_mat4_mul but specialized to affine transform

  **Call shape [`glm_mul_rot`](../../docs/core_catalog/bindings/math.lm2#L13011):**

  ```lm2
  math\linear\cglm\mul_rot(input_m1 input_m2 input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-mat.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-mat.h&lang=en#line-116)

  Source: [affine-mat.h:98](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-mat.h#L98) · [affine-mat.h:116](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-mat.h#L116)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8b22350a52c100b7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_inv_tr`](../../docs/core_catalog/bindings/math.lm2#L13186)

  **Call shape [`glmc_inv_tr`](../../docs/core_catalog/bindings/math.lm2#L13186):**

  ```lm2
  math\linear\cglm\glmc_inv_tr(input_mat)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-223)

  Source: [affine.h:162](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L162) · [affine.c:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L223)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a0b5fd4429197724).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_mul`](../../docs/core_catalog/bindings/math.lm2#L12980)

  affine-mat

  **Call shape [`glmc_mul`](../../docs/core_catalog/bindings/math.lm2#L12980):**

  ```lm2
  math\linear\cglm\glmc_mul(input_m1 input_m2 input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-211)

  Source: [affine.h:150](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L150) · [affine.h:154](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L154)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_467db865ea87fa70).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_mul_rot`](../../docs/core_catalog/bindings/math.lm2#L12987)

  **Call shape [`glmc_mul_rot`](../../docs/core_catalog/bindings/math.lm2#L12987):**

  ```lm2
  math\linear\cglm\glmc_mul_rot(input_m1 input_m2 input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-217)

  Source: [affine.h:158](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L158) · [affine.c:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L217)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d60c1167076b0276).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_inv_tr`](../../docs/core_catalog/bindings/math.lm2#L13375)

  inverse orthonormal rotation + translation matrix (ridig-body)

  **Result:** destination matrix

  **Upstream example:**

  ```c
  X = | R  T |   X' = | R' -R'T |
      | 0  1 |        | 0     1 |
  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`glms_inv_tr`](../../docs/core_catalog/bindings/math.lm2#L13375):**

  ```lm2
  math\linear\cglm\glms_inv_tr(input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-mat.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-mat.h&lang=en#line-86)

  Source: [affine-mat.h:73](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-mat.h#L73) · [affine-mat.h:86](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-mat.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4d67d01b3093a633).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mul`](../../docs/core_catalog/bindings/math.lm2#L13399)

  this is similar to glms_mat4_mul but specialized to affine transform

  **Result:** destination matrix

  **Call shape [`glms_mul`](../../docs/core_catalog/bindings/math.lm2#L13399):**

  ```lm2
  math\linear\cglm\glms_mul(input_m1 input_m2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-mat.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-mat.h&lang=en#line-43)

  Source: [affine-mat.h:25](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-mat.h#L25) · [affine-mat.h:43](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-mat.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b3d8c2fae79ca6db).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mul_rot`](../../docs/core_catalog/bindings/math.lm2#L13407)

  this is similar to glm_mat4_mul but specialized to affine transform

  **Result:** destination matrix

  **Call shape [`glms_mul_rot`](../../docs/core_catalog/bindings/math.lm2#L13407):**

  ```lm2
  math\linear\cglm\glms_mul_rot(input_m1 input_m2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-mat.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-mat.h&lang=en#line-67)

  Source: [affine-mat.h:49](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-mat.h#L49) · [affine-mat.h:67](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-mat.h#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9694c76070b73a7d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

<a id="family-scaling"></a>
### Scaling

| Arguments | Meaning and use |
| --- | --- |
| `m` | Transform matrix; `scale` modifies it in place and `scale_make` constructs a scale matrix. |
| `v`, `s` | `v` specifies per-axis scaling (two or three components); `s` applies one scale to all axes. |
| `dest` | Separate destination in `_to` forms; `glms_*` returns the matrix by value. |

- [`math\linear\scale`](../../docs/core_catalog/bindings/math.lm2#L18788)

  scales existing transform matrix by v vector and stores result in same matrix

  **Call shape [`glm_scale`](../../docs/core_catalog/bindings/math.lm2#L18788):**

  ```lm2
  math\linear\cglm\scale(input_m input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=en#line-99)

  Source: [affine.h:90](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine.h#L90) · [affine.h:99](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_53c148b2166e98da).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\scale2d`](../../docs/core_catalog/bindings/math.lm2#L16950)

  scales existing 2d transform matrix by v vector and stores result in same matrix

  **Call shape [`glm_scale2d`](../../docs/core_catalog/bindings/math.lm2#L16950):**

  ```lm2
  math\linear\cglm\scale2d(input_m input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine2d.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-153)

  Source: [affine2d.h:144](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L144) · [affine2d.h:153](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L153)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_af764a2fede23380).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\scale2d_make`](../../docs/core_catalog/bindings/math.lm2#L16957)

  creates NEW 2d scale matrix by v vector

  **Call shape [`glm_scale2d_make`](../../docs/core_catalog/bindings/math.lm2#L16957):**

  ```lm2
  math\linear\cglm\scale2d_make(input_m input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine2d.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-138)

  Source: [affine2d.h:130](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L130) · [affine2d.h:138](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f612b2ae40f1dfd9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\scale2d_to`](../../docs/core_catalog/bindings/math.lm2#L17013)

  scale existing 2d transform matrix by v vector and store result in dest

  **Call shape [`glm_scale2d_to`](../../docs/core_catalog/bindings/math.lm2#L17013):**

  ```lm2
  math\linear\cglm\scale2d_to(input_m input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine2d.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-116)

  Source: [affine2d.h:106](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L106) · [affine2d.h:116](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L116)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_644c881e932eb184).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\scale2d_uni`](../../docs/core_catalog/bindings/math.lm2#L16773)

  applies uniform scale to existing 2d transform matrix v = [s, s] and stores result in same matrix

  **Call shape [`glm_scale2d_uni`](../../docs/core_catalog/bindings/math.lm2#L16773):**

  ```lm2
  math\linear\cglm\scale2d_uni(input_m input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine2d.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-172)

  Source: [affine2d.h:163](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L163) · [affine2d.h:172](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L172)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9a02c47a1c0722a2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\scale_make`](../../docs/core_catalog/bindings/math.lm2#L18795)

  creates NEW scale matrix by v vector

  **Call shape [`glm_scale_make`](../../docs/core_catalog/bindings/math.lm2#L18795):**

  ```lm2
  math\linear\cglm\scale_make(input_m input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=en#line-83)

  Source: [affine.h:75](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine.h#L75) · [affine.h:83](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1806d00676d6abb3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\scale_to`](../../docs/core_catalog/bindings/math.lm2#L18932)

  scale existing transform matrix by v vector and store result in dest

  **Call shape [`glm_scale_to`](../../docs/core_catalog/bindings/math.lm2#L18932):**

  ```lm2
  math\linear\cglm\scale_to(input_m input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=en#line-67)

  Source: [affine.h:57](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine.h#L57) · [affine.h:67](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine.h#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_aa01f282a4e5bb3d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\scale_uni`](../../docs/core_catalog/bindings/math.lm2#L17570)

  applies uniform scale to existing transform matrix v = [s, s, s] and stores result in same matrix

  **Call shape [`glm_scale_uni`](../../docs/core_catalog/bindings/math.lm2#L17570):**

  ```lm2
  math\linear\cglm\scale_uni(input_m input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=en#line-112)

  Source: [affine.h:103](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine.h#L103) · [affine.h:112](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine.h#L112)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d9e31e8b46e60768).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\scaled2d`](../../docs/core_catalog/bindings/math.lm2#L16964)

  scale existing 2d transform matrix by v vector

  **Call shape [`glm_scaled2d`](../../docs/core_catalog/bindings/math.lm2#L16964):**

  ```lm2
  math\linear\cglm\scaled2d(input_m input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine2d-post.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=en#line-102)

  Source: [affine2d-post.h:92](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d-post.h#L92) · [affine2d-post.h:102](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d-post.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_61f65cd24444f256).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\scaled2d_uni`](../../docs/core_catalog/bindings/math.lm2#L16780)

  applies uniform scale to existing 2d transform matrix v = [s, s]

  **Call shape [`glm_scaled2d_uni`](../../docs/core_catalog/bindings/math.lm2#L16780):**

  ```lm2
  math\linear\cglm\scaled2d_uni(input_m input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine2d-post.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=en#line-122)

  Source: [affine2d-post.h:112](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d-post.h#L112) · [affine2d-post.h:122](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d-post.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e36ea5fbefbd1031).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\uniscaled`](../../docs/core_catalog/bindings/math.lm2#L13039)

  returns true if matrix is uniform scaled. This is helpful for creating normal matrix.

  **Result:** boolean

  **Call shape [`glm_uniscaled`](../../docs/core_catalog/bindings/math.lm2#L13039):**

  ```lm2
  math\linear\cglm\uniscaled(input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=en#line-174)

  Source: [affine.h:164](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine.h#L164) · [affine.h:174](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine.h#L174)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7929aedc1cfbbc4a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_scale`](../../docs/core_catalog/bindings/math.lm2#L18756)

  **Call shape [`glmc_scale`](../../docs/core_catalog/bindings/math.lm2#L18756):**

  ```lm2
  math\linear\cglm\glmc_scale(input_m input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-61)

  Source: [affine.h:50](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L50) · [affine.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a432ef5d8e387e80).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_scale2d`](../../docs/core_catalog/bindings/math.lm2#L16925)

  **Call shape [`glmc_scale2d`](../../docs/core_catalog/bindings/math.lm2#L16925):**

  ```lm2
  math\linear\cglm\glmc_scale2d(input_m input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine2d.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=en#line-55)

  Source: [affine2d.h:46](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine2d.h#L46) · [affine2d.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine2d.c#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_81f8ab0a30082520).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_scale2d_make`](../../docs/core_catalog/bindings/math.lm2#L16931)

  **Call shape [`glmc_scale2d_make`](../../docs/core_catalog/bindings/math.lm2#L16931):**

  ```lm2
  math\linear\cglm\glmc_scale2d_make(input_m input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine2d.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=en#line-49)

  Source: [affine2d.h:42](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine2d.h#L42) · [affine2d.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine2d.c#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2c9ed47d4995d312).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_scale2d_to`](../../docs/core_catalog/bindings/math.lm2#L16998)

  **Call shape [`glmc_scale2d_to`](../../docs/core_catalog/bindings/math.lm2#L16998):**

  ```lm2
  math\linear\cglm\glmc_scale2d_to(input_m input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine2d.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=en#line-43)

  Source: [affine2d.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine2d.h#L38) · [affine2d.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine2d.c#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0ebec7ec98570fd7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_scale2d_uni`](../../docs/core_catalog/bindings/math.lm2#L16759)

  **Call shape [`glmc_scale2d_uni`](../../docs/core_catalog/bindings/math.lm2#L16759):**

  ```lm2
  math\linear\cglm\glmc_scale2d_uni(input_m input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine2d.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=en#line-61)

  Source: [affine2d.h:50](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine2d.h#L50) · [affine2d.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine2d.c#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0236246fc67a950c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_scale_make`](../../docs/core_catalog/bindings/math.lm2#L18762)

  **Call shape [`glmc_scale_make`](../../docs/core_catalog/bindings/math.lm2#L18762):**

  ```lm2
  math\linear\cglm\glmc_scale_make(input_m input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-49)

  Source: [affine.h:42](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L42) · [affine.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_24ef697dae90c37c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_scale_to`](../../docs/core_catalog/bindings/math.lm2#L18910)

  **Call shape [`glmc_scale_to`](../../docs/core_catalog/bindings/math.lm2#L18910):**

  ```lm2
  math\linear\cglm\glmc_scale_to(input_m input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-55)

  Source: [affine.h:46](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L46) · [affine.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fe216667d0ac2873).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_scale_uni`](../../docs/core_catalog/bindings/math.lm2#L17549)

  **Call shape [`glmc_scale_uni`](../../docs/core_catalog/bindings/math.lm2#L17549):**

  ```lm2
  math\linear\cglm\glmc_scale_uni(input_m input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-67)

  Source: [affine.h:54](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L54) · [affine.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a472e6c47cfed6bd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_uniscaled`](../../docs/core_catalog/bindings/math.lm2#L13074)

  **Call shape [`glmc_uniscaled`](../../docs/core_catalog/bindings/math.lm2#L13074):**

  ```lm2
  math\linear\cglm\glmc_uniscaled(input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-127)

  Source: [affine.h:94](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L94) · [affine.c:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_195f22cde9da583d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_scale`](../../docs/core_catalog/bindings/math.lm2#L19897)

  scales existing transform matrix by v vector and stores result in same matrix

  **Result:** affine transform

  **Call shape [`glms_scale`](../../docs/core_catalog/bindings/math.lm2#L19897):**

  ```lm2
  math\linear\cglm\glms_scale(input_m input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=en#line-82)

  Source: [affine.h:72](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine.h#L72) · [affine.h:82](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fed5eb83a6784dbf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_scale2d`](../../docs/core_catalog/bindings/math.lm2#L17224)

  scales existing 2d transform matrix by v vector and stores result in same matrix

  **Result:** affine transform

  **Call shape [`glms_scale2d`](../../docs/core_catalog/bindings/math.lm2#L17224):**

  ```lm2
  math\linear\cglm\glms_scale2d(input_m input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine2d.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=en#line-112)

  Source: [affine2d.h:102](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine2d.h#L102) · [affine2d.h:112](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine2d.h#L112)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_82d880d21bb4516a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_scale2d_make`](../../docs/core_catalog/bindings/math.lm2#L26400)

  creates NEW 2d scale matrix by v vector

  **Result:** affine transform

  **Call shape [`glms_scale2d_make`](../../docs/core_catalog/bindings/math.lm2#L26400):**

  ```lm2
  math\linear\cglm\glms_scale2d_make(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine2d.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=en#line-96)

  Source: [affine2d.h:88](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine2d.h#L88) · [affine2d.h:96](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine2d.h#L96)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f04a5aa719e6c3c2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_scale2d_uni`](../../docs/core_catalog/bindings/math.lm2#L17127)

  applies uniform scale to existing 2d transform matrix v = [s, s, s] and stores result in same matrix

  **Result:** affine transform

  **Call shape [`glms_scale2d_uni`](../../docs/core_catalog/bindings/math.lm2#L17127):**

  ```lm2
  math\linear\cglm\glms_scale2d_uni(input_m input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine2d.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=en#line-128)

  Source: [affine2d.h:118](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine2d.h#L118) · [affine2d.h:128](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine2d.h#L128)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_85a6d8baf3b65bf6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_scale_make`](../../docs/core_catalog/bindings/math.lm2#L28317)

  creates NEW scale matrix by v vector

  **Result:** affine transform

  **Call shape [`glms_scale_make`](../../docs/core_catalog/bindings/math.lm2#L28317):**

  ```lm2
  math\linear\cglm\glms_scale_make(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=en#line-66)

  Source: [affine.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine.h#L58) · [affine.h:66](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5f169d768f25403c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_scale_uni`](../../docs/core_catalog/bindings/math.lm2#L19224)

  applies uniform scale to existing transform matrix v = [s, s, s] and stores result in same matrix

  **Result:** affine transform

  **Call shape [`glms_scale_uni`](../../docs/core_catalog/bindings/math.lm2#L19224):**

  ```lm2
  math\linear\cglm\glms_scale_uni(input_m input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=en#line-98)

  Source: [affine.h:88](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine.h#L88) · [affine.h:98](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine.h#L98)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_04121f8d10bfe9b5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_uniscaled`](../../docs/core_catalog/bindings/math.lm2#L13418)

  returns true if matrix is uniform scaled. This is helpful for creating normal matrix.

  **Result:** boolean

  **Call shape [`glms_uniscaled`](../../docs/core_catalog/bindings/math.lm2#L13418):**

  ```lm2
  math\linear\cglm\glms_uniscaled(input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=en#line-165)

  Source: [affine.h:155](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine.h#L155) · [affine.h:165](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine.h#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0cfef64aeab8a4a4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

<a id="family-translation"></a>
### Translation

| Arguments | Meaning and use |
| --- | --- |
| `m` | A 4 × 4 matrix (3 × 3 for 2D forms), extended with translation or filled by `_make`. |
| `v`, `x`, `y`, `z` | Translation vector or its component along the selected axis. |
| `dest`, `to` | Separate destination. Forms without one modify `m`; `glms_*` returns a matrix by value. |

- [`math\linear\translate`](../../docs/core_catalog/bindings/math.lm2#L18802)

  translate existing transform matrix by v vector and stores result in same matrix

  **Call shape [`glm_translate`](../../docs/core_catalog/bindings/math.lm2#L18802):**

  ```lm2
  math\linear\cglm\translate(input_m input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-pre.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-43)

  Source: [affine-pre.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L34) · [affine-pre.h:43](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6d6eba2295d625e1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\translate2d`](../../docs/core_catalog/bindings/math.lm2#L16971)

  translate existing 2d transform matrix by v vector and stores result in same matrix

  **Call shape [`glm_translate2d`](../../docs/core_catalog/bindings/math.lm2#L16971):**

  ```lm2
  math\linear\cglm\translate2d(input_m input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine2d.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-41)

  Source: [affine2d.h:32](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L32) · [affine2d.h:41](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bf53858322cb7a59).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\translate2d_make`](../../docs/core_catalog/bindings/math.lm2#L16978)

  creates NEW translate 2d transform matrix by v vector

  **Call shape [`glm_translate2d_make`](../../docs/core_catalog/bindings/math.lm2#L16978):**

  ```lm2
  math\linear\cglm\translate2d_make(input_m input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine2d.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-100)

  Source: [affine2d.h:92](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L92) · [affine2d.h:100](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c32cb9303e1c645a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\translate2d_to`](../../docs/core_catalog/bindings/math.lm2#L17021)

  translate existing 2d transform matrix by v vector and store result in dest

  **Call shape [`glm_translate2d_to`](../../docs/core_catalog/bindings/math.lm2#L17021):**

  ```lm2
  math\linear\cglm\translate2d_to(input_m input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine2d.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-59)

  Source: [affine2d.h:47](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L47) · [affine2d.h:59](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e2f67c42317f5a28).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\translate2d_x`](../../docs/core_catalog/bindings/math.lm2#L16791)

  translate existing 2d transform matrix by x factor

  **Call shape [`glm_translate2d_x`](../../docs/core_catalog/bindings/math.lm2#L16791):**

  ```lm2
  math\linear\cglm\translate2d_x(input_m input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine2d.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-72)

  Source: [affine2d.h:64](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L64) · [affine2d.h:72](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_12a1f0b3e72f4dd9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\translate2d_y`](../../docs/core_catalog/bindings/math.lm2#L16809)

  translate existing 2d transform matrix by y factor

  **Call shape [`glm_translate2d_y`](../../docs/core_catalog/bindings/math.lm2#L16809):**

  ```lm2
  math\linear\cglm\translate2d_y(input_m input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine2d.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=en#line-86)

  Source: [affine2d.h:78](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L78) · [affine2d.h:86](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ab024df03c027cd9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\translate_make`](../../docs/core_catalog/bindings/math.lm2#L18809)

  creates NEW translate transform matrix by v vector

  **Call shape [`glm_translate_make`](../../docs/core_catalog/bindings/math.lm2#L18809):**

  ```lm2
  math\linear\cglm\translate_make(input_m input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=en#line-52)

  Source: [affine.h:44](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine.h#L44) · [affine.h:52](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_269d58050d17e405).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\translate_to`](../../docs/core_catalog/bindings/math.lm2#L18940)

  translate existing transform matrix by v vector and store result in dest

  **Call shape [`glm_translate_to`](../../docs/core_catalog/bindings/math.lm2#L18940):**

  ```lm2
  math\linear\cglm\translate_to(input_m input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-pre.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-75)

  Source: [affine-pre.h:63](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L63) · [affine-pre.h:75](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5905c7f19f905f37).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\translate_x`](../../docs/core_catalog/bindings/math.lm2#L17587)

  translate existing transform matrix by x factor

  **Call shape [`glm_translate_x`](../../docs/core_catalog/bindings/math.lm2#L17587):**

  ```lm2
  math\linear\cglm\translate_x(input_m input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-pre.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-88)

  Source: [affine-pre.h:80](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L80) · [affine-pre.h:88](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_96053cbb0178f46e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\translate_y`](../../docs/core_catalog/bindings/math.lm2#L17611)

  translate existing transform matrix by y factor

  **Call shape [`glm_translate_y`](../../docs/core_catalog/bindings/math.lm2#L17611):**

  ```lm2
  math\linear\cglm\translate_y(input_m input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-pre.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-106)

  Source: [affine-pre.h:98](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L98) · [affine-pre.h:106](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L106)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e0309d1552b5e9b6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\translate_z`](../../docs/core_catalog/bindings/math.lm2#L17635)

  translate existing transform matrix by z factor

  **Call shape [`glm_translate_z`](../../docs/core_catalog/bindings/math.lm2#L17635):**

  ```lm2
  math\linear\cglm\translate_z(input_m input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-pre.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=en#line-124)

  Source: [affine-pre.h:116](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L116) · [affine-pre.h:124](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L124)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_869f8c2fa412b8ac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\translated`](../../docs/core_catalog/bindings/math.lm2#L18816)

  translate existing transform matrix by v vector and stores result in same matrix

  **Call shape [`glm_translated`](../../docs/core_catalog/bindings/math.lm2#L18816):**

  ```lm2
  math\linear\cglm\translated(input_m input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-post.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=en#line-44)

  Source: [affine-post.h:33](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-post.h#L33) · [affine-post.h:44](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-post.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8b77c48ea2eda439).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\translated2d`](../../docs/core_catalog/bindings/math.lm2#L16985)

  translate existing transform matrix by v vector and store result in same matrix

  **Call shape [`glm_translated2d`](../../docs/core_catalog/bindings/math.lm2#L16985):**

  ```lm2
  math\linear\cglm\translated2d(input_m input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine2d-post.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=en#line-34)

  Source: [affine2d-post.h:23](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d-post.h#L23) · [affine2d-post.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d-post.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_622923ed467b06ed).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\translated2d_x`](../../docs/core_catalog/bindings/math.lm2#L16798)

  translate existing transform matrix by x factor

  **Call shape [`glm_translated2d_x`](../../docs/core_catalog/bindings/math.lm2#L16798):**

  ```lm2
  math\linear\cglm\translated2d_x(input_m input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine2d-post.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=en#line-48)

  Source: [affine2d-post.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d-post.h#L38) · [affine2d-post.h:48](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d-post.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7bc28884ff3271e9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\translated2d_y`](../../docs/core_catalog/bindings/math.lm2#L16816)

  translate existing transform matrix by y factor

  **Call shape [`glm_translated2d_y`](../../docs/core_catalog/bindings/math.lm2#L16816):**

  ```lm2
  math\linear\cglm\translated2d_y(input_m input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine2d-post.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=en#line-62)

  Source: [affine2d-post.h:52](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d-post.h#L52) · [affine2d-post.h:62](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d-post.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f31467360826740e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\translated_to`](../../docs/core_catalog/bindings/math.lm2#L18948)

  translate existing transform matrix by v vector and store result in dest

  **Call shape [`glm_translated_to`](../../docs/core_catalog/bindings/math.lm2#L18948):**

  ```lm2
  math\linear\cglm\translated_to(input_m input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-post.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=en#line-62)

  Source: [affine-post.h:48](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-post.h#L48) · [affine-post.h:62](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-post.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a2879d0e2e9fb865).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\translated_x`](../../docs/core_catalog/bindings/math.lm2#L17594)

  translate existing transform matrix by x factor

  **Call shape [`glm_translated_x`](../../docs/core_catalog/bindings/math.lm2#L17594):**

  ```lm2
  math\linear\cglm\translated_x(input_m input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-post.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=en#line-77)

  Source: [affine-post.h:67](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-post.h#L67) · [affine-post.h:77](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-post.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cf8e2fbdadb74f6c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\translated_y`](../../docs/core_catalog/bindings/math.lm2#L17618)

  translate existing transform matrix by y factor

  **Call shape [`glm_translated_y`](../../docs/core_catalog/bindings/math.lm2#L17618):**

  ```lm2
  math\linear\cglm\translated_y(input_m input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-post.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=en#line-91)

  Source: [affine-post.h:81](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-post.h#L81) · [affine-post.h:91](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-post.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_aa5a1f8259f59dff).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\translated_z`](../../docs/core_catalog/bindings/math.lm2#L17642)

  translate existing transform matrix by z factor

  **Call shape [`glm_translated_z`](../../docs/core_catalog/bindings/math.lm2#L17642):**

  ```lm2
  math\linear\cglm\translated_z(input_m input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-post.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=en#line-105)

  Source: [affine-post.h:95](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-post.h#L95) · [affine-post.h:105](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-post.h#L105)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_aaacc16b130be81d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translate`](../../docs/core_catalog/bindings/math.lm2#L18768)

  **Call shape [`glmc_translate`](../../docs/core_catalog/bindings/math.lm2#L18768):**

  ```lm2
  math\linear\cglm\glmc_translate(input_m input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-25)

  Source: [affine.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L26) · [affine.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cc07e9b43767bd3e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translate2d`](../../docs/core_catalog/bindings/math.lm2#L16937)

  **Call shape [`glmc_translate2d`](../../docs/core_catalog/bindings/math.lm2#L16937):**

  ```lm2
  math\linear\cglm\glmc_translate2d(input_m input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine2d.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=en#line-25)

  Source: [affine2d.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine2d.h#L26) · [affine2d.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine2d.c#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1edda1cfe74a2ec9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translate2d_make`](../../docs/core_catalog/bindings/math.lm2#L16943)

  **Call shape [`glmc_translate2d_make`](../../docs/core_catalog/bindings/math.lm2#L16943):**

  ```lm2
  math\linear\cglm\glmc_translate2d_make(input_m input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine2d.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=en#line-13)

  Source: [affine2d.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine2d.h#L18) · [affine2d.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine2d.c#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9e57098fa87b3d7c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translate2d_to`](../../docs/core_catalog/bindings/math.lm2#L17005)

  **Call shape [`glmc_translate2d_to`](../../docs/core_catalog/bindings/math.lm2#L17005):**

  ```lm2
  math\linear\cglm\glmc_translate2d_to(input_m input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine2d.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=en#line-19)

  Source: [affine2d.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine2d.h#L22) · [affine2d.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine2d.c#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2448c015c737cf0d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translate2d_x`](../../docs/core_catalog/bindings/math.lm2#L16737)

  **Call shape [`glmc_translate2d_x`](../../docs/core_catalog/bindings/math.lm2#L16737):**

  ```lm2
  math\linear\cglm\glmc_translate2d_x(input_m input_to)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine2d.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=en#line-31)

  Source: [affine2d.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine2d.h#L30) · [affine2d.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine2d.c#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1abaf2af04240436).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translate2d_y`](../../docs/core_catalog/bindings/math.lm2#L16743)

  **Call shape [`glmc_translate2d_y`](../../docs/core_catalog/bindings/math.lm2#L16743):**

  ```lm2
  math\linear\cglm\glmc_translate2d_y(input_m input_to)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine2d.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=en#line-37)

  Source: [affine2d.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine2d.h#L34) · [affine2d.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine2d.c#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3650a98de0db1ae2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translate_make`](../../docs/core_catalog/bindings/math.lm2#L18774)

  **Call shape [`glmc_translate_make`](../../docs/core_catalog/bindings/math.lm2#L18774):**

  ```lm2
  math\linear\cglm\glmc_translate_make(input_m input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-13)

  Source: [affine.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L18) · [affine.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c06d15c43334fa7b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translate_to`](../../docs/core_catalog/bindings/math.lm2#L18917)

  **Call shape [`glmc_translate_to`](../../docs/core_catalog/bindings/math.lm2#L18917):**

  ```lm2
  math\linear\cglm\glmc_translate_to(input_m input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-19)

  Source: [affine.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L22) · [affine.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2c44fcfa634d90e3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translate_x`](../../docs/core_catalog/bindings/math.lm2#L17515)

  **Call shape [`glmc_translate_x`](../../docs/core_catalog/bindings/math.lm2#L17515):**

  ```lm2
  math\linear\cglm\glmc_translate_x(input_m input_to)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-31)

  Source: [affine.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L30) · [affine.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9a269feda1b43e05).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translate_y`](../../docs/core_catalog/bindings/math.lm2#L17521)

  **Call shape [`glmc_translate_y`](../../docs/core_catalog/bindings/math.lm2#L17521):**

  ```lm2
  math\linear\cglm\glmc_translate_y(input_m input_to)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-37)

  Source: [affine.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L34) · [affine.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_93989e2951d06c47).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translate_z`](../../docs/core_catalog/bindings/math.lm2#L17527)

  **Call shape [`glmc_translate_z`](../../docs/core_catalog/bindings/math.lm2#L17527):**

  ```lm2
  math\linear\cglm\glmc_translate_z(input_m input_to)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-43)

  Source: [affine.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L38) · [affine.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9ee71809b0b329ca).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translated`](../../docs/core_catalog/bindings/math.lm2#L18781)

  affine-post

  **Call shape [`glmc_translated`](../../docs/core_catalog/bindings/math.lm2#L18781):**

  ```lm2
  math\linear\cglm\glmc_translated(input_m input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-139)

  Source: [affine.h:104](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L104) · [affine.h:108](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1e6670757ec7485a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translated_to`](../../docs/core_catalog/bindings/math.lm2#L18924)

  **Call shape [`glmc_translated_to`](../../docs/core_catalog/bindings/math.lm2#L18924):**

  ```lm2
  math\linear\cglm\glmc_translated_to(input_m input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-145)

  Source: [affine.h:112](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L112) · [affine.c:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c99153b3189874a9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translated_x`](../../docs/core_catalog/bindings/math.lm2#L17580)

  **Call shape [`glmc_translated_x`](../../docs/core_catalog/bindings/math.lm2#L17580):**

  ```lm2
  math\linear\cglm\glmc_translated_x(input_m input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-151)

  Source: [affine.h:116](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L116) · [affine.c:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3d8a343d7b275064).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translated_y`](../../docs/core_catalog/bindings/math.lm2#L17604)

  **Call shape [`glmc_translated_y`](../../docs/core_catalog/bindings/math.lm2#L17604):**

  ```lm2
  math\linear\cglm\glmc_translated_y(input_m input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-157)

  Source: [affine.h:120](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L120) · [affine.c:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L157)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c543366b2ec1334c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translated_z`](../../docs/core_catalog/bindings/math.lm2#L17628)

  **Call shape [`glmc_translated_z`](../../docs/core_catalog/bindings/math.lm2#L17628):**

  ```lm2
  math\linear\cglm\glmc_translated_z(input_m input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [affine.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=en#line-163)

  Source: [affine.h:124](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L124) · [affine.c:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L163)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_153af0186915b98a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_translate`](../../docs/core_catalog/bindings/math.lm2#L19905)

  translate existing transform matrix by v vector and stores result in same matrix

  **Result:** affine transform

  **Call shape [`glms_translate`](../../docs/core_catalog/bindings/math.lm2#L19905):**

  ```lm2
  math\linear\cglm\glms_translate(input_m input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-pre.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=en#line-42)

  Source: [affine-pre.h:32](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-pre.h#L32) · [affine-pre.h:42](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-pre.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d01a2e10164b7ff6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_translate2d`](../../docs/core_catalog/bindings/math.lm2#L17232)

  translate existing 2d transform matrix by v vector and stores result in same matrix

  **Result:** affine transform

  **Call shape [`glms_translate2d`](../../docs/core_catalog/bindings/math.lm2#L17232):**

  ```lm2
  math\linear\cglm\glms_translate2d(input_m input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine2d.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=en#line-41)

  Source: [affine2d.h:31](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine2d.h#L31) · [affine2d.h:41](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine2d.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_86988cb2dbcd8703).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_translate2d_make`](../../docs/core_catalog/bindings/math.lm2#L26407)

  creates NEW translate 2d transform matrix by v vector

  **Result:** affine transform

  **Call shape [`glms_translate2d_make`](../../docs/core_catalog/bindings/math.lm2#L26407):**

  ```lm2
  math\linear\cglm\glms_translate2d_make(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine2d.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=en#line-82)

  Source: [affine2d.h:74](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine2d.h#L74) · [affine2d.h:82](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine2d.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5c62b9eb5c544293).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_translate2d_x`](../../docs/core_catalog/bindings/math.lm2#L17140)

  translate existing 2d transform matrix by x factor

  **Result:** affine transform

  **Call shape [`glms_translate2d_x`](../../docs/core_catalog/bindings/math.lm2#L17140):**

  ```lm2
  math\linear\cglm\glms_translate2d_x(input_m input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine2d.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=en#line-55)

  Source: [affine2d.h:46](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine2d.h#L46) · [affine2d.h:55](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine2d.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e55aa34951ca891d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_translate2d_y`](../../docs/core_catalog/bindings/math.lm2#L17153)

  translate existing 2d transform matrix by y factor

  **Result:** affine transform

  **Call shape [`glms_translate2d_y`](../../docs/core_catalog/bindings/math.lm2#L17153):**

  ```lm2
  math\linear\cglm\glms_translate2d_y(input_m input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine2d.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=en#line-69)

  Source: [affine2d.h:60](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine2d.h#L60) · [affine2d.h:69](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine2d.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cbeaf44c40af8181).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_translate_make`](../../docs/core_catalog/bindings/math.lm2#L28324)

  creates NEW translate transform matrix by v vector

  **Result:** affine transform

  **Call shape [`glms_translate_make`](../../docs/core_catalog/bindings/math.lm2#L28324):**

  ```lm2
  math\linear\cglm\glms_translate_make(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=en#line-52)

  Source: [affine.h:44](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine.h#L44) · [affine.h:52](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e49c93bffbd907de).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_translate_x`](../../docs/core_catalog/bindings/math.lm2#L19237)

  translate existing transform matrix by x factor

  **Result:** affine transform

  **Call shape [`glms_translate_x`](../../docs/core_catalog/bindings/math.lm2#L19237):**

  ```lm2
  math\linear\cglm\glms_translate_x(input_m input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-pre.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=en#line-56)

  Source: [affine-pre.h:47](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-pre.h#L47) · [affine-pre.h:56](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-pre.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_243df55e019c91d6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_translate_y`](../../docs/core_catalog/bindings/math.lm2#L19258)

  translate existing transform matrix by y factor

  **Result:** affine transform

  **Call shape [`glms_translate_y`](../../docs/core_catalog/bindings/math.lm2#L19258):**

  ```lm2
  math\linear\cglm\glms_translate_y(input_m input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-pre.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=en#line-70)

  Source: [affine-pre.h:61](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-pre.h#L61) · [affine-pre.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-pre.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_129aaeb9b483c224).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_translate_z`](../../docs/core_catalog/bindings/math.lm2#L19279)

  translate existing transform matrix by z factor

  **Result:** affine transform

  **Call shape [`glms_translate_z`](../../docs/core_catalog/bindings/math.lm2#L19279):**

  ```lm2
  math\linear\cglm\glms_translate_z(input_m input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-pre.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=en#line-84)

  Source: [affine-pre.h:75](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-pre.h#L75) · [affine-pre.h:84](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-pre.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_85193743e88f4089).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_translated`](../../docs/core_catalog/bindings/math.lm2#L19913)

  translate existing transform matrix by v vector and stores result in same matrix

  **Result:** affine transform

  **Call shape [`glms_translated`](../../docs/core_catalog/bindings/math.lm2#L19913):**

  ```lm2
  math\linear\cglm\glms_translated(input_m input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-post.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=en#line-42)

  Source: [affine-post.h:32](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-post.h#L32) · [affine-post.h:42](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-post.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6e26d4ad76d05854).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_translated_x`](../../docs/core_catalog/bindings/math.lm2#L19245)

  translate existing transform matrix by x factor

  **Result:** affine transform

  **Call shape [`glms_translated_x`](../../docs/core_catalog/bindings/math.lm2#L19245):**

  ```lm2
  math\linear\cglm\glms_translated_x(input_m input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-post.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=en#line-56)

  Source: [affine-post.h:47](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-post.h#L47) · [affine-post.h:56](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-post.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a54bd45f8d4f5004).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_translated_y`](../../docs/core_catalog/bindings/math.lm2#L19266)

  translate existing transform matrix by y factor

  **Result:** affine transform

  **Call shape [`glms_translated_y`](../../docs/core_catalog/bindings/math.lm2#L19266):**

  ```lm2
  math\linear\cglm\glms_translated_y(input_m input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-post.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=en#line-70)

  Source: [affine-post.h:61](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-post.h#L61) · [affine-post.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-post.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_57c8221e2cd33fb9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_translated_z`](../../docs/core_catalog/bindings/math.lm2#L19287)

  translate existing transform matrix by z factor

  **Result:** affine transform

  **Call shape [`glms_translated_z`](../../docs/core_catalog/bindings/math.lm2#L19287):**

  ```lm2
  math\linear\cglm\glms_translated_z(input_m input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [affine-post.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=en#line-84)

  Source: [affine-post.h:75](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-post.h#L75) · [affine-post.h:84](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-post.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b7783bbbafc73ef7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
