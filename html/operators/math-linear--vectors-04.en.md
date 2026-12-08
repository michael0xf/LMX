# Vectors — 4

Vectors — the cglm, libfixmatrix and linmath.h libraries.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\linear`.

Vector operations are grouped by component count. `dot` returns a scalar; three-dimensional `cross` returns a cross product, while its two-dimensional form returns `a₀b₁ − a₁b₀`. The `glm_`, `glmc_` and `glms_` variants provide different forms of the same interface families.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| linmath.h | [Help](../../docs/core_catalog/bindings/base_linmath.help.lm2) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L34179) | Small float vector, matrix and quaternion operations. |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lm2) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8980) | Vectors, matrices, quaternions and graphics transforms. |
| libfixmatrix | [Help](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lm2) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L33366) | Small matrices, vectors and quaternions built on libfixmath Q16.16 values. |

<a id="purpose-vectors"></a>
## Vectors

Vector components, arithmetic, norms, directions and products.


<a id="family-v3"></a>
### Three-component vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v`, `src` | Input 3-component vectors (`vec3`). Array forms of `normalize` and `clamp` modify the vector in place; `glms_*` returns a value. |
| `dest`, `r` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |
| `from`, `to`, `t`, `edge`, `edge0`, `edge1` | Interpolation endpoints and parameter `t`; `edge`, `edge0`, `edge1` specify `step`/`smoothstep` thresholds. |
| `n`, `eta`, `angle`, `axis` | For reflection, `n` is the normal; for refraction, `eta` is the refractive-index ratio. `angle` is in radians and `axis` specifies the rotation axis. |
| `dst`, `len`, `mask` | `pack`/`unpack` converts `len` vectors between array and structure representations into `dst`; `mask` selects components for `swizzle`. |

- [`math\linear\glms_vec3_add`](../../docs/core_catalog/bindings/math.lm2#L27631)

  **Call shape [`glms_vec3_add`](../../docs/core_catalog/bindings/math.lm2#L27631):**

  ```lm2
  math\linear\cglm\glms_vec3_add(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-279)

  Source: [vec3.h:279](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L279) · [vec3.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L273)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_afdb952dac1fb0ff).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_add](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L27549)

  **Call shape [`glms_vec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L27549):**

  ```lm2
  math\linear\cglm\glms_vec3_addadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-416)

  Source: [vec3.h:416](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L416) · [vec3.h:410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L410)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_93d42598e56a4cb4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_addadd](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_adds`](../../docs/core_catalog/bindings/math.lm2#L23036)

  **Call shape [`glms_vec3_adds`](../../docs/core_catalog/bindings/math.lm2#L23036):**

  ```lm2
  math\linear\cglm\glms_vec3_adds(input_a input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-294)

  Source: [vec3.h:294](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L294) · [vec3.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L288)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e44afc3af439d13b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_adds](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L27556)

  **Call shape [`glms_vec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L27556):**

  ```lm2
  math\linear\cglm\glms_vec3_addsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-528)

  Source: [vec3.h:528](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L528) · [vec3.h:522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L522)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a95ede110c75f4ae).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_addsub](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_angle`](../../docs/core_catalog/bindings/math.lm2#L27727)

  **Call shape [`glms_vec3_angle`](../../docs/core_catalog/bindings/math.lm2#L27727):**

  ```lm2
  math\linear\cglm\glms_vec3_angle(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-676)

  Source: [vec3.h:676](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L676) · [vec3.h:669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L669)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5db5ce77f628c708).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_angle](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_broadcast`](../../docs/core_catalog/bindings/math.lm2#L10190)

  **Call shape [`glms_vec3_broadcast`](../../docs/core_catalog/bindings/math.lm2#L10190):**

  ```lm2
  math\linear\cglm\glms_vec3_broadcast(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3-ext.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-56)

  Source: [vec3-ext.h:56](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3-ext.h#L56) · [vec3-ext.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3-ext.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5100b4fe2335be03).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec3_center`](../../docs/core_catalog/bindings/math.lm2#L27637)

  **Call shape [`glms_vec3_center`](../../docs/core_catalog/bindings/math.lm2#L27637):**

  ```lm2
  math\linear\cglm\glms_vec3_center(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-755)

  Source: [vec3.h:755](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L755) · [vec3.h:749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L749)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_120f9129ee425b8a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_center](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L23140)

  **Call shape [`glms_vec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L23140):**

  ```lm2
  math\linear\cglm\glms_vec3_clamp(input_v input_minVal input_maxVal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-841)

  Source: [vec3.h:841](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L841) · [vec3.h:836](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L836)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_640795a74f8dcace).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_clamp](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_cross`](../../docs/core_catalog/bindings/math.lm2#L27643)

  **Call shape [`glms_vec3_cross`](../../docs/core_catalog/bindings/math.lm2#L27643):**

  ```lm2
  math\linear\cglm\glms_vec3_cross(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-645)

  Source: [vec3.h:645](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L645) · [vec3.h:639](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L639)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fa0160b6c55fd47a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cross product](https://en.wikipedia.org/wiki/Cross_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_cross](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_crossn`](../../docs/core_catalog/bindings/math.lm2#L27651)

  **Call shape [`glms_vec3_crossn`](../../docs/core_catalog/bindings/math.lm2#L27651):**

  ```lm2
  math\linear\cglm\glms_vec3_crossn(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-660)

  Source: [vec3.h:660](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L660) · [vec3.h:654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L654)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_724967542cf61c90).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cross product](https://en.wikipedia.org/wiki/Cross_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_crossn](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_distance`](../../docs/core_catalog/bindings/math.lm2#L27735)

  **Call shape [`glms_vec3_distance`](../../docs/core_catalog/bindings/math.lm2#L27735):**

  ```lm2
  math\linear\cglm\glms_vec3_distance(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-770)

  Source: [vec3.h:770](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L770) · [vec3.h:764](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L764)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_961cbe84d96fb96a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_distance](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L27743)

  **Call shape [`glms_vec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L27743):**

  ```lm2
  math\linear\cglm\glms_vec3_distance2(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-783)

  Source: [vec3.h:783](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L783) · [vec3.h:777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L777)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2e16dfcf331dc195).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_distance2](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_div`](../../docs/core_catalog/bindings/math.lm2#L27657)

  **Call shape [`glms_vec3_div`](../../docs/core_catalog/bindings/math.lm2#L27657):**

  ```lm2
  math\linear\cglm\glms_vec3_div(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-384)

  Source: [vec3.h:384](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L384) · [vec3.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L378)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_14dfac36459d4640).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_div](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_divs`](../../docs/core_catalog/bindings/math.lm2#L23043)

  **Call shape [`glms_vec3_divs`](../../docs/core_catalog/bindings/math.lm2#L23043):**

  ```lm2
  math\linear\cglm\glms_vec3_divs(input_a input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-399)

  Source: [vec3.h:399](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L399) · [vec3.h:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L393)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2b49517fc0b7d023).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_divs](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_dot`](../../docs/core_catalog/bindings/math.lm2#L27751)

  **Call shape [`glms_vec3_dot`](../../docs/core_catalog/bindings/math.lm2#L27751):**

  ```lm2
  math\linear\cglm\glms_vec3_dot(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-197)

  Source: [vec3.h:197](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L197) · [vec3.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L190)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8d2765ee91a77e5d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Dot product](https://en.wikipedia.org/wiki/Dot_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_dot](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_eq`](../../docs/core_catalog/bindings/math.lm2#L23088)

  **Call shape [`glms_vec3_eq`](../../docs/core_catalog/bindings/math.lm2#L23088):**

  ```lm2
  math\linear\cglm\glms_vec3_eq(input_v input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3-ext.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-84)

  Source: [vec3-ext.h:84](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3-ext.h#L84) · [vec3-ext.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3-ext.h#L79)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_759f5512c85df775).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec3_eq_all`](../../docs/core_catalog/bindings/math.lm2#L28248)

  **Call shape [`glms_vec3_eq_all`](../../docs/core_catalog/bindings/math.lm2#L28248):**

  ```lm2
  math\linear\cglm\glms_vec3_eq_all(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3-ext.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-107)

  Source: [vec3-ext.h:107](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3-ext.h#L107) · [vec3-ext.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3-ext.h#L103)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_700dacd478f41fb0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec3_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L23096)

  **Call shape [`glms_vec3_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L23096):**

  ```lm2
  math\linear\cglm\glms_vec3_eq_eps(input_v input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3-ext.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-96)

  Source: [vec3-ext.h:96](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3-ext.h#L96) · [vec3-ext.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3-ext.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1b989948a0c2cdad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L27700)

  **Call shape [`glms_vec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L27700):**

  ```lm2
  math\linear\cglm\glms_vec3_eqv(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3-ext.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-119)

  Source: [vec3-ext.h:119](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3-ext.h#L119) · [vec3-ext.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3-ext.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fb89d349ea7e326b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec3_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L27708)

  **Call shape [`glms_vec3_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L27708):**

  ```lm2
  math\linear\cglm\glms_vec3_eqv_eps(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3-ext.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-131)

  Source: [vec3-ext.h:131](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3-ext.h#L131) · [vec3-ext.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3-ext.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e3667479674c32d4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec3_faceforward`](../../docs/core_catalog/bindings/math.lm2#L28148)

  **Call shape [`glms_vec3_faceforward`](../../docs/core_catalog/bindings/math.lm2#L28148):**

  ```lm2
  math\linear\cglm\glms_vec3_faceforward(input_n input_v input_nref)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:1091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1091)

  Source: [vec3.h:1091](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L1091) · [vec3.h:1084](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L1084)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b03dd6e40d302667).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_faceforward](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_fill`](../../docs/core_catalog/bindings/math.lm2#L10195)

  **Call shape [`glms_vec3_fill`](../../docs/core_catalog/bindings/math.lm2#L10195):**

  ```lm2
  math\linear\cglm\glms_vec3_fill(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3-ext.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-70)

  Source: [vec3-ext.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3-ext.h#L70) · [vec3-ext.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3-ext.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7d0075b8edd381e7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec3_flipsign`](../../docs/core_catalog/bindings/math.lm2#L28190)

  **Call shape [`glms_vec3_flipsign`](../../docs/core_catalog/bindings/math.lm2#L28190):**

  ```lm2
  math\linear\cglm\glms_vec3_flipsign(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-605)

  Source: [vec3.h:605](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L605) · [vec3.h:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L600)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c2ef8bda19c8ad00).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_flipsign](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_floor`](../../docs/core_catalog/bindings/math.lm2#L28196)

  **Call shape [`glms_vec3_floor`](../../docs/core_catalog/bindings/math.lm2#L28196):**

  ```lm2
  math\linear\cglm\glms_vec3_floor(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3-ext.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-245)

  Source: [vec3-ext.h:245](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3-ext.h#L245) · [vec3-ext.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3-ext.h#L240)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_22aa4d62ce82de7b).

  **Further reading:** [DevDocs: floor (related C operation)](https://devdocs.io/c/numeric/math/floor) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec3_fract`](../../docs/core_catalog/bindings/math.lm2#L28201)

  **Call shape [`glms_vec3_fract`](../../docs/core_catalog/bindings/math.lm2#L28201):**

  ```lm2
  math\linear\cglm\glms_vec3_fract(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3-ext.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-231)

  Source: [vec3-ext.h:231](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3-ext.h#L231) · [vec3-ext.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3-ext.h#L226)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b5c74962a3cf112c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec3_hadd`](../../docs/core_catalog/bindings/math.lm2#L28273)

  **Call shape [`glms_vec3_hadd`](../../docs/core_catalog/bindings/math.lm2#L28273):**

  ```lm2
  math\linear\cglm\glms_vec3_hadd(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3-ext.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-307)

  Source: [vec3-ext.h:307](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3-ext.h#L307) · [vec3-ext.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3-ext.h#L302)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9843a9355c69a216).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec3_isinf`](../../docs/core_catalog/bindings/math.lm2#L28253)

  **Call shape [`glms_vec3_isinf`](../../docs/core_catalog/bindings/math.lm2#L28253):**

  ```lm2
  math\linear\cglm\glms_vec3_isinf(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3-ext.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-177)

  Source: [vec3-ext.h:177](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3-ext.h#L177) · [vec3-ext.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3-ext.h#L173)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_486e9bb8ce63947f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec3_isnan`](../../docs/core_catalog/bindings/math.lm2#L28258)

  **Call shape [`glms_vec3_isnan`](../../docs/core_catalog/bindings/math.lm2#L28258):**

  ```lm2
  math\linear\cglm\glms_vec3_isnan(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3-ext.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-165)

  Source: [vec3-ext.h:165](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3-ext.h#L165) · [vec3-ext.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3-ext.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6d4d48192e07841a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec3_isvalid`](../../docs/core_catalog/bindings/math.lm2#L28264)

  **Call shape [`glms_vec3_isvalid`](../../docs/core_catalog/bindings/math.lm2#L28264):**

  ```lm2
  math\linear\cglm\glms_vec3_isvalid(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3-ext.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-189)

  Source: [vec3-ext.h:189](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3-ext.h#L189) · [vec3-ext.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3-ext.h#L185)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8e801ef0a6731c47).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec3_lerp`](../../docs/core_catalog/bindings/math.lm2#L23354)

  **Call shape [`glms_vec3_lerp`](../../docs/core_catalog/bindings/math.lm2#L23354):**

  ```lm2
  math\linear\cglm\glms_vec3_lerp(input_from input_to input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-858)

  Source: [vec3.h:858](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L858) · [vec3.h:851](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L851)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_603fd5e3e8592841).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_lerp](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_lerpc`](../../docs/core_catalog/bindings/math.lm2#L23364)

  **Call shape [`glms_vec3_lerpc`](../../docs/core_catalog/bindings/math.lm2#L23364):**

  ```lm2
  math\linear\cglm\glms_vec3_lerpc(input_from input_to input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-876)

  Source: [vec3.h:876](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L876) · [vec3.h:869](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L869)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9463c2c6df32010b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_lerpc](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_make`](../../docs/core_catalog/bindings/math.lm2#L9162)

  **Call shape [`glms_vec3_make`](../../docs/core_catalog/bindings/math.lm2#L9162):**

  ```lm2
  math\linear\cglm\glms_vec3_make(input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:1073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1073)

  Source: [vec3.h:1073](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L1073) · [vec3.h:1068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L1068)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4aa2c8918fe88c1a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_make](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_max`](../../docs/core_catalog/bindings/math.lm2#L28278)

  **Call shape [`glms_vec3_max`](../../docs/core_catalog/bindings/math.lm2#L28278):**

  ```lm2
  math\linear\cglm\glms_vec3_max(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3-ext.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-142)

  Source: [vec3-ext.h:142](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3-ext.h#L142) · [vec3-ext.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3-ext.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_56b8bc3ed632cc2e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L27563)

  **Call shape [`glms_vec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L27563):**

  ```lm2
  math\linear\cglm\glms_vec3_maxadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-480)

  Source: [vec3.h:480](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L480) · [vec3.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L474)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_948406e9b939550e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_maxadd](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L27570)

  **Call shape [`glms_vec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L27570):**

  ```lm2
  math\linear\cglm\glms_vec3_maxsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-576)

  Source: [vec3.h:576](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L576) · [vec3.h:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L570)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_067adbe0b9800114).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_maxsub](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L27663)

  **Call shape [`glms_vec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L27663):**

  ```lm2
  math\linear\cglm\glms_vec3_maxv(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-796)

  Source: [vec3.h:796](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L796) · [vec3.h:790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L790)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6dd1b0411a0f8d16).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_maxv](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_min`](../../docs/core_catalog/bindings/math.lm2#L28283)

  **Call shape [`glms_vec3_min`](../../docs/core_catalog/bindings/math.lm2#L28283):**

  ```lm2
  math\linear\cglm\glms_vec3_min(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3-ext.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-153)

  Source: [vec3-ext.h:153](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3-ext.h#L153) · [vec3-ext.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3-ext.h#L149)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b2550161eb11a13a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L27577)

  **Call shape [`glms_vec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L27577):**

  ```lm2
  math\linear\cglm\glms_vec3_minadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-496)

  Source: [vec3.h:496](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L496) · [vec3.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L490)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6597c9c3da13fd5a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_minadd](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L27584)

  **Call shape [`glms_vec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L27584):**

  ```lm2
  math\linear\cglm\glms_vec3_minsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-592)

  Source: [vec3.h:592](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L592) · [vec3.h:586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L586)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_181998fe3b5aeaf4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_minsub](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_minv`](../../docs/core_catalog/bindings/math.lm2#L27669)

  **Call shape [`glms_vec3_minv`](../../docs/core_catalog/bindings/math.lm2#L27669):**

  ```lm2
  math\linear\cglm\glms_vec3_minv(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-811)

  Source: [vec3.h:811](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L811) · [vec3.h:805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L805)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_03046bf8b525759a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_minv](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_mix`](../../docs/core_catalog/bindings/math.lm2#L23371)

  **Call shape [`glms_vec3_mix`](../../docs/core_catalog/bindings/math.lm2#L23371):**

  ```lm2
  math\linear\cglm\glms_vec3_mix(input_from input_to input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-894)

  Source: [vec3.h:894](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L894) · [vec3.h:887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L887)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_aabc04b2afaaff26).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_mix](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_mixc`](../../docs/core_catalog/bindings/math.lm2#L23381)

  **Call shape [`glms_vec3_mixc`](../../docs/core_catalog/bindings/math.lm2#L23381):**

  ```lm2
  math\linear\cglm\glms_vec3_mixc(input_from input_to input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-912)

  Source: [vec3.h:912](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L912) · [vec3.h:905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L905)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e4215b3dbae26f87).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_mixc](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_mods`](../../docs/core_catalog/bindings/math.lm2#L23108)

  **Call shape [`glms_vec3_mods`](../../docs/core_catalog/bindings/math.lm2#L23108):**

  ```lm2
  math\linear\cglm\glms_vec3_mods(input_v input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3-ext.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-260)

  Source: [vec3-ext.h:260](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3-ext.h#L260) · [vec3-ext.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3-ext.h#L255)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_23e15f500d04a4ed).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec3_mul`](../../docs/core_catalog/bindings/math.lm2#L27675)

  **Call shape [`glms_vec3_mul`](../../docs/core_catalog/bindings/math.lm2#L27675):**

  ```lm2
  math\linear\cglm\glms_vec3_mul(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-339)

  Source: [vec3.h:339](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L339) · [vec3.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L333)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1d33174bc64d1280).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_mul](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L27591)

  **Call shape [`glms_vec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L27591):**

  ```lm2
  math\linear\cglm\glms_vec3_muladd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-448)

  Source: [vec3.h:448](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L448) · [vec3.h:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L442)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_50c48be4132804bc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_muladd](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L23155)

  **Call shape [`glms_vec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L23155):**

  ```lm2
  math\linear\cglm\glms_vec3_muladds(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-464)

  Source: [vec3.h:464](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L464) · [vec3.h:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L458)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_34f9417bd4c3ed84).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_muladds](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L27598)

  **Call shape [`glms_vec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L27598):**

  ```lm2
  math\linear\cglm\glms_vec3_mulsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-544)

  Source: [vec3.h:544](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L544) · [vec3.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L538)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8ddcca4c953aa3d3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_mulsub](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L23163)

  **Call shape [`glms_vec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L23163):**

  ```lm2
  math\linear\cglm\glms_vec3_mulsubs(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-560)

  Source: [vec3.h:560](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L560) · [vec3.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L554)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_baa40c9b3c5f919f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_mulsubs](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_negate`](../../docs/core_catalog/bindings/math.lm2#L28206)

  **Call shape [`glms_vec3_negate`](../../docs/core_catalog/bindings/math.lm2#L28206):**

  ```lm2
  math\linear\cglm\glms_vec3_negate(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-618)

  Source: [vec3.h:618](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L618) · [vec3.h:613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L613)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2d731c5adf682a2e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_negate](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_norm`](../../docs/core_catalog/bindings/math.lm2#L28288)

  **Call shape [`glms_vec3_norm`](../../docs/core_catalog/bindings/math.lm2#L28288):**

  ```lm2
  math\linear\cglm\glms_vec3_norm(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-227)

  Source: [vec3.h:227](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L227) · [vec3.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L221)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fcdf0c42f11f6bb4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_norm](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L28294)

  **Call shape [`glms_vec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L28294):**

  ```lm2
  math\linear\cglm\glms_vec3_norm2(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-214)

  Source: [vec3.h:214](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L214) · [vec3.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L208)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c967c2f50ea74625).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_norm2](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L28300)

  **Call shape [`glms_vec3_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L28300):**

  ```lm2
  math\linear\cglm\glms_vec3_norm_inf(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-266)

  Source: [vec3.h:266](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L266) · [vec3.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L260)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_11c27a1ccfc645d8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_norm_inf](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_norm_one`](../../docs/core_catalog/bindings/math.lm2#L28306)

  **Call shape [`glms_vec3_norm_one`](../../docs/core_catalog/bindings/math.lm2#L28306):**

  ```lm2
  math\linear\cglm\glms_vec3_norm_one(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-247)

  Source: [vec3.h:247](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L247) · [vec3.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L241)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_447f2dc6aa913e21).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_norm_one](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_normalize`](../../docs/core_catalog/bindings/math.lm2#L28211)

  **Call shape [`glms_vec3_normalize`](../../docs/core_catalog/bindings/math.lm2#L28211):**

  ```lm2
  math\linear\cglm\glms_vec3_normalize(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-631)

  Source: [vec3.h:631](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L631) · [vec3.h:626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L626)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_80dfeaf4260e98a4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_normalize](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_one`](../../docs/core_catalog/bindings/math.lm2#L24976)

  **Call shape [`glms_vec3_one`](../../docs/core_catalog/bindings/math.lm2#L24976):**

  ```lm2
  math\linear\cglm\glms_vec3_one()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [vec3.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-181)

  Source: [vec3.h:181](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L181)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_acd7d0c799000898).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec3_ortho`](../../docs/core_catalog/bindings/math.lm2#L28217)

  **Call shape [`glms_vec3_ortho`](../../docs/core_catalog/bindings/math.lm2#L28217):**

  ```lm2
  math\linear\cglm\glms_vec3_ortho(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-825)

  Source: [vec3.h:825](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L825) · [vec3.h:820](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L820)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9aa6d663e412c42b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm: glms_vec3_ortho](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_pack`](../../docs/core_catalog/bindings/math.lm2#L23023)

  **Call shape [`glms_vec3_pack`](../../docs/core_catalog/bindings/math.lm2#L23023):**

  ```lm2
  math\linear\cglm\glms_vec3_pack(input_dst input_src input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-136)

  Source: [vec3.h:136](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L136) · [vec3.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6b9bdef2c87f24b0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_pack](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_print`](../../docs/core_catalog/bindings/math.lm2#L22848)

  **Call shape [`glms_vec3_print`](../../docs/core_catalog/bindings/math.lm2#L22848):**

  ```lm2
  math\linear\cglm\glms_vec3_print(input_vec input_ostream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [io.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-63)

  Source: [io.h:63](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/io.h#L63) · [io.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/io.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2593f727a7f0ba48).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec3_proj`](../../docs/core_catalog/bindings/math.lm2#L27681)

  **Call shape [`glms_vec3_proj`](../../docs/core_catalog/bindings/math.lm2#L27681):**

  ```lm2
  math\linear\cglm\glms_vec3_proj(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-740)

  Source: [vec3.h:740](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L740) · [vec3.h:734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L734)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_be54926ecdb05255).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_proj](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_reflect`](../../docs/core_catalog/bindings/math.lm2#L28335)

  **Call shape [`glms_vec3_reflect`](../../docs/core_catalog/bindings/math.lm2#L28335):**

  ```lm2
  math\linear\cglm\glms_vec3_reflect(input_v input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1106)

  Source: [vec3.h:1106](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L1106) · [vec3.h:1106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L1106)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6012c5d681390d3f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec3_refract`](../../docs/core_catalog/bindings/math.lm2#L23431)

  **Call shape [`glms_vec3_refract`](../../docs/core_catalog/bindings/math.lm2#L23431):**

  ```lm2
  math\linear\cglm\glms_vec3_refract(input_v input_n input_eta input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1128)

  Source: [vec3.h:1128](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L1128) · [vec3.h:1122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L1122)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6465146e9f7c047f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_refract](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_rotate`](../../docs/core_catalog/bindings/math.lm2#L23194)

  **Call shape [`glms_vec3_rotate`](../../docs/core_catalog/bindings/math.lm2#L23194):**

  ```lm2
  math\linear\cglm\glms_vec3_rotate(input_v input_angle input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-690)

  Source: [vec3.h:690](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L690) · [vec3.h:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L685)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8ca080b5dc2fc91b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_rotate](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_rotate_m3`](../../docs/core_catalog/bindings/math.lm2#L17251)

  **Call shape [`glms_vec3_rotate_m3`](../../docs/core_catalog/bindings/math.lm2#L17251):**

  ```lm2
  math\linear\cglm\glms_vec3_rotate_m3(input_m input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-725)

  Source: [vec3.h:725](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L725) · [vec3.h:719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L719)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7d382ed94a702531).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_rotate_m3](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_rotate_m4`](../../docs/core_catalog/bindings/math.lm2#L19924)

  **Call shape [`glms_vec3_rotate_m4`](../../docs/core_catalog/bindings/math.lm2#L19924):**

  ```lm2
  math\linear\cglm\glms_vec3_rotate_m4(input_m input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-710)

  Source: [vec3.h:710](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L710) · [vec3.h:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L704)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_08ba83d415aa8263).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_rotate_m4](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_scale`](../../docs/core_catalog/bindings/math.lm2#L23115)

  **Call shape [`glms_vec3_scale`](../../docs/core_catalog/bindings/math.lm2#L23115):**

  ```lm2
  math\linear\cglm\glms_vec3_scale(input_v input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-354)

  Source: [vec3.h:354](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L354) · [vec3.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L349)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_db6f55636e4ba507).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_scale](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_scale_as`](../../docs/core_catalog/bindings/math.lm2#L23123)

  **Call shape [`glms_vec3_scale_as`](../../docs/core_catalog/bindings/math.lm2#L23123):**

  ```lm2
  math\linear\cglm\glms_vec3_scale_as(input_v input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-369)

  Source: [vec3.h:369](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L369) · [vec3.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L364)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a32456939283c54b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_scale_as](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_sign`](../../docs/core_catalog/bindings/math.lm2#L28222)

  **Call shape [`glms_vec3_sign`](../../docs/core_catalog/bindings/math.lm2#L28222):**

  ```lm2
  math\linear\cglm\glms_vec3_sign(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3-ext.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-203)

  Source: [vec3-ext.h:203](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3-ext.h#L203) · [vec3-ext.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3-ext.h#L198)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4892e614cd8911e9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec3_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L23388)

  **Call shape [`glms_vec3_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L23388):**

  ```lm2
  math\linear\cglm\glms_vec3_smoothinterp(input_from input_to input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-977)

  Source: [vec3.h:977](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L977) · [vec3.h:970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L970)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_70eaabf6b9ff3238).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_smoothinterp](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L23398)

  **Call shape [`glms_vec3_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L23398):**

  ```lm2
  math\linear\cglm\glms_vec3_smoothinterpc(input_from input_to input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-995)

  Source: [vec3.h:995](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L995) · [vec3.h:988](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L988)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_63a42aaf2f26ef01).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_smoothinterpc](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L27957)

  **Call shape [`glms_vec3_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L27957):**

  ```lm2
  math\linear\cglm\glms_vec3_smoothstep(input_edge0 input_edge1 input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-959)

  Source: [vec3.h:959](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L959) · [vec3.h:952](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L952)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e1ca0db4eaead2d4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_smoothstep](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L14548)

  **Call shape [`glms_vec3_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L14548):**

  ```lm2
  math\linear\cglm\glms_vec3_smoothstep_uni(input_edge0 input_edge1 input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-943)

  Source: [vec3.h:943](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L943) · [vec3.h:936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L936)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_aeb9bc2769a9f901).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_smoothstep_uni](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_sqrt`](../../docs/core_catalog/bindings/math.lm2#L28227)

  **Call shape [`glms_vec3_sqrt`](../../docs/core_catalog/bindings/math.lm2#L28227):**

  ```lm2
  math\linear\cglm\glms_vec3_sqrt(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3-ext.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-319)

  Source: [vec3-ext.h:319](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3-ext.h#L319) · [vec3-ext.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3-ext.h#L314)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5272e17235644426).

  **Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec3_step`](../../docs/core_catalog/bindings/math.lm2#L27969)

  **Call shape [`glms_vec3_step`](../../docs/core_catalog/bindings/math.lm2#L27969):**

  ```lm2
  math\linear\cglm\glms_vec3_step(input_edge input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-927)

  Source: [vec3.h:927](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L927) · [vec3.h:921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L921)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_97a66ca75c1085ea).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_step](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_stepr`](../../docs/core_catalog/bindings/math.lm2#L23063)

  **Call shape [`glms_vec3_stepr`](../../docs/core_catalog/bindings/math.lm2#L23063):**

  ```lm2
  math\linear\cglm\glms_vec3_stepr(input_edge input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3-ext.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-292)

  Source: [vec3-ext.h:292](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3-ext.h#L292) · [vec3-ext.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3-ext.h#L286)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0aee1d251a510cc8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec3_steps`](../../docs/core_catalog/bindings/math.lm2#L14994)

  **Call shape [`glms_vec3_steps`](../../docs/core_catalog/bindings/math.lm2#L14994):**

  ```lm2
  math\linear\cglm\glms_vec3_steps(input_edge input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3-ext.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-276)

  Source: [vec3-ext.h:276](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3-ext.h#L276) · [vec3-ext.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3-ext.h#L270)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1141915c61ce4ccd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec3_sub`](../../docs/core_catalog/bindings/math.lm2#L27687)

  **Call shape [`glms_vec3_sub`](../../docs/core_catalog/bindings/math.lm2#L27687):**

  ```lm2
  math\linear\cglm\glms_vec3_sub(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-309)

  Source: [vec3.h:309](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L309) · [vec3.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L303)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f7478b4de59be2c7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_sub](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L27605)

  **Call shape [`glms_vec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L27605):**

  ```lm2
  math\linear\cglm\glms_vec3_subadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-432)

  Source: [vec3.h:432](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L432) · [vec3.h:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L426)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1f940d7137c01b67).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_subadd](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_subs`](../../docs/core_catalog/bindings/math.lm2#L23050)

  **Call shape [`glms_vec3_subs`](../../docs/core_catalog/bindings/math.lm2#L23050):**

  ```lm2
  math\linear\cglm\glms_vec3_subs(input_a input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-324)

  Source: [vec3.h:324](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L324) · [vec3.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L318)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4ece61445a085bd7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_subs](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L27612)

  **Call shape [`glms_vec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L27612):**

  ```lm2
  math\linear\cglm\glms_vec3_subsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-512)

  Source: [vec3.h:512](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L512) · [vec3.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L506)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_83971dc735e5c96a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_subsub](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_swizzle`](../../docs/core_catalog/bindings/math.lm2#L23220)

  **Call shape [`glms_vec3_swizzle`](../../docs/core_catalog/bindings/math.lm2#L23220):**

  ```lm2
  math\linear\cglm\glms_vec3_swizzle(input_v input_mask)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:1059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1059)

  Source: [vec3.h:1059](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L1059) · [vec3.h:1054](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L1054)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_417d81c980cd9d3d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_swizzle](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_unpack`](../../docs/core_catalog/bindings/math.lm2#L21391)

  **Call shape [`glms_vec3_unpack`](../../docs/core_catalog/bindings/math.lm2#L21391):**

  ```lm2
  math\linear\cglm\glms_vec3_unpack(input_dst input_src input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-153)

  Source: [vec3.h:153](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L153) · [vec3.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec3.h#L147)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e23bc4d8c721dc66).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glms_vec3_unpack](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1)

- [`math\linear\glms_vec3_zero`](../../docs/core_catalog/bindings/math.lm2#L24981)

  **Call shape [`glms_vec3_zero`](../../docs/core_catalog/bindings/math.lm2#L24981):**

  ```lm2
  math\linear\cglm\glms_vec3_zero()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [vec3.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-168)

  Source: [vec3.h:168](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L168)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b7d2a6591338e2dc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\linmath\vec3_add`](../../docs/core_catalog/bindings/math.lm2#L34668)

  **Call shape [`vec3_add`](../../docs/core_catalog/bindings/math.lm2#L34668):**

  ```lm2
  math\linear\linmath\vec3_add(input_r input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [linmath.h:71 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

  Source: [linmath.h:71](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_8837e9f7a560dfec).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec3_add](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)

- [`math\linear\vec3_dup`](../../docs/core_catalog/bindings/math.lm2#L34632)

  **Call shape [`vec3_dup`](../../docs/core_catalog/bindings/math.lm2#L34632):**

  ```lm2
  math\linear\linmath\vec3_dup(input_r input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [linmath.h:71 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

  Source: [linmath.h:71](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_a86acfcb885e9437).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec3_dup](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)

- [`math\linear\vec3_len`](../../docs/core_catalog/bindings/math.lm2#L34939)

  **Call shape [`vec3_len`](../../docs/core_catalog/bindings/math.lm2#L34939):**

  ```lm2
  math\linear\linmath\vec3_len(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [linmath.h:71 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

  Source: [linmath.h:71](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_42d5cad74d4b3777).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec3_len](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)

- [`math\linear\linmath\vec3_max`](../../docs/core_catalog/bindings/math.lm2#L34675)

  **Call shape [`vec3_max`](../../docs/core_catalog/bindings/math.lm2#L34675):**

  ```lm2
  math\linear\linmath\vec3_max(input_r input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [linmath.h:71 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

  Source: [linmath.h:71](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_125370c9e087d9bb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec3_max](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)

- [`math\linear\linmath\vec3_min`](../../docs/core_catalog/bindings/math.lm2#L34682)

  **Call shape [`vec3_min`](../../docs/core_catalog/bindings/math.lm2#L34682):**

  ```lm2
  math\linear\linmath\vec3_min(input_r input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [linmath.h:71 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

  Source: [linmath.h:71](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_cc37153428952ed4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec3_min](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)

- [`math\linear\vec3_mul_cross`](../../docs/core_catalog/bindings/math.lm2#L34689)

  **Call shape [`vec3_mul_cross`](../../docs/core_catalog/bindings/math.lm2#L34689):**

  ```lm2
  math\linear\linmath\vec3_mul_cross(input_r input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [linmath.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-74)

  Source: [linmath.h:74](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_c2c0d25870ffffef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cross product](https://en.wikipedia.org/wiki/Cross_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec3_mul_cross](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L74)

- [`math\linear\vec3_mul_inner`](../../docs/core_catalog/bindings/math.lm2#L34930)

  **Call shape [`vec3_mul_inner`](../../docs/core_catalog/bindings/math.lm2#L34930):**

  ```lm2
  math\linear\linmath\vec3_mul_inner(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [linmath.h:71 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

  Source: [linmath.h:71](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_02d076ab6e28e8e5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec3_mul_inner](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)

- [`math\linear\linmath\vec3_norm`](../../docs/core_catalog/bindings/math.lm2#L34642)

  **Call shape [`vec3_norm`](../../docs/core_catalog/bindings/math.lm2#L34642):**

  ```lm2
  math\linear\linmath\vec3_norm(input_r input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [linmath.h:71 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

  Source: [linmath.h:71](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_d08e79c165afb3f4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec3_norm](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)

- [`math\linear\linmath\vec3_reflect`](../../docs/core_catalog/bindings/math.lm2#L34708)

  **Call shape [`vec3_reflect`](../../docs/core_catalog/bindings/math.lm2#L34708):**

  ```lm2
  math\linear\linmath\vec3_reflect(input_r input_v input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [linmath.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-81)

  Source: [linmath.h:81](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_763aa2eac7af0f53).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec3_reflect](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L81)

- [`math\linear\linmath\vec3_scale`](../../docs/core_catalog/bindings/math.lm2#L34655)

  **Call shape [`vec3_scale`](../../docs/core_catalog/bindings/math.lm2#L34655):**

  ```lm2
  math\linear\linmath\vec3_scale(input_r input_v input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [linmath.h:71 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

  Source: [linmath.h:71](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_47a40462dc5b626b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec3_scale](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)

- [`math\linear\linmath\vec3_sub`](../../docs/core_catalog/bindings/math.lm2#L34696)

  **Call shape [`vec3_sub`](../../docs/core_catalog/bindings/math.lm2#L34696):**

  ```lm2
  math\linear\linmath\vec3_sub(input_r input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [linmath.h:71 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

  Source: [linmath.h:71](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_70258d73d1786e94).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec3_sub](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)

<a id="family-v4"></a>
### Four-component vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v`, `src` | Input 4-component vectors (`vec4`). Array forms of `normalize` and `clamp` modify the vector in place; `glms_*` returns a value. |
| `dest`, `r` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |
| `from`, `to`, `t`, `edge`, `edge0`, `edge1` | Interpolation endpoints and parameter `t`; `edge`, `edge0`, `edge1` specify `step`/`smoothstep` thresholds. |
| `n`, `eta` | For reflection, `n` is the normal; for refraction, `eta` is the refractive-index ratio. `angle` is in radians and `axis` specifies the rotation axis. |
| `dst`, `len`, `mask` | `pack`/`unpack` converts `len` vectors between array and structure representations into `dst`; `mask` selects components for `swizzle`. |

- [`math\linear\glms_vec4`](../../docs/core_catalog/bindings/math.lm2#L23076)

  init vec4 using vec3

  **Result:** destination

  **Call shape [`glms_vec4`](../../docs/core_catalog/bindings/math.lm2#L23076):**

  ```lm2
  math\linear\cglm\glms_vec4(input_v3 input_last)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-105)

  Source: [vec4.h:96](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L96) · [vec4.h:105](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L105)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_27f5c2b409eddfd1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_`](../../docs/core_catalog/bindings/math.lm2#L9042)

  **Call shape [`glms_vec4_`](../../docs/core_catalog/bindings/math.lm2#L9042):**

  ```lm2
  math\linear\cglm\glms_vec4_(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [applesimd.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=en#line-117) · [vec4-ext.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-56) · [vec4-ext.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-70) · [vec4-ext.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-84) · [vec4-ext.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-96) · [vec4-ext.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-107) · [vec4-ext.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-119) · [vec4-ext.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-131) · [vec4-ext.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-142) · [vec4-ext.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-153) · [vec4-ext.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-165) · [vec4-ext.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-177) · [vec4-ext.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-189) · [vec4-ext.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-203) · [vec4-ext.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-217) · [vec4-ext.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-231) · [vec4-ext.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-245) · [vec4-ext.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-260) · [vec4-ext.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-276) · [vec4-ext.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-292) · [vec4-ext.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-307) · [vec4-ext.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-319) · [vec4.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-119) · [vec4.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-133) · [vec4.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-149) · [vec4.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-164) · [vec4.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-181) · [vec4.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-196) · [vec4.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-209) · [vec4.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-225) · [vec4.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-242) · [vec4.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-255) · [vec4.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-275) · [vec4.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-294) · [vec4.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-307) · [vec4.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-322) · [vec4.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-337) · [vec4.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-352) · [vec4.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-367) · [vec4.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-382) · [vec4.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-397) · [vec4.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-412) · [vec4.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-427) · [vec4.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-444) · [vec4.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-460) · [vec4.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-476) · [vec4.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-492) · [vec4.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-508) · [vec4.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-524) · [vec4.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-540) · [vec4.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-556) · [vec4.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-572) · [vec4.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-588) · [vec4.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-604) · [vec4.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-620) · [vec4.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-633) · [vec4.h:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-646) · [vec4.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-660) · [vec4.h:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-673) · [vec4.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-686) · [vec4.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-701) · [vec4.h:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-717) · [vec4.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-734) · [vec4.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-752) · [vec4.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-770) · [vec4.h:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-788) · [vec4.h:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-803) · [vec4.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-819) · [vec4.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-835) · [vec4.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-853) · [vec4.h:871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-871) · [vec4.h:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-885) · [vec4.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-902) · [vec4.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-916) · [vec4.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-931) · [vec4.h:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-957)

  Source: [applesimd.h:117](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/applesimd.h#L117) · [applesimd.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/applesimd.h#L117)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_54c8e81651d3b795).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_abs`](../../docs/core_catalog/bindings/math.lm2#L29664)

  **Call shape [`glms_vec4_abs`](../../docs/core_catalog/bindings/math.lm2#L29664):**

  ```lm2
  math\linear\cglm\glms_vec4_abs(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4-ext.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-217)

  Source: [vec4-ext.h:217](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4-ext.h#L217) · [vec4-ext.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4-ext.h#L212)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1d9ea45941771144).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_add`](../../docs/core_catalog/bindings/math.lm2#L29490)

  **Call shape [`glms_vec4_add`](../../docs/core_catalog/bindings/math.lm2#L29490):**

  ```lm2
  math\linear\cglm\glms_vec4_add(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-307)

  Source: [vec4.h:307](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L307) · [vec4.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L301)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_46655c46060f2799).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L29416)

  **Call shape [`glms_vec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L29416):**

  ```lm2
  math\linear\cglm\glms_vec4_addadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-444)

  Source: [vec4.h:444](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L444) · [vec4.h:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L438)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_01e4f302652ce405).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_adds`](../../docs/core_catalog/bindings/math.lm2#L24186)

  **Call shape [`glms_vec4_adds`](../../docs/core_catalog/bindings/math.lm2#L24186):**

  ```lm2
  math\linear\cglm\glms_vec4_adds(input_v input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-322)

  Source: [vec4.h:322](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L322) · [vec4.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L317)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_13c146de46b41383).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L29423)

  **Call shape [`glms_vec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L29423):**

  ```lm2
  math\linear\cglm\glms_vec4_addsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-556)

  Source: [vec4.h:556](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L556) · [vec4.h:550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L550)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_427f29e8d8a301b4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_broadcast`](../../docs/core_catalog/bindings/math.lm2#L10204)

  **Call shape [`glms_vec4_broadcast`](../../docs/core_catalog/bindings/math.lm2#L10204):**

  ```lm2
  math\linear\cglm\glms_vec4_broadcast(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4-ext.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-56)

  Source: [vec4-ext.h:56](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4-ext.h#L56) · [vec4-ext.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4-ext.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3eef1085c1f4019e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L24239)

  **Call shape [`glms_vec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L24239):**

  ```lm2
  math\linear\cglm\glms_vec4_clamp(input_v input_minVal input_maxVal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-717)

  Source: [vec4.h:717](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L717) · [vec4.h:712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L712)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6ac3660d5c4ae0bf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_copy`](../../docs/core_catalog/bindings/math.lm2#L29669)

  **Call shape [`glms_vec4_copy`](../../docs/core_catalog/bindings/math.lm2#L29669):**

  ```lm2
  math\linear\cglm\glms_vec4_copy(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-133)

  Source: [vec4.h:133](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L133) · [vec4.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L128)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_af10535fee7ffccb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_copy3`](../../docs/core_catalog/bindings/math.lm2#L29792)

  **Call shape [`glms_vec4_copy3`](../../docs/core_catalog/bindings/math.lm2#L29792):**

  ```lm2
  math\linear\cglm\glms_vec4_copy3(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-119)

  Source: [vec4.h:119](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L119) · [vec4.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2beb2f9d652fe428).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_cubic`](../../docs/core_catalog/bindings/math.lm2#L9778)

  **Call shape [`glms_vec4_cubic`](../../docs/core_catalog/bindings/math.lm2#L9778):**

  ```lm2
  math\linear\cglm\glms_vec4_cubic(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-885)

  Source: [vec4.h:885](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L885) · [vec4.h:880](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L880)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0d6116319278409f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_distance`](../../docs/core_catalog/bindings/math.lm2#L29554)

  **Call shape [`glms_vec4_distance`](../../docs/core_catalog/bindings/math.lm2#L29554):**

  ```lm2
  math\linear\cglm\glms_vec4_distance(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-660)

  Source: [vec4.h:660](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L660) · [vec4.h:654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L654)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8e63efaf7271d44c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L29562)

  **Call shape [`glms_vec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L29562):**

  ```lm2
  math\linear\cglm\glms_vec4_distance2(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-673)

  Source: [vec4.h:673](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L673) · [vec4.h:667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L667)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_294c93075f40bf2f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_div`](../../docs/core_catalog/bindings/math.lm2#L29496)

  **Call shape [`glms_vec4_div`](../../docs/core_catalog/bindings/math.lm2#L29496):**

  ```lm2
  math\linear\cglm\glms_vec4_div(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-412)

  Source: [vec4.h:412](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L412) · [vec4.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L406)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d90e3323b77c1682).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_divs`](../../docs/core_catalog/bindings/math.lm2#L24193)

  **Call shape [`glms_vec4_divs`](../../docs/core_catalog/bindings/math.lm2#L24193):**

  ```lm2
  math\linear\cglm\glms_vec4_divs(input_v input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-427)

  Source: [vec4.h:427](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L427) · [vec4.h:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L422)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_70977a8adeb5b6a6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_dot`](../../docs/core_catalog/bindings/math.lm2#L29570)

  **Call shape [`glms_vec4_dot`](../../docs/core_catalog/bindings/math.lm2#L29570):**

  ```lm2
  math\linear\cglm\glms_vec4_dot(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-225)

  Source: [vec4.h:225](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L225) · [vec4.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L218)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_af6680cd0453d897).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Dot product](https://en.wikipedia.org/wiki/Dot_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_eq`](../../docs/core_catalog/bindings/math.lm2#L24166)

  **Call shape [`glms_vec4_eq`](../../docs/core_catalog/bindings/math.lm2#L24166):**

  ```lm2
  math\linear\cglm\glms_vec4_eq(input_v input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4-ext.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-84)

  Source: [vec4-ext.h:84](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4-ext.h#L84) · [vec4-ext.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4-ext.h#L79)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c175fd04810136f9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_eq_all`](../../docs/core_catalog/bindings/math.lm2#L29726)

  **Call shape [`glms_vec4_eq_all`](../../docs/core_catalog/bindings/math.lm2#L29726):**

  ```lm2
  math\linear\cglm\glms_vec4_eq_all(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4-ext.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-107)

  Source: [vec4-ext.h:107](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4-ext.h#L107) · [vec4-ext.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4-ext.h#L103)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7733a4989a8db280).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L24174)

  **Call shape [`glms_vec4_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L24174):**

  ```lm2
  math\linear\cglm\glms_vec4_eq_eps(input_v input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4-ext.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-96)

  Source: [vec4-ext.h:96](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4-ext.h#L96) · [vec4-ext.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4-ext.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b215170bf6120e62).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_eqv`](../../docs/core_catalog/bindings/math.lm2#L29533)

  **Call shape [`glms_vec4_eqv`](../../docs/core_catalog/bindings/math.lm2#L29533):**

  ```lm2
  math\linear\cglm\glms_vec4_eqv(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4-ext.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-119)

  Source: [vec4-ext.h:119](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4-ext.h#L119) · [vec4-ext.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4-ext.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_018fb35803797cc3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L29541)

  **Call shape [`glms_vec4_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L29541):**

  ```lm2
  math\linear\cglm\glms_vec4_eqv_eps(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4-ext.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-131)

  Source: [vec4-ext.h:131](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4-ext.h#L131) · [vec4-ext.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4-ext.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7b0185a5d109b64f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_fill`](../../docs/core_catalog/bindings/math.lm2#L10209)

  **Call shape [`glms_vec4_fill`](../../docs/core_catalog/bindings/math.lm2#L10209):**

  ```lm2
  math\linear\cglm\glms_vec4_fill(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4-ext.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-70)

  Source: [vec4-ext.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4-ext.h#L70) · [vec4-ext.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4-ext.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9d4f1c6608f8c3d5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_floor`](../../docs/core_catalog/bindings/math.lm2#L29675)

  **Call shape [`glms_vec4_floor`](../../docs/core_catalog/bindings/math.lm2#L29675):**

  ```lm2
  math\linear\cglm\glms_vec4_floor(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4-ext.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-245)

  Source: [vec4-ext.h:245](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4-ext.h#L245) · [vec4-ext.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4-ext.h#L240)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2d5df7f7d5bf2b07).

  **Further reading:** [DevDocs: floor (related C operation)](https://devdocs.io/c/numeric/math/floor) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_fract`](../../docs/core_catalog/bindings/math.lm2#L29680)

  **Call shape [`glms_vec4_fract`](../../docs/core_catalog/bindings/math.lm2#L29680):**

  ```lm2
  math\linear\cglm\glms_vec4_fract(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4-ext.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-231)

  Source: [vec4-ext.h:231](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4-ext.h#L231) · [vec4-ext.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4-ext.h#L226)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0f37d191e4f5840c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_hadd`](../../docs/core_catalog/bindings/math.lm2#L29751)

  **Call shape [`glms_vec4_hadd`](../../docs/core_catalog/bindings/math.lm2#L29751):**

  ```lm2
  math\linear\cglm\glms_vec4_hadd(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4-ext.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-307)

  Source: [vec4-ext.h:307](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4-ext.h#L307) · [vec4-ext.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4-ext.h#L302)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2bcd7a61c374563d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_isinf`](../../docs/core_catalog/bindings/math.lm2#L29731)

  **Call shape [`glms_vec4_isinf`](../../docs/core_catalog/bindings/math.lm2#L29731):**

  ```lm2
  math\linear\cglm\glms_vec4_isinf(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4-ext.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-177)

  Source: [vec4-ext.h:177](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4-ext.h#L177) · [vec4-ext.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4-ext.h#L173)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_55e814e3c32df070).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_isnan`](../../docs/core_catalog/bindings/math.lm2#L29736)

  **Call shape [`glms_vec4_isnan`](../../docs/core_catalog/bindings/math.lm2#L29736):**

  ```lm2
  math\linear\cglm\glms_vec4_isnan(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4-ext.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-165)

  Source: [vec4-ext.h:165](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4-ext.h#L165) · [vec4-ext.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4-ext.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a6c41a2d4f7ae72a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_isvalid`](../../docs/core_catalog/bindings/math.lm2#L29742)

  **Call shape [`glms_vec4_isvalid`](../../docs/core_catalog/bindings/math.lm2#L29742):**

  ```lm2
  math\linear\cglm\glms_vec4_isvalid(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4-ext.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-189)

  Source: [vec4-ext.h:189](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4-ext.h#L189) · [vec4-ext.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4-ext.h#L185)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c662d0ad5233cc42).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_lerp`](../../docs/core_catalog/bindings/math.lm2#L24329)

  **Call shape [`glms_vec4_lerp`](../../docs/core_catalog/bindings/math.lm2#L24329):**

  ```lm2
  math\linear\cglm\glms_vec4_lerp(input_from input_to input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-734)

  Source: [vec4.h:734](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L734) · [vec4.h:727](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L727)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a8e851831a965a67).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_lerpc`](../../docs/core_catalog/bindings/math.lm2#L24339)

  **Call shape [`glms_vec4_lerpc`](../../docs/core_catalog/bindings/math.lm2#L24339):**

  ```lm2
  math\linear\cglm\glms_vec4_lerpc(input_from input_to input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-752)

  Source: [vec4.h:752](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L752) · [vec4.h:745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L745)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4beb40d566cdf9da).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_make`](../../docs/core_catalog/bindings/math.lm2#L9172)

  **Call shape [`glms_vec4_make`](../../docs/core_catalog/bindings/math.lm2#L9172):**

  ```lm2
  math\linear\cglm\glms_vec4_make(input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-916)

  Source: [vec4.h:916](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L916) · [vec4.h:911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L911)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_56f8abcb73f745dd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_max`](../../docs/core_catalog/bindings/math.lm2#L29756)

  **Call shape [`glms_vec4_max`](../../docs/core_catalog/bindings/math.lm2#L29756):**

  ```lm2
  math\linear\cglm\glms_vec4_max(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4-ext.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-142)

  Source: [vec4-ext.h:142](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4-ext.h#L142) · [vec4-ext.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4-ext.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_276a6c75f330d127).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L29430)

  **Call shape [`glms_vec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L29430):**

  ```lm2
  math\linear\cglm\glms_vec4_maxadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-508)

  Source: [vec4.h:508](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L508) · [vec4.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L502)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_916586b71e79405c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L29437)

  **Call shape [`glms_vec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L29437):**

  ```lm2
  math\linear\cglm\glms_vec4_maxsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-604)

  Source: [vec4.h:604](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L604) · [vec4.h:598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L598)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f11e6beb2287b50c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L29502)

  **Call shape [`glms_vec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L29502):**

  ```lm2
  math\linear\cglm\glms_vec4_maxv(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-686)

  Source: [vec4.h:686](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L686) · [vec4.h:680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L680)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4cbec78953bc1523).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_min`](../../docs/core_catalog/bindings/math.lm2#L29761)

  **Call shape [`glms_vec4_min`](../../docs/core_catalog/bindings/math.lm2#L29761):**

  ```lm2
  math\linear\cglm\glms_vec4_min(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4-ext.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-153)

  Source: [vec4-ext.h:153](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4-ext.h#L153) · [vec4-ext.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4-ext.h#L149)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_daf2bb759f2534ee).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L29444)

  **Call shape [`glms_vec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L29444):**

  ```lm2
  math\linear\cglm\glms_vec4_minadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-524)

  Source: [vec4.h:524](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L524) · [vec4.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L518)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8db9d0bc295315de).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L29451)

  **Call shape [`glms_vec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L29451):**

  ```lm2
  math\linear\cglm\glms_vec4_minsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-620)

  Source: [vec4.h:620](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L620) · [vec4.h:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_26f7bb65b5aad8d6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_minv`](../../docs/core_catalog/bindings/math.lm2#L29508)

  **Call shape [`glms_vec4_minv`](../../docs/core_catalog/bindings/math.lm2#L29508):**

  ```lm2
  math\linear\cglm\glms_vec4_minv(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-701)

  Source: [vec4.h:701](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L701) · [vec4.h:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L695)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ea14be68bb95ed8d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_mix`](../../docs/core_catalog/bindings/math.lm2#L24346)

  **Call shape [`glms_vec4_mix`](../../docs/core_catalog/bindings/math.lm2#L24346):**

  ```lm2
  math\linear\cglm\glms_vec4_mix(input_from input_to input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-770)

  Source: [vec4.h:770](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L770) · [vec4.h:763](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L763)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2c7043a5a1ddbec3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_mixc`](../../docs/core_catalog/bindings/math.lm2#L24356)

  **Call shape [`glms_vec4_mixc`](../../docs/core_catalog/bindings/math.lm2#L24356):**

  ```lm2
  math\linear\cglm\glms_vec4_mixc(input_from input_to input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-788)

  Source: [vec4.h:788](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L788) · [vec4.h:781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L781)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_93eddd8b10d58cc5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_mods`](../../docs/core_catalog/bindings/math.lm2#L24200)

  **Call shape [`glms_vec4_mods`](../../docs/core_catalog/bindings/math.lm2#L24200):**

  ```lm2
  math\linear\cglm\glms_vec4_mods(input_v input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4-ext.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-260)

  Source: [vec4-ext.h:260](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4-ext.h#L260) · [vec4-ext.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4-ext.h#L255)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_671df23399ffb399).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_mul`](../../docs/core_catalog/bindings/math.lm2#L29514)

  **Call shape [`glms_vec4_mul`](../../docs/core_catalog/bindings/math.lm2#L29514):**

  ```lm2
  math\linear\cglm\glms_vec4_mul(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-367)

  Source: [vec4.h:367](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L367) · [vec4.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L361)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_662af5ca4fb8c527).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L29458)

  **Call shape [`glms_vec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L29458):**

  ```lm2
  math\linear\cglm\glms_vec4_muladd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-476)

  Source: [vec4.h:476](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L476) · [vec4.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L470)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4f11735530f7b317).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L24254)

  **Call shape [`glms_vec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L24254):**

  ```lm2
  math\linear\cglm\glms_vec4_muladds(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-492)

  Source: [vec4.h:492](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L492) · [vec4.h:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L486)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_572e70987b978fcb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L29465)

  **Call shape [`glms_vec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L29465):**

  ```lm2
  math\linear\cglm\glms_vec4_mulsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-572)

  Source: [vec4.h:572](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L572) · [vec4.h:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L566)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_408f3f818c620321).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L24262)

  **Call shape [`glms_vec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L24262):**

  ```lm2
  math\linear\cglm\glms_vec4_mulsubs(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-588)

  Source: [vec4.h:588](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L588) · [vec4.h:582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L582)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9f6eb55bdb15a714).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_negate`](../../docs/core_catalog/bindings/math.lm2#L29685)

  **Call shape [`glms_vec4_negate`](../../docs/core_catalog/bindings/math.lm2#L29685):**

  ```lm2
  math\linear\cglm\glms_vec4_negate(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-633)

  Source: [vec4.h:633](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L633) · [vec4.h:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L628)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_30c3dcb9f7dda435).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L29766)

  **Call shape [`glms_vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L29766):**

  ```lm2
  math\linear\cglm\glms_vec4_norm(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-255)

  Source: [vec4.h:255](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L255) · [vec4.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L249)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_32f78ef6008d2a83).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_norm2`](../../docs/core_catalog/bindings/math.lm2#L29771)

  **Call shape [`glms_vec4_norm2`](../../docs/core_catalog/bindings/math.lm2#L29771):**

  ```lm2
  math\linear\cglm\glms_vec4_norm2(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-242)

  Source: [vec4.h:242](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L242) · [vec4.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L236)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_085409f124bbc9b2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L29777)

  **Call shape [`glms_vec4_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L29777):**

  ```lm2
  math\linear\cglm\glms_vec4_norm_inf(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-294)

  Source: [vec4.h:294](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L294) · [vec4.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L288)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0ff1bd9f338e226f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_norm_one`](../../docs/core_catalog/bindings/math.lm2#L29783)

  **Call shape [`glms_vec4_norm_one`](../../docs/core_catalog/bindings/math.lm2#L29783):**

  ```lm2
  math\linear\cglm\glms_vec4_norm_one(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-275)

  Source: [vec4.h:275](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L275) · [vec4.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L269)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_616efaab7da033d8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_normalize`](../../docs/core_catalog/bindings/math.lm2#L29690)

  **Call shape [`glms_vec4_normalize`](../../docs/core_catalog/bindings/math.lm2#L29690):**

  ```lm2
  math\linear\cglm\glms_vec4_normalize(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-646)

  Source: [vec4.h:646](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L646) · [vec4.h:641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L641)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8a40ba7f65a12b92).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_one`](../../docs/core_catalog/bindings/math.lm2#L24989)

  **Call shape [`glms_vec4_one`](../../docs/core_catalog/bindings/math.lm2#L24989):**

  ```lm2
  math\linear\cglm\glms_vec4_one()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [vec4.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-209)

  Source: [vec4.h:209](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L209)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_01b5b0075fe5a9b1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_pack`](../../docs/core_catalog/bindings/math.lm2#L24140)

  **Call shape [`glms_vec4_pack`](../../docs/core_catalog/bindings/math.lm2#L24140):**

  ```lm2
  math\linear\cglm\glms_vec4_pack(input_dst input_src input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-164)

  Source: [vec4.h:164](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L164) · [vec4.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L158)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bdac9e16d24d1ade).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_print`](../../docs/core_catalog/bindings/math.lm2#L24094)

  **Call shape [`glms_vec4_print`](../../docs/core_catalog/bindings/math.lm2#L24094):**

  ```lm2
  math\linear\cglm\glms_vec4_print(input_vec input_ostream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [io.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-49)

  Source: [io.h:49](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/io.h#L49) · [io.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/io.h#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_33d6f37709b8ea8c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L29805)

  **Call shape [`glms_vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L29805):**

  ```lm2
  math\linear\cglm\glms_vec4_reflect(input_v input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-931)

  Source: [vec4.h:931](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L931) · [vec4.h:926](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L926)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_65bd5a8483d13b56).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_refract`](../../docs/core_catalog/bindings/math.lm2#L24393)

  **Call shape [`glms_vec4_refract`](../../docs/core_catalog/bindings/math.lm2#L24393):**

  ```lm2
  math\linear\cglm\glms_vec4_refract(input_v input_n input_eta input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-957)

  Source: [vec4.h:957](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L957) · [vec4.h:951](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L951)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a1c6d9f2d5d59a0a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L24207)

  **Call shape [`glms_vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L24207):**

  ```lm2
  math\linear\cglm\glms_vec4_scale(input_v input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-382)

  Source: [vec4.h:382](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L382) · [vec4.h:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L377)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8e02c443c1268995).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_scale_as`](../../docs/core_catalog/bindings/math.lm2#L24215)

  **Call shape [`glms_vec4_scale_as`](../../docs/core_catalog/bindings/math.lm2#L24215):**

  ```lm2
  math\linear\cglm\glms_vec4_scale_as(input_v input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-397)

  Source: [vec4.h:397](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L397) · [vec4.h:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L392)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d8d060bcb2e21187).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_sign`](../../docs/core_catalog/bindings/math.lm2#L29695)

  **Call shape [`glms_vec4_sign`](../../docs/core_catalog/bindings/math.lm2#L29695):**

  ```lm2
  math\linear\cglm\glms_vec4_sign(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4-ext.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-203)

  Source: [vec4-ext.h:203](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4-ext.h#L203) · [vec4-ext.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4-ext.h#L198)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_be421d73451d1514).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L24363)

  **Call shape [`glms_vec4_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L24363):**

  ```lm2
  math\linear\cglm\glms_vec4_smoothinterp(input_from input_to input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-853)

  Source: [vec4.h:853](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L853) · [vec4.h:846](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L846)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_88157b742b830365).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L24373)

  **Call shape [`glms_vec4_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L24373):**

  ```lm2
  math\linear\cglm\glms_vec4_smoothinterpc(input_from input_to input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-871)

  Source: [vec4.h:871](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L871) · [vec4.h:864](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L864)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_56c0384e006f3acc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L29586)

  **Call shape [`glms_vec4_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L29586):**

  ```lm2
  math\linear\cglm\glms_vec4_smoothstep(input_edge0 input_edge1 input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-835)

  Source: [vec4.h:835](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L835) · [vec4.h:828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L828)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5a5cfa6b01507fc8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L14589)

  **Call shape [`glms_vec4_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L14589):**

  ```lm2
  math\linear\cglm\glms_vec4_smoothstep_uni(input_edge0 input_edge1 input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-819)

  Source: [vec4.h:819](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L819) · [vec4.h:812](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L812)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b59f6f5fc43aa827).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_sqrt`](../../docs/core_catalog/bindings/math.lm2#L29700)

  **Call shape [`glms_vec4_sqrt`](../../docs/core_catalog/bindings/math.lm2#L29700):**

  ```lm2
  math\linear\cglm\glms_vec4_sqrt(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4-ext.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-319)

  Source: [vec4-ext.h:319](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4-ext.h#L319) · [vec4-ext.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4-ext.h#L314)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e7b78e81fe02a142).

  **Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_step`](../../docs/core_catalog/bindings/math.lm2#L29598)

  **Call shape [`glms_vec4_step`](../../docs/core_catalog/bindings/math.lm2#L29598):**

  ```lm2
  math\linear\cglm\glms_vec4_step(input_edge input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-803)

  Source: [vec4.h:803](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L803) · [vec4.h:797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L797)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fafafa361d2a9394).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_stepr`](../../docs/core_catalog/bindings/math.lm2#L24154)

  **Call shape [`glms_vec4_stepr`](../../docs/core_catalog/bindings/math.lm2#L24154):**

  ```lm2
  math\linear\cglm\glms_vec4_stepr(input_edge input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4-ext.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-292)

  Source: [vec4-ext.h:292](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4-ext.h#L292) · [vec4-ext.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4-ext.h#L286)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_73cd35ed819b0ecf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_steps`](../../docs/core_catalog/bindings/math.lm2#L15064)

  **Call shape [`glms_vec4_steps`](../../docs/core_catalog/bindings/math.lm2#L15064):**

  ```lm2
  math\linear\cglm\glms_vec4_steps(input_edge input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4-ext.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-276)

  Source: [vec4-ext.h:276](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4-ext.h#L276) · [vec4-ext.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4-ext.h#L270)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b08e3e9703584bc7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L29520)

  **Call shape [`glms_vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L29520):**

  ```lm2
  math\linear\cglm\glms_vec4_sub(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-337)

  Source: [vec4.h:337](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L337) · [vec4.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L331)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5c0281075c8b536e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L29472)

  **Call shape [`glms_vec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L29472):**

  ```lm2
  math\linear\cglm\glms_vec4_subadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-460)

  Source: [vec4.h:460](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L460) · [vec4.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L454)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1978ffdb355d18ad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_subs`](../../docs/core_catalog/bindings/math.lm2#L24222)

  **Call shape [`glms_vec4_subs`](../../docs/core_catalog/bindings/math.lm2#L24222):**

  ```lm2
  math\linear\cglm\glms_vec4_subs(input_v input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-352)

  Source: [vec4.h:352](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L352) · [vec4.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L347)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3ffe915afe5a40a9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L29479)

  **Call shape [`glms_vec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L29479):**

  ```lm2
  math\linear\cglm\glms_vec4_subsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-540)

  Source: [vec4.h:540](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L540) · [vec4.h:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L534)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5bd7857894331b0c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_swizzle`](../../docs/core_catalog/bindings/math.lm2#L24274)

  **Call shape [`glms_vec4_swizzle`](../../docs/core_catalog/bindings/math.lm2#L24274):**

  ```lm2
  math\linear\cglm\glms_vec4_swizzle(input_v input_mask)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-902)

  Source: [vec4.h:902](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L902) · [vec4.h:897](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L897)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8b92470433789006).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L29705)

  **Call shape [`glms_vec4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L29705):**

  ```lm2
  math\linear\cglm\glms_vec4_ucopy(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-149)

  Source: [vec4.h:149](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L149) · [vec4.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L144)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_aeb715f0006a3bd4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_unpack`](../../docs/core_catalog/bindings/math.lm2#L23572)

  **Call shape [`glms_vec4_unpack`](../../docs/core_catalog/bindings/math.lm2#L23572):**

  ```lm2
  math\linear\cglm\glms_vec4_unpack(input_dst input_src input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-181)

  Source: [vec4.h:181](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L181) · [vec4.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/vec4.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_75ad7bcb0e66ab18).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec4_zero`](../../docs/core_catalog/bindings/math.lm2#L24994)

  **Call shape [`glms_vec4_zero`](../../docs/core_catalog/bindings/math.lm2#L24994):**

  ```lm2
  math\linear\cglm\glms_vec4_zero()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [vec4.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-196)

  Source: [vec4.h:196](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec4.h#L196)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b45158c3464b936e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\linmath\vec4_add`](../../docs/core_catalog/bindings/math.lm2#L34788)

  **Call shape [`vec4_add`](../../docs/core_catalog/bindings/math.lm2#L34788):**

  ```lm2
  math\linear\linmath\vec4_add(input_r input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [linmath.h:72 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

  Source: [linmath.h:72](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_1054cdafabdcde67).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec4_add](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)

- [`math\linear\vec4_dup`](../../docs/core_catalog/bindings/math.lm2#L34752)

  **Call shape [`vec4_dup`](../../docs/core_catalog/bindings/math.lm2#L34752):**

  ```lm2
  math\linear\linmath\vec4_dup(input_r input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [linmath.h:72 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

  Source: [linmath.h:72](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_592e2f3698f98abf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec4_dup](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)

- [`math\linear\vec4_len`](../../docs/core_catalog/bindings/math.lm2#L34980)

  **Call shape [`vec4_len`](../../docs/core_catalog/bindings/math.lm2#L34980):**

  ```lm2
  math\linear\linmath\vec4_len(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [linmath.h:72 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

  Source: [linmath.h:72](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_fb32102f2f826c46).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec4_len](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)

- [`math\linear\linmath\vec4_max`](../../docs/core_catalog/bindings/math.lm2#L34795)

  **Call shape [`vec4_max`](../../docs/core_catalog/bindings/math.lm2#L34795):**

  ```lm2
  math\linear\linmath\vec4_max(input_r input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [linmath.h:72 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

  Source: [linmath.h:72](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_c2577f0dc927051e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec4_max](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)

- [`math\linear\linmath\vec4_min`](../../docs/core_catalog/bindings/math.lm2#L34802)

  **Call shape [`vec4_min`](../../docs/core_catalog/bindings/math.lm2#L34802):**

  ```lm2
  math\linear\linmath\vec4_min(input_r input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [linmath.h:72 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

  Source: [linmath.h:72](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_390b861e222afb84).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec4_min](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)

- [`math\linear\vec4_mul_cross`](../../docs/core_catalog/bindings/math.lm2#L34809)

  **Call shape [`vec4_mul_cross`](../../docs/core_catalog/bindings/math.lm2#L34809):**

  ```lm2
  math\linear\linmath\vec4_mul_cross(input_r input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [linmath.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-89)

  Source: [linmath.h:89](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_2e7fc4260d3a971f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cross product](https://en.wikipedia.org/wiki/Cross_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec4_mul_cross](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L89)

- [`math\linear\vec4_mul_inner`](../../docs/core_catalog/bindings/math.lm2#L34971)

  **Call shape [`vec4_mul_inner`](../../docs/core_catalog/bindings/math.lm2#L34971):**

  ```lm2
  math\linear\linmath\vec4_mul_inner(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [linmath.h:72 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

  Source: [linmath.h:72](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_9b1fb88d351e0ac6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec4_mul_inner](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)

- [`math\linear\linmath\vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L34762)

  **Call shape [`vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L34762):**

  ```lm2
  math\linear\linmath\vec4_norm(input_r input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [linmath.h:72 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

  Source: [linmath.h:72](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_9208b0b639fad5d1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec4_norm](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)

- [`math\linear\linmath\vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L34828)

  **Call shape [`vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L34828):**

  ```lm2
  math\linear\linmath\vec4_reflect(input_r input_v input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [linmath.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-97)

  Source: [linmath.h:97](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_842a6b2a5bc01aa4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec4_reflect](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L97)

- [`math\linear\linmath\vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L34775)

  **Call shape [`vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L34775):**

  ```lm2
  math\linear\linmath\vec4_scale(input_r input_v input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [linmath.h:72 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

  Source: [linmath.h:72](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_7ad0cbf141e70f42).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec4_scale](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)

- [`math\linear\linmath\vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L34816)

  **Call shape [`vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L34816):**

  ```lm2
  math\linear\linmath\vec4_sub(input_r input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [linmath.h:72 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

  Source: [linmath.h:72](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_8633c19e00659e77).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec4_sub](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)

<a id="family-fixed"></a>
### Q16.16 calculations

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b` | Input `v2d`/`v3d` vectors with Q16.16 components; in `mul_s` and `div_s`, `b` is a scalar. |
| `dest` | Storage for the resulting vector. |
| `angle` | Rotation angle in radians, also in Q16.16. |

- [`math\linear\v2d_add`](../../docs/core_catalog/bindings/math.lm2#L33893)

  Basic arithmetic

  **Call shape [`v2d_add`](../../docs/core_catalog/bindings/math.lm2#L33893):**

  ```lm2
  math\linear\libfixmatrix\v2d_add(input_dest input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixvector2d.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=en#line-5)

  Source: [fixvector2d.c:4](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.c#L4) · [fixvector2d.h:13](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.h#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_bb07c74937b31e4f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)

- [`math\linear\v2d_div_s`](../../docs/core_catalog/bindings/math.lm2#L33872)

  **Call shape [`v2d_div_s`](../../docs/core_catalog/bindings/math.lm2#L33872):**

  ```lm2
  math\linear\libfixmatrix\v2d_div_s(input_dest input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixvector2d.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=en#line-23)

  Source: [fixvector2d.h:17](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_fd8c7329fd804b48).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)

- [`math\linear\v2d_dot`](../../docs/core_catalog/bindings/math.lm2#L34041)

  Dot product

  **Call shape [`v2d_dot`](../../docs/core_catalog/bindings/math.lm2#L34041):**

  ```lm2
  math\linear\libfixmatrix\v2d_dot(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixvector2d.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=en#line-41)

  Source: [fixvector2d.c:40](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.c#L40) · [fixvector2d.h:23](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.h#L23)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_0200870c1a405c7c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Dot product](https://en.wikipedia.org/wiki/Dot_product) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)

- [`math\linear\v2d_mul_s`](../../docs/core_catalog/bindings/math.lm2#L33879)

  **Call shape [`v2d_mul_s`](../../docs/core_catalog/bindings/math.lm2#L33879):**

  ```lm2
  math\linear\libfixmatrix\v2d_mul_s(input_dest input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixvector2d.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=en#line-17)

  Source: [fixvector2d.h:16](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.h#L16)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_cabe3f5691f8419f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)

- [`math\linear\v2d_norm`](../../docs/core_catalog/bindings/math.lm2#L34029)

  Norm

  **Call shape [`v2d_norm`](../../docs/core_catalog/bindings/math.lm2#L34029):**

  ```lm2
  math\linear\libfixmatrix\v2d_norm(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixvector2d.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=en#line-30)

  Source: [fixvector2d.c:29](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.c#L29) · [fixvector2d.h:19](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.h#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_116d8407d7e2e312).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)

- [`math\linear\v2d_normalize`](../../docs/core_catalog/bindings/math.lm2#L33846)

  **Call shape [`v2d_normalize`](../../docs/core_catalog/bindings/math.lm2#L33846):**

  ```lm2
  math\linear\libfixmatrix\v2d_normalize(input_dest input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixvector2d.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=en#line-35)

  Source: [fixvector2d.h:21](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_acaedb4ac69e43da).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)

- [`math\linear\v2d_rotate`](../../docs/core_catalog/bindings/math.lm2#L33860)

  Rotation (positive direction = counter-clockwise, angle in radians)

  **Call shape [`v2d_rotate`](../../docs/core_catalog/bindings/math.lm2#L33860):**

  ```lm2
  math\linear\libfixmatrix\v2d_rotate(input_dest input_a input_angle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixvector2d.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=en#line-47)

  Source: [fixvector2d.c:46](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.c#L46) · [fixvector2d.h:26](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_8e0f0da3ab9f40da).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)

- [`math\linear\v2d_sub`](../../docs/core_catalog/bindings/math.lm2#L33900)

  **Call shape [`v2d_sub`](../../docs/core_catalog/bindings/math.lm2#L33900):**

  ```lm2
  math\linear\libfixmatrix\v2d_sub(input_dest input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixvector2d.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=en#line-11)

  Source: [fixvector2d.h:15](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.h#L15)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_5c8c60e05182f6b8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)

- [`math\linear\v3d_add`](../../docs/core_catalog/bindings/math.lm2#L33970)

  Basic arithmetic

  **Call shape [`v3d_add`](../../docs/core_catalog/bindings/math.lm2#L33970):**

  ```lm2
  math\linear\libfixmatrix\v3d_add(input_dest input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixvector3d.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=en#line-4)

  Source: [fixvector3d.h:14](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L14) · [fixvector3d.h:15](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L15)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_001a2a64d8f1e3ef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: v3d_add](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L15)

- [`math\linear\v3d_cross`](../../docs/core_catalog/bindings/math.lm2#L33978)

  Cross product

  **Call shape [`v3d_cross`](../../docs/core_catalog/bindings/math.lm2#L33978):**

  ```lm2
  math\linear\libfixmatrix\v3d_cross(input_dest input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixvector3d.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=en#line-50)

  Source: [fixvector3d.c:49](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.c#L49) · [fixvector3d.h:27](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_b0f9f67632c9f374).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cross product](https://en.wikipedia.org/wiki/Cross_product) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: v3d_cross](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L28)

- [`math\linear\v3d_div_s`](../../docs/core_catalog/bindings/math.lm2#L33949)

  **Call shape [`v3d_div_s`](../../docs/core_catalog/bindings/math.lm2#L33949):**

  ```lm2
  math\linear\libfixmatrix\v3d_div_s(input_dest input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixvector3d.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=en#line-25)

  Source: [fixvector3d.h:18](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_ad09d934997d9760).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: v3d_div_s](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L18)

- [`math\linear\v3d_dot`](../../docs/core_catalog/bindings/math.lm2#L34064)

  Dot product

  **Call shape [`v3d_dot`](../../docs/core_catalog/bindings/math.lm2#L34064):**

  ```lm2
  math\linear\libfixmatrix\v3d_dot(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixvector3d.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=en#line-44)

  Source: [fixvector3d.c:43](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.c#L43) · [fixvector3d.h:24](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_d2a7f51042d2c690).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Dot product](https://en.wikipedia.org/wiki/Dot_product) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: v3d_dot](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L25)

- [`math\linear\v3d_mul_s`](../../docs/core_catalog/bindings/math.lm2#L33956)

  **Call shape [`v3d_mul_s`](../../docs/core_catalog/bindings/math.lm2#L33956):**

  ```lm2
  math\linear\libfixmatrix\v3d_mul_s(input_dest input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixvector3d.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=en#line-18)

  Source: [fixvector3d.h:17](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_2eca95d81c0327c1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: v3d_mul_s](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L17)

- [`math\linear\v3d_norm`](../../docs/core_catalog/bindings/math.lm2#L34052)

  Norm

  **Call shape [`v3d_norm`](../../docs/core_catalog/bindings/math.lm2#L34052):**

  ```lm2
  math\linear\libfixmatrix\v3d_norm(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixvector3d.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=en#line-33)

  Source: [fixvector3d.c:32](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.c#L32) · [fixvector3d.h:20](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_b0bf8822bf94a129).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: v3d_norm](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L21)

- [`math\linear\v3d_normalize`](../../docs/core_catalog/bindings/math.lm2#L33936)

  **Call shape [`v3d_normalize`](../../docs/core_catalog/bindings/math.lm2#L33936):**

  ```lm2
  math\linear\libfixmatrix\v3d_normalize(input_dest input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixvector3d.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=en#line-38)

  Source: [fixvector3d.h:22](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L22)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_41ba0c60e8b9e45e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: v3d_normalize](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L22)

- [`math\linear\v3d_sub`](../../docs/core_catalog/bindings/math.lm2#L33985)

  **Call shape [`v3d_sub`](../../docs/core_catalog/bindings/math.lm2#L33985):**

  ```lm2
  math\linear\libfixmatrix\v3d_sub(input_dest input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixvector3d.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=en#line-11)

  Source: [fixvector3d.h:16](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L16)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_9674cd49e2002f6a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: v3d_sub](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L16)

<a id="example-capi_0200870c1a405c7c"></a>
#### Call template: `math\linear\v2d_dot`

Take the dot product of vectors (1,2) and (3,4), obtaining 11 in Q16.16 encoding.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @math\linear\libfixmatrix\const_v2d: a
        @math\linear\libfixmatrix\const_v2d: b
        return: math\linear\libfixmatrix\fix16_t
        run:
            return: math\linear\v2d_dot(a b)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `a` | A live v2d with x=65536 and y=131072 in raw fix16_t units. |
| `b` | A live v2d with x=196608 and y=262144 in raw fix16_t units. |

Conditions of this example:

- Both vectors are borrowed and are unchanged by v2d_dot.

The check expects the native result: `720896`.

[LMX example](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lm2#L51) · [LMX test](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lm2#L65)

Test execution status: `NOT_RUN`.

<a id="family-v2"></a>
### Two-component vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v` | Two-component `float` vectors; dot products and norms return a scalar. |
| `r` | Two-component destination vector. |
| `s` | Scalar scale factor. |
| `src` | The two source components for copying. |

- [`math\linear\linmath\vec2_add`](../../docs/core_catalog/bindings/math.lm2#L34587)

  **Call shape [`vec2_add`](../../docs/core_catalog/bindings/math.lm2#L34587):**

  ```lm2
  math\linear\linmath\vec2_add(input_r input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [linmath.h:70 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

  Source: [linmath.h:70](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_7c57a17e3e2a4640).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec2_add](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)

- [`math\linear\vec2_dup`](../../docs/core_catalog/bindings/math.lm2#L34551)

  **Call shape [`vec2_dup`](../../docs/core_catalog/bindings/math.lm2#L34551):**

  ```lm2
  math\linear\linmath\vec2_dup(input_r input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [linmath.h:70 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

  Source: [linmath.h:70](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_816ed4ecb7343a99).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec2_dup](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)

- [`math\linear\vec2_len`](../../docs/core_catalog/bindings/math.lm2#L34898)

  **Call shape [`vec2_len`](../../docs/core_catalog/bindings/math.lm2#L34898):**

  ```lm2
  math\linear\linmath\vec2_len(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [linmath.h:70 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

  Source: [linmath.h:70](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_5c0df10b87cda4a9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec2_len](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)

- [`math\linear\linmath\vec2_max`](../../docs/core_catalog/bindings/math.lm2#L34594)

  **Call shape [`vec2_max`](../../docs/core_catalog/bindings/math.lm2#L34594):**

  ```lm2
  math\linear\linmath\vec2_max(input_r input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [linmath.h:70 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

  Source: [linmath.h:70](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_6fe99029c7aadc88).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec2_max](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)

- [`math\linear\linmath\vec2_min`](../../docs/core_catalog/bindings/math.lm2#L34601)

  **Call shape [`vec2_min`](../../docs/core_catalog/bindings/math.lm2#L34601):**

  ```lm2
  math\linear\linmath\vec2_min(input_r input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [linmath.h:70 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

  Source: [linmath.h:70](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_4526a73f6e67a342).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec2_min](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)

- [`math\linear\vec2_mul_inner`](../../docs/core_catalog/bindings/math.lm2#L34889)

  **Call shape [`vec2_mul_inner`](../../docs/core_catalog/bindings/math.lm2#L34889):**

  ```lm2
  math\linear\linmath\vec2_mul_inner(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [linmath.h:70 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

  Source: [linmath.h:70](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_bef171615258660d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec2_mul_inner](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)

- [`math\linear\linmath\vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L34561)

  **Call shape [`vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L34561):**

  ```lm2
  math\linear\linmath\vec2_norm(input_r input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [linmath.h:70 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

  Source: [linmath.h:70](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_36efb80671c9a764).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec2_norm](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)

- [`math\linear\linmath\vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L34574)

  **Call shape [`vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L34574):**

  ```lm2
  math\linear\linmath\vec2_scale(input_r input_v input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [linmath.h:70 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

  Source: [linmath.h:70](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_39048a8e9f420dac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec2_scale](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)

- [`math\linear\linmath\vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L34608)

  **Call shape [`vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L34608):**

  ```lm2
  math\linear\linmath\vec2_sub(input_r input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [linmath.h:70 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14)

  Source: [linmath.h:70](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_bb351ab02faf5012).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: linmath: vec2_sub](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)

<a id="example-capi_5c0df10b87cda4a9"></a>
#### Call template: `math\linear\vec2_len`

Compute the Euclidean length of the two-vector (3,4).

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        math\linear\linmath\vec2_const: v
        return: float
        run:
            return: math\linear\vec2_len(v)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `v` | A readable native vec2 with exactly two float elements [3.0, 4.0]. |

The check expects the native result: `5.0 ± 0.000001`.

[LMX example](../../docs/core_catalog/bindings/base_linmath.help.lm2#L46) · [LMX test](../../docs/core_catalog/bindings/base_linmath.help.lm2#L59)

Test execution status: `NOT_RUN`.
