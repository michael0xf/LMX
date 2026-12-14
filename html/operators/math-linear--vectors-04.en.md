# Vectors — 4

Vectors — the cglm, libfixmatrix and linmath.h libraries.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math.linear`.

Vector operations are grouped by component count. `dot` returns a scalar; three-dimensional `cross` returns a cross product, while its two-dimensional form returns `a₀b₁ − a₁b₀`. The `glm_`, `glmc_` and `glms_` variants provide different forms of the same interface families.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| linmath.h | [Help](../../docs/core_catalog/bindings/base_linmath.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_linmath.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L33728) | Small float vector, matrix and quaternion operations. |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lm2) · [Example](../../docs/core_catalog/bindings/help/extras_cglm.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8826) | Vectors, matrices, quaternions and graphics transforms. |
| libfixmatrix | [Help](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lm2) · [Example](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L32954) | Small matrices, vectors and quaternions built on libfixmath Q16.16 values. |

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

- [`math.linear\glms_vec3_add`](../../docs/core_catalog/bindings/math.lm2#L27089)

  **Call shape [`glms_vec3_add`](../../docs/core_catalog/bindings/math.lm2#L27089):**

  ```lm2
  math.linear\cglm\glms_vec3_add(input_a input_b)
  ```

  **Implementation in header:** [vec3.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-279) · [LMX adapter: math.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27075)

  Source: [vec3.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-279) · [LMX adapter: math.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27075) · [vec3.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-273) · [LMX adapter: math.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27075)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_afdb952dac1fb0ff).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27075)

- [`math.linear\glms_vec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L26999)

  **Call shape [`glms_vec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L26999):**

  ```lm2
  math.linear\cglm\glms_vec3_addadd(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec3.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-416) · [LMX adapter: math.lm2:26991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26991)

  Source: [vec3.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-416) · [LMX adapter: math.lm2:26991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26991) · [vec3.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-410) · [LMX adapter: math.lm2:26991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26991)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_93d42598e56a4cb4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_addadd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:26991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26991)

- [`math.linear\glms_vec3_adds`](../../docs/core_catalog/bindings/math.lm2#L22591)

  **Call shape [`glms_vec3_adds`](../../docs/core_catalog/bindings/math.lm2#L22591):**

  ```lm2
  math.linear\cglm\glms_vec3_adds(input_a input_s)
  ```

  **Implementation in header:** [vec3.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-294) · [LMX adapter: math.lm2:22583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22583)

  Source: [vec3.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-294) · [LMX adapter: math.lm2:22583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22583) · [vec3.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-288) · [LMX adapter: math.lm2:22583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22583)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e44afc3af439d13b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_adds)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:22583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22583)

- [`math.linear\glms_vec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L27007)

  **Call shape [`glms_vec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L27007):**

  ```lm2
  math.linear\cglm\glms_vec3_addsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec3.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-528) · [LMX adapter: math.lm2:26991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26991)

  Source: [vec3.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-528) · [LMX adapter: math.lm2:26991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26991) · [vec3.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-522) · [LMX adapter: math.lm2:26991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26991)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a95ede110c75f4ae).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_addsub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:26991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26991)

- [`math.linear\glms_vec3_angle`](../../docs/core_catalog/bindings/math.lm2#L27183)

  **Call shape [`glms_vec3_angle`](../../docs/core_catalog/bindings/math.lm2#L27183):**

  ```lm2
  math.linear\cglm\glms_vec3_angle(input_a input_b)
  ```

  **Implementation in header:** [vec3.h:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-676) · [LMX adapter: math.lm2:27169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27169)

  Source: [vec3.h:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-676) · [LMX adapter: math.lm2:27169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27169) · [vec3.h:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-669) · [LMX adapter: math.lm2:27169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27169)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5db5ce77f628c708).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_angle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:27169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27169)

- [`math.linear\glms_vec3_broadcast`](../../docs/core_catalog/bindings/math.lm2#L9996)

  **Call shape [`glms_vec3_broadcast`](../../docs/core_catalog/bindings/math.lm2#L9996):**

  ```lm2
  math.linear\cglm\glms_vec3_broadcast(input_val)
  ```

  **Implementation in header:** [vec3-ext.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-56) · [LMX adapter: math.lm2:9991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9991)

  Source: [vec3-ext.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-56) · [LMX adapter: math.lm2:9991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9991) · [vec3-ext.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-51) · [LMX adapter: math.lm2:9991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9991)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5100b4fe2335be03).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec3_center`](../../docs/core_catalog/bindings/math.lm2#L27095)

  **Call shape [`glms_vec3_center`](../../docs/core_catalog/bindings/math.lm2#L27095):**

  ```lm2
  math.linear\cglm\glms_vec3_center(input_a input_b)
  ```

  **Implementation in header:** [vec3.h:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-755) · [LMX adapter: math.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27075)

  Source: [vec3.h:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-755) · [LMX adapter: math.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27075) · [vec3.h:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-749) · [LMX adapter: math.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27075)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_120f9129ee425b8a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_center)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27075)

- [`math.linear\glms_vec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L22694)

  **Call shape [`glms_vec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L22694):**

  ```lm2
  math.linear\cglm\glms_vec3_clamp(input_v input_minVal input_maxVal)
  ```

  **Implementation in header:** [vec3.h:841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-841) · [LMX adapter: math.lm2:22683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22683)

  Source: [vec3.h:841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-841) · [LMX adapter: math.lm2:22683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22683) · [vec3.h:836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-836) · [LMX adapter: math.lm2:22683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22683)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_640795a74f8dcace).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_clamp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:22683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22683)

- [`math.linear\glms_vec3_cross`](../../docs/core_catalog/bindings/math.lm2#L27101)

  **Call shape [`glms_vec3_cross`](../../docs/core_catalog/bindings/math.lm2#L27101):**

  ```lm2
  math.linear\cglm\glms_vec3_cross(input_a input_b)
  ```

  **Implementation in header:** [vec3.h:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-645) · [LMX adapter: math.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27075)

  Source: [vec3.h:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-645) · [LMX adapter: math.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27075) · [vec3.h:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-639) · [LMX adapter: math.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27075)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fa0160b6c55fd47a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cross product](https://en.wikipedia.org/wiki/Cross_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_cross)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27075)

- [`math.linear\glms_vec3_crossn`](../../docs/core_catalog/bindings/math.lm2#L27109)

  **Call shape [`glms_vec3_crossn`](../../docs/core_catalog/bindings/math.lm2#L27109):**

  ```lm2
  math.linear\cglm\glms_vec3_crossn(input_a input_b)
  ```

  **Implementation in header:** [vec3.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-660) · [LMX adapter: math.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27075)

  Source: [vec3.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-660) · [LMX adapter: math.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27075) · [vec3.h:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-654) · [LMX adapter: math.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27075)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_724967542cf61c90).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cross product](https://en.wikipedia.org/wiki/Cross_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_crossn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27075)

- [`math.linear\glms_vec3_distance`](../../docs/core_catalog/bindings/math.lm2#L27191)

  **Call shape [`glms_vec3_distance`](../../docs/core_catalog/bindings/math.lm2#L27191):**

  ```lm2
  math.linear\cglm\glms_vec3_distance(input_a input_b)
  ```

  **Implementation in header:** [vec3.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-770) · [LMX adapter: math.lm2:27169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27169)

  Source: [vec3.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-770) · [LMX adapter: math.lm2:27169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27169) · [vec3.h:764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-764) · [LMX adapter: math.lm2:27169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27169)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_961cbe84d96fb96a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_distance)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:27169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27169)

- [`math.linear\glms_vec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L27199)

  **Call shape [`glms_vec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L27199):**

  ```lm2
  math.linear\cglm\glms_vec3_distance2(input_a input_b)
  ```

  **Implementation in header:** [vec3.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-783) · [LMX adapter: math.lm2:27169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27169)

  Source: [vec3.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-783) · [LMX adapter: math.lm2:27169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27169) · [vec3.h:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-777) · [LMX adapter: math.lm2:27169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27169)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2e16dfcf331dc195).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_distance2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:27169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27169)

- [`math.linear\glms_vec3_div`](../../docs/core_catalog/bindings/math.lm2#L27115)

  **Call shape [`glms_vec3_div`](../../docs/core_catalog/bindings/math.lm2#L27115):**

  ```lm2
  math.linear\cglm\glms_vec3_div(input_a input_b)
  ```

  **Implementation in header:** [vec3.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-384) · [LMX adapter: math.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27075)

  Source: [vec3.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-384) · [LMX adapter: math.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27075) · [vec3.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-378) · [LMX adapter: math.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27075)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_14dfac36459d4640).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_div)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27075)

- [`math.linear\glms_vec3_divs`](../../docs/core_catalog/bindings/math.lm2#L22598)

  **Call shape [`glms_vec3_divs`](../../docs/core_catalog/bindings/math.lm2#L22598):**

  ```lm2
  math.linear\cglm\glms_vec3_divs(input_a input_s)
  ```

  **Implementation in header:** [vec3.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-399) · [LMX adapter: math.lm2:22583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22583)

  Source: [vec3.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-399) · [LMX adapter: math.lm2:22583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22583) · [vec3.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-393) · [LMX adapter: math.lm2:22583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22583)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2b49517fc0b7d023).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_divs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:22583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22583)

- [`math.linear\glms_vec3_dot`](../../docs/core_catalog/bindings/math.lm2#L27207)

  **Call shape [`glms_vec3_dot`](../../docs/core_catalog/bindings/math.lm2#L27207):**

  ```lm2
  math.linear\cglm\glms_vec3_dot(input_a input_b)
  ```

  **Implementation in header:** [vec3.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-197) · [LMX adapter: math.lm2:27169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27169)

  Source: [vec3.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-197) · [LMX adapter: math.lm2:27169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27169) · [vec3.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-190) · [LMX adapter: math.lm2:27169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27169)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8d2765ee91a77e5d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Dot product](https://en.wikipedia.org/wiki/Dot_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_dot)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:27169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27169)

- [`math.linear\glms_vec3_eq`](../../docs/core_catalog/bindings/math.lm2#L22643)

  **Call shape [`glms_vec3_eq`](../../docs/core_catalog/bindings/math.lm2#L22643):**

  ```lm2
  math.linear\cglm\glms_vec3_eq(input_v input_val)
  ```

  **Implementation in header:** [vec3-ext.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-84) · [LMX adapter: math.lm2:22635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22635)

  Source: [vec3-ext.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-84) · [LMX adapter: math.lm2:22635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22635) · [vec3-ext.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-79) · [LMX adapter: math.lm2:22635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22635)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_759f5512c85df775).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec3_eq_all`](../../docs/core_catalog/bindings/math.lm2#L27690)

  **Call shape [`glms_vec3_eq_all`](../../docs/core_catalog/bindings/math.lm2#L27690):**

  ```lm2
  math.linear\cglm\glms_vec3_eq_all(input_v)
  ```

  **Implementation in header:** [vec3-ext.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-107) · [LMX adapter: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27684)

  Source: [vec3-ext.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-107) · [LMX adapter: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27684) · [vec3-ext.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-103) · [LMX adapter: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27684)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_700dacd478f41fb0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec3_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L22651)

  **Call shape [`glms_vec3_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L22651):**

  ```lm2
  math.linear\cglm\glms_vec3_eq_eps(input_v input_val)
  ```

  **Implementation in header:** [vec3-ext.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-96) · [LMX adapter: math.lm2:22635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22635)

  Source: [vec3-ext.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-96) · [LMX adapter: math.lm2:22635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22635) · [vec3-ext.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-91) · [LMX adapter: math.lm2:22635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22635)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1b989948a0c2cdad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L27157)

  **Call shape [`glms_vec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L27157):**

  ```lm2
  math.linear\cglm\glms_vec3_eqv(input_a input_b)
  ```

  **Implementation in header:** [vec3-ext.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-119) · [LMX adapter: math.lm2:27149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27149)

  Source: [vec3-ext.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-119) · [LMX adapter: math.lm2:27149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27149) · [vec3-ext.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-114) · [LMX adapter: math.lm2:27149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27149)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fb89d349ea7e326b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec3_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L27165)

  **Call shape [`glms_vec3_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L27165):**

  ```lm2
  math.linear\cglm\glms_vec3_eqv_eps(input_a input_b)
  ```

  **Implementation in header:** [vec3-ext.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-131) · [LMX adapter: math.lm2:27149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27149)

  Source: [vec3-ext.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-131) · [LMX adapter: math.lm2:27149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27149) · [vec3-ext.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-126) · [LMX adapter: math.lm2:27149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27149)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e3667479674c32d4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec3_faceforward`](../../docs/core_catalog/bindings/math.lm2#L27590)

  **Call shape [`glms_vec3_faceforward`](../../docs/core_catalog/bindings/math.lm2#L27590):**

  ```lm2
  math.linear\cglm\glms_vec3_faceforward(input_n input_v input_nref)
  ```

  **Implementation in header:** [vec3.h:1091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1091) · [LMX adapter: math.lm2:27580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27580)

  Source: [vec3.h:1091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1091) · [LMX adapter: math.lm2:27580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27580) · [vec3.h:1084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1084) · [LMX adapter: math.lm2:27580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27580)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b03dd6e40d302667).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_faceforward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:27580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27580)

- [`math.linear\glms_vec3_fill`](../../docs/core_catalog/bindings/math.lm2#L10001)

  **Call shape [`glms_vec3_fill`](../../docs/core_catalog/bindings/math.lm2#L10001):**

  ```lm2
  math.linear\cglm\glms_vec3_fill(input_val)
  ```

  **Implementation in header:** [vec3-ext.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-70) · [LMX adapter: math.lm2:9991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9991)

  Source: [vec3-ext.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-70) · [LMX adapter: math.lm2:9991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9991) · [vec3-ext.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-65) · [LMX adapter: math.lm2:9991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9991)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7d0075b8edd381e7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec3_flipsign`](../../docs/core_catalog/bindings/math.lm2#L27632)

  **Call shape [`glms_vec3_flipsign`](../../docs/core_catalog/bindings/math.lm2#L27632):**

  ```lm2
  math.linear\cglm\glms_vec3_flipsign(input_v)
  ```

  **Implementation in header:** [vec3.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-605) · [LMX adapter: math.lm2:27615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27615)

  Source: [vec3.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-605) · [LMX adapter: math.lm2:27615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27615) · [vec3.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-600) · [LMX adapter: math.lm2:27615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27615)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c2ef8bda19c8ad00).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_flipsign)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:27615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27615)

- [`math.linear\glms_vec3_floor`](../../docs/core_catalog/bindings/math.lm2#L27638)

  **Call shape [`glms_vec3_floor`](../../docs/core_catalog/bindings/math.lm2#L27638):**

  ```lm2
  math.linear\cglm\glms_vec3_floor(input_v)
  ```

  **Implementation in header:** [vec3-ext.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-245) · [LMX adapter: math.lm2:27615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27615)

  Source: [vec3-ext.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-245) · [LMX adapter: math.lm2:27615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27615) · [vec3-ext.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-240) · [LMX adapter: math.lm2:27615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27615)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_22aa4d62ce82de7b).

  **Further reading:** [DevDocs: floor (related C operation)](https://devdocs.io/c/numeric/math/floor) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec3_fract`](../../docs/core_catalog/bindings/math.lm2#L27643)

  **Call shape [`glms_vec3_fract`](../../docs/core_catalog/bindings/math.lm2#L27643):**

  ```lm2
  math.linear\cglm\glms_vec3_fract(input_v)
  ```

  **Implementation in header:** [vec3-ext.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-231) · [LMX adapter: math.lm2:27615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27615)

  Source: [vec3-ext.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-231) · [LMX adapter: math.lm2:27615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27615) · [vec3-ext.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-226) · [LMX adapter: math.lm2:27615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27615)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b5c74962a3cf112c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec3_hadd`](../../docs/core_catalog/bindings/math.lm2#L27715)

  **Call shape [`glms_vec3_hadd`](../../docs/core_catalog/bindings/math.lm2#L27715):**

  ```lm2
  math.linear\cglm\glms_vec3_hadd(input_v)
  ```

  **Implementation in header:** [vec3-ext.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-307) · [LMX adapter: math.lm2:27710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27710)

  Source: [vec3-ext.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-307) · [LMX adapter: math.lm2:27710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27710) · [vec3-ext.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-302) · [LMX adapter: math.lm2:27710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27710)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9843a9355c69a216).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec3_isinf`](../../docs/core_catalog/bindings/math.lm2#L27695)

  **Call shape [`glms_vec3_isinf`](../../docs/core_catalog/bindings/math.lm2#L27695):**

  ```lm2
  math.linear\cglm\glms_vec3_isinf(input_v)
  ```

  **Implementation in header:** [vec3-ext.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-177) · [LMX adapter: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27684)

  Source: [vec3-ext.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-177) · [LMX adapter: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27684) · [vec3-ext.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-173) · [LMX adapter: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27684)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_486e9bb8ce63947f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec3_isnan`](../../docs/core_catalog/bindings/math.lm2#L27700)

  **Call shape [`glms_vec3_isnan`](../../docs/core_catalog/bindings/math.lm2#L27700):**

  ```lm2
  math.linear\cglm\glms_vec3_isnan(input_v)
  ```

  **Implementation in header:** [vec3-ext.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-165) · [LMX adapter: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27684)

  Source: [vec3-ext.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-165) · [LMX adapter: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27684) · [vec3-ext.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-161) · [LMX adapter: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27684)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6d4d48192e07841a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec3_isvalid`](../../docs/core_catalog/bindings/math.lm2#L27706)

  **Call shape [`glms_vec3_isvalid`](../../docs/core_catalog/bindings/math.lm2#L27706):**

  ```lm2
  math.linear\cglm\glms_vec3_isvalid(input_v)
  ```

  **Implementation in header:** [vec3-ext.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-189) · [LMX adapter: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27684)

  Source: [vec3-ext.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-189) · [LMX adapter: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27684) · [vec3-ext.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-185) · [LMX adapter: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27684)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8e801ef0a6731c47).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec3_lerp`](../../docs/core_catalog/bindings/math.lm2#L22909)

  **Call shape [`glms_vec3_lerp`](../../docs/core_catalog/bindings/math.lm2#L22909):**

  ```lm2
  math.linear\cglm\glms_vec3_lerp(input_from input_to input_t)
  ```

  **Implementation in header:** [vec3.h:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-858) · [LMX adapter: math.lm2:22901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22901)

  Source: [vec3.h:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-858) · [LMX adapter: math.lm2:22901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22901) · [vec3.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-851) · [LMX adapter: math.lm2:22901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22901)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_603fd5e3e8592841).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_lerp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:22901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22901)

- [`math.linear\glms_vec3_lerpc`](../../docs/core_catalog/bindings/math.lm2#L22919)

  **Call shape [`glms_vec3_lerpc`](../../docs/core_catalog/bindings/math.lm2#L22919):**

  ```lm2
  math.linear\cglm\glms_vec3_lerpc(input_from input_to input_t)
  ```

  **Implementation in header:** [vec3.h:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-876) · [LMX adapter: math.lm2:22901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22901)

  Source: [vec3.h:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-876) · [LMX adapter: math.lm2:22901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22901) · [vec3.h:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-869) · [LMX adapter: math.lm2:22901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22901)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9463c2c6df32010b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_lerpc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:22901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22901)

- [`math.linear\glms_vec3_make`](../../docs/core_catalog/bindings/math.lm2#L9008)

  **Call shape [`glms_vec3_make`](../../docs/core_catalog/bindings/math.lm2#L9008):**

  ```lm2
  math.linear\cglm\glms_vec3_make(input_src)
  ```

  **Implementation in header:** [vec3.h:1073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1073) · [LMX adapter: math.lm2:9002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9002)

  Source: [vec3.h:1073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1073) · [LMX adapter: math.lm2:9002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9002) · [vec3.h:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1068) · [LMX adapter: math.lm2:9002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9002)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4aa2c8918fe88c1a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_make)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:9002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9002)

- [`math.linear\glms_vec3_max`](../../docs/core_catalog/bindings/math.lm2#L27720)

  **Call shape [`glms_vec3_max`](../../docs/core_catalog/bindings/math.lm2#L27720):**

  ```lm2
  math.linear\cglm\glms_vec3_max(input_v)
  ```

  **Implementation in header:** [vec3-ext.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-142) · [LMX adapter: math.lm2:27710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27710)

  Source: [vec3-ext.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-142) · [LMX adapter: math.lm2:27710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27710) · [vec3-ext.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-138) · [LMX adapter: math.lm2:27710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27710)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_56b8bc3ed632cc2e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L27015)

  **Call shape [`glms_vec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L27015):**

  ```lm2
  math.linear\cglm\glms_vec3_maxadd(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec3.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-480) · [LMX adapter: math.lm2:26991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26991)

  Source: [vec3.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-480) · [LMX adapter: math.lm2:26991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26991) · [vec3.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-474) · [LMX adapter: math.lm2:26991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26991)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_948406e9b939550e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_maxadd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:26991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26991)

- [`math.linear\glms_vec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L27023)

  **Call shape [`glms_vec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L27023):**

  ```lm2
  math.linear\cglm\glms_vec3_maxsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec3.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-576) · [LMX adapter: math.lm2:26991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26991)

  Source: [vec3.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-576) · [LMX adapter: math.lm2:26991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26991) · [vec3.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-570) · [LMX adapter: math.lm2:26991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26991)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_067adbe0b9800114).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_maxsub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:26991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26991)

- [`math.linear\glms_vec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L27121)

  **Call shape [`glms_vec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L27121):**

  ```lm2
  math.linear\cglm\glms_vec3_maxv(input_a input_b)
  ```

  **Implementation in header:** [vec3.h:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-796) · [LMX adapter: math.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27075)

  Source: [vec3.h:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-796) · [LMX adapter: math.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27075) · [vec3.h:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-790) · [LMX adapter: math.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27075)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6dd1b0411a0f8d16).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_maxv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27075)

- [`math.linear\glms_vec3_min`](../../docs/core_catalog/bindings/math.lm2#L27725)

  **Call shape [`glms_vec3_min`](../../docs/core_catalog/bindings/math.lm2#L27725):**

  ```lm2
  math.linear\cglm\glms_vec3_min(input_v)
  ```

  **Implementation in header:** [vec3-ext.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-153) · [LMX adapter: math.lm2:27710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27710)

  Source: [vec3-ext.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-153) · [LMX adapter: math.lm2:27710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27710) · [vec3-ext.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-149) · [LMX adapter: math.lm2:27710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27710)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b2550161eb11a13a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L27031)

  **Call shape [`glms_vec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L27031):**

  ```lm2
  math.linear\cglm\glms_vec3_minadd(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec3.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-496) · [LMX adapter: math.lm2:26991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26991)

  Source: [vec3.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-496) · [LMX adapter: math.lm2:26991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26991) · [vec3.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-490) · [LMX adapter: math.lm2:26991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26991)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6597c9c3da13fd5a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_minadd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:26991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26991)

- [`math.linear\glms_vec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L27039)

  **Call shape [`glms_vec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L27039):**

  ```lm2
  math.linear\cglm\glms_vec3_minsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec3.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-592) · [LMX adapter: math.lm2:26991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26991)

  Source: [vec3.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-592) · [LMX adapter: math.lm2:26991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26991) · [vec3.h:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-586) · [LMX adapter: math.lm2:26991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26991)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_181998fe3b5aeaf4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_minsub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:26991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26991)

- [`math.linear\glms_vec3_minv`](../../docs/core_catalog/bindings/math.lm2#L27127)

  **Call shape [`glms_vec3_minv`](../../docs/core_catalog/bindings/math.lm2#L27127):**

  ```lm2
  math.linear\cglm\glms_vec3_minv(input_a input_b)
  ```

  **Implementation in header:** [vec3.h:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-811) · [LMX adapter: math.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27075)

  Source: [vec3.h:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-811) · [LMX adapter: math.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27075) · [vec3.h:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-805) · [LMX adapter: math.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27075)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_03046bf8b525759a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_minv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27075)

- [`math.linear\glms_vec3_mix`](../../docs/core_catalog/bindings/math.lm2#L22926)

  **Call shape [`glms_vec3_mix`](../../docs/core_catalog/bindings/math.lm2#L22926):**

  ```lm2
  math.linear\cglm\glms_vec3_mix(input_from input_to input_t)
  ```

  **Implementation in header:** [vec3.h:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-894) · [LMX adapter: math.lm2:22901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22901)

  Source: [vec3.h:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-894) · [LMX adapter: math.lm2:22901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22901) · [vec3.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-887) · [LMX adapter: math.lm2:22901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22901)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_aabc04b2afaaff26).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_mix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:22901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22901)

- [`math.linear\glms_vec3_mixc`](../../docs/core_catalog/bindings/math.lm2#L22936)

  **Call shape [`glms_vec3_mixc`](../../docs/core_catalog/bindings/math.lm2#L22936):**

  ```lm2
  math.linear\cglm\glms_vec3_mixc(input_from input_to input_t)
  ```

  **Implementation in header:** [vec3.h:912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-912) · [LMX adapter: math.lm2:22901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22901)

  Source: [vec3.h:912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-912) · [LMX adapter: math.lm2:22901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22901) · [vec3.h:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-905) · [LMX adapter: math.lm2:22901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22901)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e4215b3dbae26f87).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_mixc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:22901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22901)

- [`math.linear\glms_vec3_mods`](../../docs/core_catalog/bindings/math.lm2#L22663)

  **Call shape [`glms_vec3_mods`](../../docs/core_catalog/bindings/math.lm2#L22663):**

  ```lm2
  math.linear\cglm\glms_vec3_mods(input_v input_s)
  ```

  **Implementation in header:** [vec3-ext.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-260) · [LMX adapter: math.lm2:22655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22655)

  Source: [vec3-ext.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-260) · [LMX adapter: math.lm2:22655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22655) · [vec3-ext.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-255) · [LMX adapter: math.lm2:22655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22655)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_23e15f500d04a4ed).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec3_mul`](../../docs/core_catalog/bindings/math.lm2#L27133)

  **Call shape [`glms_vec3_mul`](../../docs/core_catalog/bindings/math.lm2#L27133):**

  ```lm2
  math.linear\cglm\glms_vec3_mul(input_a input_b)
  ```

  **Implementation in header:** [vec3.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-339) · [LMX adapter: math.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27075)

  Source: [vec3.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-339) · [LMX adapter: math.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27075) · [vec3.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-333) · [LMX adapter: math.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27075)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1d33174bc64d1280).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27075)

- [`math.linear\glms_vec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L27047)

  **Call shape [`glms_vec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L27047):**

  ```lm2
  math.linear\cglm\glms_vec3_muladd(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec3.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-448) · [LMX adapter: math.lm2:26991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26991)

  Source: [vec3.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-448) · [LMX adapter: math.lm2:26991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26991) · [vec3.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-442) · [LMX adapter: math.lm2:26991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26991)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_50c48be4132804bc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_muladd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:26991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26991)

- [`math.linear\glms_vec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L22710)

  **Call shape [`glms_vec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L22710):**

  ```lm2
  math.linear\cglm\glms_vec3_muladds(input_a input_s input_dest)
  ```

  **Implementation in header:** [vec3.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-464) · [LMX adapter: math.lm2:22699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22699)

  Source: [vec3.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-464) · [LMX adapter: math.lm2:22699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22699) · [vec3.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-458) · [LMX adapter: math.lm2:22699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22699)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_34f9417bd4c3ed84).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_muladds)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:22699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22699)

- [`math.linear\glms_vec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L27055)

  **Call shape [`glms_vec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L27055):**

  ```lm2
  math.linear\cglm\glms_vec3_mulsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec3.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-544) · [LMX adapter: math.lm2:26991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26991)

  Source: [vec3.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-544) · [LMX adapter: math.lm2:26991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26991) · [vec3.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-538) · [LMX adapter: math.lm2:26991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26991)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8ddcca4c953aa3d3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_mulsub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:26991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26991)

- [`math.linear\glms_vec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L22719)

  **Call shape [`glms_vec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L22719):**

  ```lm2
  math.linear\cglm\glms_vec3_mulsubs(input_a input_s input_dest)
  ```

  **Implementation in header:** [vec3.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-560) · [LMX adapter: math.lm2:22699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22699)

  Source: [vec3.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-560) · [LMX adapter: math.lm2:22699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22699) · [vec3.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-554) · [LMX adapter: math.lm2:22699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22699)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_baa40c9b3c5f919f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_mulsubs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:22699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22699)

- [`math.linear\glms_vec3_negate`](../../docs/core_catalog/bindings/math.lm2#L27648)

  **Call shape [`glms_vec3_negate`](../../docs/core_catalog/bindings/math.lm2#L27648):**

  ```lm2
  math.linear\cglm\glms_vec3_negate(input_v)
  ```

  **Implementation in header:** [vec3.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-618) · [LMX adapter: math.lm2:27615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27615)

  Source: [vec3.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-618) · [LMX adapter: math.lm2:27615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27615) · [vec3.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-613) · [LMX adapter: math.lm2:27615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27615)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2d731c5adf682a2e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_negate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:27615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27615)

- [`math.linear\glms_vec3_norm`](../../docs/core_catalog/bindings/math.lm2#L27730)

  **Call shape [`glms_vec3_norm`](../../docs/core_catalog/bindings/math.lm2#L27730):**

  ```lm2
  math.linear\cglm\glms_vec3_norm(input_v)
  ```

  **Implementation in header:** [vec3.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-227) · [LMX adapter: math.lm2:27710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27710)

  Source: [vec3.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-227) · [LMX adapter: math.lm2:27710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27710) · [vec3.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-221) · [LMX adapter: math.lm2:27710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27710)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fcdf0c42f11f6bb4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_norm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:27710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27710)

- [`math.linear\glms_vec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L27736)

  **Call shape [`glms_vec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L27736):**

  ```lm2
  math.linear\cglm\glms_vec3_norm2(input_v)
  ```

  **Implementation in header:** [vec3.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-214) · [LMX adapter: math.lm2:27710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27710)

  Source: [vec3.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-214) · [LMX adapter: math.lm2:27710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27710) · [vec3.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-208) · [LMX adapter: math.lm2:27710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27710)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c967c2f50ea74625).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_norm2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:27710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27710)

- [`math.linear\glms_vec3_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L27742)

  **Call shape [`glms_vec3_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L27742):**

  ```lm2
  math.linear\cglm\glms_vec3_norm_inf(input_v)
  ```

  **Implementation in header:** [vec3.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-266) · [LMX adapter: math.lm2:27710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27710)

  Source: [vec3.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-266) · [LMX adapter: math.lm2:27710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27710) · [vec3.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-260) · [LMX adapter: math.lm2:27710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27710)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_11c27a1ccfc645d8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_norm_inf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:27710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27710)

- [`math.linear\glms_vec3_norm_one`](../../docs/core_catalog/bindings/math.lm2#L27748)

  **Call shape [`glms_vec3_norm_one`](../../docs/core_catalog/bindings/math.lm2#L27748):**

  ```lm2
  math.linear\cglm\glms_vec3_norm_one(input_v)
  ```

  **Implementation in header:** [vec3.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-247) · [LMX adapter: math.lm2:27710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27710)

  Source: [vec3.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-247) · [LMX adapter: math.lm2:27710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27710) · [vec3.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-241) · [LMX adapter: math.lm2:27710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27710)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_447f2dc6aa913e21).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_norm_one)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:27710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27710)

- [`math.linear\glms_vec3_normalize`](../../docs/core_catalog/bindings/math.lm2#L27653)

  **Call shape [`glms_vec3_normalize`](../../docs/core_catalog/bindings/math.lm2#L27653):**

  ```lm2
  math.linear\cglm\glms_vec3_normalize(input_v)
  ```

  **Implementation in header:** [vec3.h:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-631) · [LMX adapter: math.lm2:27615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27615)

  Source: [vec3.h:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-631) · [LMX adapter: math.lm2:27615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27615) · [vec3.h:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-626) · [LMX adapter: math.lm2:27615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27615)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_80dfeaf4260e98a4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_normalize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:27615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27615)

- [`math.linear\glms_vec3_one`](../../docs/core_catalog/bindings/math.lm2#L24505)

  **Call shape [`glms_vec3_one`](../../docs/core_catalog/bindings/math.lm2#L24505):**

  ```lm2
  math.linear\cglm\glms_vec3_one()
  ```

  **Implementation in header:** [vec3.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-181) · [LMX adapter: math.lm2:24500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24500)

  Source: [vec3.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-181) · [LMX adapter: math.lm2:24500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24500)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_acd7d0c799000898).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec3_ortho`](../../docs/core_catalog/bindings/math.lm2#L27659)

  **Call shape [`glms_vec3_ortho`](../../docs/core_catalog/bindings/math.lm2#L27659):**

  ```lm2
  math.linear\cglm\glms_vec3_ortho(input_v)
  ```

  **Implementation in header:** [vec3.h:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-825) · [LMX adapter: math.lm2:27615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27615)

  Source: [vec3.h:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-825) · [LMX adapter: math.lm2:27615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27615) · [vec3.h:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-820) · [LMX adapter: math.lm2:27615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27615)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9aa6d663e412c42b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: vec3.h:1 (cglm: glms_vec3_ortho)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:27615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27615)

- [`math.linear\glms_vec3_pack`](../../docs/core_catalog/bindings/math.lm2#L22578)

  **Call shape [`glms_vec3_pack`](../../docs/core_catalog/bindings/math.lm2#L22578):**

  ```lm2
  math.linear\cglm\glms_vec3_pack(input_dst input_src input_len)
  ```

  **Implementation in header:** [vec3.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-136) · [LMX adapter: math.lm2:22567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22567)

  Source: [vec3.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-136) · [LMX adapter: math.lm2:22567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22567) · [vec3.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-130) · [LMX adapter: math.lm2:22567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22567)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6b9bdef2c87f24b0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_pack)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:22567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22567)

- [`math.linear\glms_vec3_print`](../../docs/core_catalog/bindings/math.lm2#L22403)

  **Call shape [`glms_vec3_print`](../../docs/core_catalog/bindings/math.lm2#L22403):**

  ```lm2
  math.linear\cglm\glms_vec3_print(input_vec input_ostream)
  ```

  **Implementation in header:** [io.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-63) · [LMX adapter: math.lm2:22397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22397)

  Source: [io.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-63) · [LMX adapter: math.lm2:22397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22397) · [io.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-63) · [LMX adapter: math.lm2:22397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22397)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2593f727a7f0ba48).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec3_proj`](../../docs/core_catalog/bindings/math.lm2#L27139)

  **Call shape [`glms_vec3_proj`](../../docs/core_catalog/bindings/math.lm2#L27139):**

  ```lm2
  math.linear\cglm\glms_vec3_proj(input_a input_b)
  ```

  **Implementation in header:** [vec3.h:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-740) · [LMX adapter: math.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27075)

  Source: [vec3.h:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-740) · [LMX adapter: math.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27075) · [vec3.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-734) · [LMX adapter: math.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27075)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_be54926ecdb05255).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_proj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27075)

- [`math.linear\glms_vec3_reflect`](../../docs/core_catalog/bindings/math.lm2#L27776)

  **Call shape [`glms_vec3_reflect`](../../docs/core_catalog/bindings/math.lm2#L27776):**

  ```lm2
  math.linear\cglm\glms_vec3_reflect(input_v input_n)
  ```

  **Implementation in header:** [vec3.h:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1106) · [LMX adapter: math.lm2:27770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27770)

  Source: [vec3.h:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1106) · [LMX adapter: math.lm2:27770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27770) · [vec3.h:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1106) · [LMX adapter: math.lm2:27770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27770)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6012c5d681390d3f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec3_refract`](../../docs/core_catalog/bindings/math.lm2#L22984)

  **Call shape [`glms_vec3_refract`](../../docs/core_catalog/bindings/math.lm2#L22984):**

  ```lm2
  math.linear\cglm\glms_vec3_refract(input_v input_n input_eta input_dest)
  ```

  **Implementation in header:** [vec3.h:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1128) · [LMX adapter: math.lm2:22970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22970)

  Source: [vec3.h:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1128) · [LMX adapter: math.lm2:22970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22970) · [vec3.h:1122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1122) · [LMX adapter: math.lm2:22970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22970)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6465146e9f7c047f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_refract)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:22970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22970)

- [`math.linear\glms_vec3_rotate`](../../docs/core_catalog/bindings/math.lm2#L22750)

  **Call shape [`glms_vec3_rotate`](../../docs/core_catalog/bindings/math.lm2#L22750):**

  ```lm2
  math.linear\cglm\glms_vec3_rotate(input_v input_angle input_axis)
  ```

  **Implementation in header:** [vec3.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-690) · [LMX adapter: math.lm2:22738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22738)

  Source: [vec3.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-690) · [LMX adapter: math.lm2:22738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22738) · [vec3.h:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-685) · [LMX adapter: math.lm2:22738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22738)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8ca080b5dc2fc91b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_rotate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:22738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22738)

- [`math.linear\glms_vec3_rotate_m3`](../../docs/core_catalog/bindings/math.lm2#L16862)

  **Call shape [`glms_vec3_rotate_m3`](../../docs/core_catalog/bindings/math.lm2#L16862):**

  ```lm2
  math.linear\cglm\glms_vec3_rotate_m3(input_m input_v)
  ```

  **Implementation in header:** [vec3.h:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-725) · [LMX adapter: math.lm2:16848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16848)

  Source: [vec3.h:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-725) · [LMX adapter: math.lm2:16848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16848) · [vec3.h:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-719) · [LMX adapter: math.lm2:16848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16848)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7d382ed94a702531).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_rotate_m3)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:16848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16848)

- [`math.linear\glms_vec3_rotate_m4`](../../docs/core_catalog/bindings/math.lm2#L19512)

  **Call shape [`glms_vec3_rotate_m4`](../../docs/core_catalog/bindings/math.lm2#L19512):**

  ```lm2
  math.linear\cglm\glms_vec3_rotate_m4(input_m input_v)
  ```

  **Implementation in header:** [vec3.h:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-710) · [LMX adapter: math.lm2:19505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19505)

  Source: [vec3.h:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-710) · [LMX adapter: math.lm2:19505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19505) · [vec3.h:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-704) · [LMX adapter: math.lm2:19505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19505)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_08ba83d415aa8263).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_rotate_m4)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:19505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19505)

- [`math.linear\glms_vec3_scale`](../../docs/core_catalog/bindings/math.lm2#L22670)

  **Call shape [`glms_vec3_scale`](../../docs/core_catalog/bindings/math.lm2#L22670):**

  ```lm2
  math.linear\cglm\glms_vec3_scale(input_v input_s)
  ```

  **Implementation in header:** [vec3.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-354) · [LMX adapter: math.lm2:22655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22655)

  Source: [vec3.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-354) · [LMX adapter: math.lm2:22655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22655) · [vec3.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-349) · [LMX adapter: math.lm2:22655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22655)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_db6f55636e4ba507).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:22655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22655)

- [`math.linear\glms_vec3_scale_as`](../../docs/core_catalog/bindings/math.lm2#L22678)

  **Call shape [`glms_vec3_scale_as`](../../docs/core_catalog/bindings/math.lm2#L22678):**

  ```lm2
  math.linear\cglm\glms_vec3_scale_as(input_v input_s)
  ```

  **Implementation in header:** [vec3.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-369) · [LMX adapter: math.lm2:22655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22655)

  Source: [vec3.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-369) · [LMX adapter: math.lm2:22655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22655) · [vec3.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-364) · [LMX adapter: math.lm2:22655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22655)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a32456939283c54b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_scale_as)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:22655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22655)

- [`math.linear\glms_vec3_sign`](../../docs/core_catalog/bindings/math.lm2#L27664)

  **Call shape [`glms_vec3_sign`](../../docs/core_catalog/bindings/math.lm2#L27664):**

  ```lm2
  math.linear\cglm\glms_vec3_sign(input_v)
  ```

  **Implementation in header:** [vec3-ext.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-203) · [LMX adapter: math.lm2:27615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27615)

  Source: [vec3-ext.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-203) · [LMX adapter: math.lm2:27615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27615) · [vec3-ext.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-198) · [LMX adapter: math.lm2:27615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27615)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4892e614cd8911e9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec3_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L22943)

  **Call shape [`glms_vec3_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L22943):**

  ```lm2
  math.linear\cglm\glms_vec3_smoothinterp(input_from input_to input_t)
  ```

  **Implementation in header:** [vec3.h:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-977) · [LMX adapter: math.lm2:22901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22901)

  Source: [vec3.h:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-977) · [LMX adapter: math.lm2:22901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22901) · [vec3.h:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-970) · [LMX adapter: math.lm2:22901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22901)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_70eaabf6b9ff3238).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_smoothinterp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:22901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22901)

- [`math.linear\glms_vec3_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L22953)

  **Call shape [`glms_vec3_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L22953):**

  ```lm2
  math.linear\cglm\glms_vec3_smoothinterpc(input_from input_to input_t)
  ```

  **Implementation in header:** [vec3.h:995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-995) · [LMX adapter: math.lm2:22901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22901)

  Source: [vec3.h:995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-995) · [LMX adapter: math.lm2:22901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22901) · [vec3.h:988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-988) · [LMX adapter: math.lm2:22901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22901)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_63a42aaf2f26ef01).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_smoothinterpc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:22901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22901)

- [`math.linear\glms_vec3_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L27409)

  **Call shape [`glms_vec3_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L27409):**

  ```lm2
  math.linear\cglm\glms_vec3_smoothstep(input_edge0 input_edge1 input_x)
  ```

  **Implementation in header:** [vec3.h:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-959) · [LMX adapter: math.lm2:27399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27399)

  Source: [vec3.h:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-959) · [LMX adapter: math.lm2:27399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27399) · [vec3.h:952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-952) · [LMX adapter: math.lm2:27399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27399)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e1ca0db4eaead2d4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_smoothstep)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:27399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27399)

- [`math.linear\glms_vec3_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L14181)

  **Call shape [`glms_vec3_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L14181):**

  ```lm2
  math.linear\cglm\glms_vec3_smoothstep_uni(input_edge0 input_edge1 input_x)
  ```

  **Implementation in header:** [vec3.h:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-943) · [LMX adapter: math.lm2:14170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14170)

  Source: [vec3.h:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-943) · [LMX adapter: math.lm2:14170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14170) · [vec3.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-936) · [LMX adapter: math.lm2:14170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14170)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_aeb9bc2769a9f901).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_smoothstep_uni)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:14170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14170)

- [`math.linear\glms_vec3_sqrt`](../../docs/core_catalog/bindings/math.lm2#L27669)

  **Call shape [`glms_vec3_sqrt`](../../docs/core_catalog/bindings/math.lm2#L27669):**

  ```lm2
  math.linear\cglm\glms_vec3_sqrt(input_v)
  ```

  **Implementation in header:** [vec3-ext.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-319) · [LMX adapter: math.lm2:27615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27615)

  Source: [vec3-ext.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-319) · [LMX adapter: math.lm2:27615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27615) · [vec3-ext.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-314) · [LMX adapter: math.lm2:27615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27615)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5272e17235644426).

  **Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec3_step`](../../docs/core_catalog/bindings/math.lm2#L27420)

  **Call shape [`glms_vec3_step`](../../docs/core_catalog/bindings/math.lm2#L27420):**

  ```lm2
  math.linear\cglm\glms_vec3_step(input_edge input_x)
  ```

  **Implementation in header:** [vec3.h:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-927) · [LMX adapter: math.lm2:27413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27413)

  Source: [vec3.h:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-927) · [LMX adapter: math.lm2:27413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27413) · [vec3.h:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-921) · [LMX adapter: math.lm2:27413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27413)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_97a66ca75c1085ea).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_step)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:27413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27413)

- [`math.linear\glms_vec3_stepr`](../../docs/core_catalog/bindings/math.lm2#L22618)

  **Call shape [`glms_vec3_stepr`](../../docs/core_catalog/bindings/math.lm2#L22618):**

  ```lm2
  math.linear\cglm\glms_vec3_stepr(input_edge input_x)
  ```

  **Implementation in header:** [vec3-ext.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-292) · [LMX adapter: math.lm2:22609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22609)

  Source: [vec3-ext.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-292) · [LMX adapter: math.lm2:22609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22609) · [vec3-ext.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-286) · [LMX adapter: math.lm2:22609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22609)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0aee1d251a510cc8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec3_steps`](../../docs/core_catalog/bindings/math.lm2#L14622)

  **Call shape [`glms_vec3_steps`](../../docs/core_catalog/bindings/math.lm2#L14622):**

  ```lm2
  math.linear\cglm\glms_vec3_steps(input_edge input_x)
  ```

  **Implementation in header:** [vec3-ext.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-276) · [LMX adapter: math.lm2:14613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14613)

  Source: [vec3-ext.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-276) · [LMX adapter: math.lm2:14613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14613) · [vec3-ext.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-270) · [LMX adapter: math.lm2:14613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14613)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1141915c61ce4ccd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec3_sub`](../../docs/core_catalog/bindings/math.lm2#L27145)

  **Call shape [`glms_vec3_sub`](../../docs/core_catalog/bindings/math.lm2#L27145):**

  ```lm2
  math.linear\cglm\glms_vec3_sub(input_a input_b)
  ```

  **Implementation in header:** [vec3.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-309) · [LMX adapter: math.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27075)

  Source: [vec3.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-309) · [LMX adapter: math.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27075) · [vec3.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-303) · [LMX adapter: math.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27075)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f7478b4de59be2c7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27075)

- [`math.linear\glms_vec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L27063)

  **Call shape [`glms_vec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L27063):**

  ```lm2
  math.linear\cglm\glms_vec3_subadd(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec3.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-432) · [LMX adapter: math.lm2:26991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26991)

  Source: [vec3.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-432) · [LMX adapter: math.lm2:26991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26991) · [vec3.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-426) · [LMX adapter: math.lm2:26991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26991)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1f940d7137c01b67).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_subadd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:26991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26991)

- [`math.linear\glms_vec3_subs`](../../docs/core_catalog/bindings/math.lm2#L22605)

  **Call shape [`glms_vec3_subs`](../../docs/core_catalog/bindings/math.lm2#L22605):**

  ```lm2
  math.linear\cglm\glms_vec3_subs(input_a input_s)
  ```

  **Implementation in header:** [vec3.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-324) · [LMX adapter: math.lm2:22583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22583)

  Source: [vec3.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-324) · [LMX adapter: math.lm2:22583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22583) · [vec3.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-318) · [LMX adapter: math.lm2:22583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22583)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4ece61445a085bd7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_subs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:22583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22583)

- [`math.linear\glms_vec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L27071)

  **Call shape [`glms_vec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L27071):**

  ```lm2
  math.linear\cglm\glms_vec3_subsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec3.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-512) · [LMX adapter: math.lm2:26991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26991)

  Source: [vec3.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-512) · [LMX adapter: math.lm2:26991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26991) · [vec3.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-506) · [LMX adapter: math.lm2:26991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26991)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_83971dc735e5c96a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_subsub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:26991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26991)

- [`math.linear\glms_vec3_swizzle`](../../docs/core_catalog/bindings/math.lm2#L22776)

  **Call shape [`glms_vec3_swizzle`](../../docs/core_catalog/bindings/math.lm2#L22776):**

  ```lm2
  math.linear\cglm\glms_vec3_swizzle(input_v input_mask)
  ```

  **Implementation in header:** [vec3.h:1059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1059) · [LMX adapter: math.lm2:22769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22769)

  Source: [vec3.h:1059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1059) · [LMX adapter: math.lm2:22769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22769) · [vec3.h:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1054) · [LMX adapter: math.lm2:22769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22769)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_417d81c980cd9d3d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_swizzle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:22769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22769)

- [`math.linear\glms_vec3_unpack`](../../docs/core_catalog/bindings/math.lm2#L20972)

  **Call shape [`glms_vec3_unpack`](../../docs/core_catalog/bindings/math.lm2#L20972):**

  ```lm2
  math.linear\cglm\glms_vec3_unpack(input_dst input_src input_len)
  ```

  **Implementation in header:** [vec3.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-153) · [LMX adapter: math.lm2:20961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20961)

  Source: [vec3.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-153) · [LMX adapter: math.lm2:20961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20961) · [vec3.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-147) · [LMX adapter: math.lm2:20961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20961)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e23bc4d8c721dc66).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1 (cglm: glms_vec3_unpack)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1) · [LMX adapter: math.lm2:20961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20961)

- [`math.linear\glms_vec3_zero`](../../docs/core_catalog/bindings/math.lm2#L24510)

  **Call shape [`glms_vec3_zero`](../../docs/core_catalog/bindings/math.lm2#L24510):**

  ```lm2
  math.linear\cglm\glms_vec3_zero()
  ```

  **Implementation in header:** [vec3.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-168) · [LMX adapter: math.lm2:24500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24500)

  Source: [vec3.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-168) · [LMX adapter: math.lm2:24500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24500)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b7d2a6591338e2dc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\linmath\vec3_add`](../../docs/core_catalog/bindings/math.lm2#L34185)

  **Call shape [`vec3_add`](../../docs/core_catalog/bindings/math.lm2#L34185):**

  ```lm2
  math.linear\linmath\vec3_add(input_r input_a input_b)
  ```

  **Implementation in header:** [linmath.h:71 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34178) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34178)

  Source: [linmath.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34178)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_8837e9f7a560dfec).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:71 (linmath: vec3_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34178)

- [`math.linear\vec3_dup`](../../docs/core_catalog/bindings/math.lm2#L34150)

  **Call shape [`vec3_dup`](../../docs/core_catalog/bindings/math.lm2#L34150):**

  ```lm2
  math.linear\linmath\vec3_dup(input_r input_src)
  ```

  **Implementation in header:** [linmath.h:71 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34144) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34144)

  Source: [linmath.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34144)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_a86acfcb885e9437).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:71 (linmath: vec3_dup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34144)

- [`math.linear\vec3_len`](../../docs/core_catalog/bindings/math.lm2#L34427)

  **Call shape [`vec3_len`](../../docs/core_catalog/bindings/math.lm2#L34427):**

  ```lm2
  math.linear\linmath\vec3_len(input_v)
  ```

  <a id="worked-capi_42d5cad74d4b3777"></a>
  **LMX example · `vec3_len`**

  In two seconds an object moves 2, 3 and 6 metres along the three axes. The vector shift stores those components.

  ```lm2
  float: metres := math.linear\linmath\vec3_len(shift), speed := metres / 2.0
  ```

  The displacement is seven metres. Straight-line motion gives an average speed of 3.5 m/s.

  **Implementation in header:** [linmath.h:71 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34422) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34422)

  Source: [linmath.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34422)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_42d5cad74d4b3777).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:71 (linmath: vec3_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34422)

- [`math.linear\linmath\vec3_max`](../../docs/core_catalog/bindings/math.lm2#L34192)

  **Call shape [`vec3_max`](../../docs/core_catalog/bindings/math.lm2#L34192):**

  ```lm2
  math.linear\linmath\vec3_max(input_r input_a input_b)
  ```

  **Implementation in header:** [linmath.h:71 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34178) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34178)

  Source: [linmath.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34178)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_125370c9e087d9bb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:71 (linmath: vec3_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34178)

- [`math.linear\linmath\vec3_min`](../../docs/core_catalog/bindings/math.lm2#L34199)

  **Call shape [`vec3_min`](../../docs/core_catalog/bindings/math.lm2#L34199):**

  ```lm2
  math.linear\linmath\vec3_min(input_r input_a input_b)
  ```

  **Implementation in header:** [linmath.h:71 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34178) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34178)

  Source: [linmath.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34178)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_cc37153428952ed4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:71 (linmath: vec3_min)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34178)

- [`math.linear\vec3_mul_cross`](../../docs/core_catalog/bindings/math.lm2#L34206)

  **Call shape [`vec3_mul_cross`](../../docs/core_catalog/bindings/math.lm2#L34206):**

  ```lm2
  math.linear\linmath\vec3_mul_cross(input_r input_a input_b)
  ```

  **Implementation in header:** [linmath.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-74) · [LMX adapter: math.lm2:34178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34178)

  Source: [linmath.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-74) · [LMX adapter: math.lm2:34178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34178)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_c2c0d25870ffffef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cross product](https://en.wikipedia.org/wiki/Cross_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:74 (linmath: vec3_mul_cross)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-74) · [LMX adapter: math.lm2:34178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34178)

  <a id="scenario-linmath-triangle-normal"></a>
  **A triangle area and surface normal**

  The triangle has vertices A=(0,0,0), B=(3,0,0), C=(0,4,0). The cross product AB×AC is perpendicular to its plane; half its length is the triangle area. Normalization gives the surface direction.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"

  LinmathTriangleNormal:
      return: int
      run:
          math.linear\linmath\vec3:
              a := [0.0, 0.0, 0.0]
              b := [3.0, 0.0, 0.0]
              c := [0.0, 4.0, 0.0]
              ab := [0.0, 0.0, 0.0]
              ac := [0.0, 0.0, 0.0]
              cross := [0.0, 0.0, 0.0]
              normal := [0.0, 0.0, 0.0]
          math.linear\linmath\vec3_sub(ab b a)
          math.linear\linmath\vec3_sub(ac c a)
          math.linear\vec3_mul_cross(cross ab ac)
          float: area := 0.5 * math.linear\vec3_len(cross)
          Standard\assert(area > 0.0)
          math.linear\linmath\vec3_norm(normal cross)
          Standard\assert(area = 6.0)
          Standard\assert(normal[0] = 0.0)
          Standard\assert(normal[1] = 0.0)
          Standard\assert(normal[2] = 1.0)
          Standard\puts("area = 6; normal = (0, 0, 1)")
          return: 0
  ```

  The area is 6 and the unit normal points along positive Z: (0,0,1). Vertex order determines the normal orientation.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-triangle-normal.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-triangle-normal.lm3&lang=en&ref=main#line-1)

- [`math.linear\vec3_mul_inner`](../../docs/core_catalog/bindings/math.lm2#L34418)

  **Call shape [`vec3_mul_inner`](../../docs/core_catalog/bindings/math.lm2#L34418):**

  ```lm2
  math.linear\linmath\vec3_mul_inner(input_a input_b)
  ```

  **Implementation in header:** [linmath.h:71 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34412) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34412)

  Source: [linmath.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34412)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_02d076ab6e28e8e5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:71 (linmath: vec3_mul_inner)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34412)

- [`math.linear\linmath\vec3_norm`](../../docs/core_catalog/bindings/math.lm2#L34160)

  **Call shape [`vec3_norm`](../../docs/core_catalog/bindings/math.lm2#L34160):**

  ```lm2
  math.linear\linmath\vec3_norm(input_r input_v)
  ```

  **Implementation in header:** [linmath.h:71 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34154) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34154)

  Source: [linmath.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34154)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_d08e79c165afb3f4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:71 (linmath: vec3_norm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34154)

  <a id="scenario-linmath-unit-direction"></a>
  **A direction and one movement step**

  An object is at (1,2,3) and its target is (4,6,3). Subtract the coordinates, measure the distance, and normalize the vector to unit length. Scaling by 2 then gives a two-meter movement step.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"

  LinmathUnitDirection:
      return: int
      run:
          math.linear\linmath\vec3:
              start := [1.0, 2.0, 3.0]
              target := [4.0, 6.0, 3.0]
              difference := [0.0, 0.0, 0.0]
              direction := [0.0, 0.0, 0.0]
              step := [0.0, 0.0, 0.0]
          math.linear\linmath\vec3_sub(difference target start)
          float: distance := math.linear\vec3_len(difference)
          Standard\assert(distance > 0.0)
          math.linear\linmath\vec3_norm(direction difference)
          math.linear\linmath\vec3_scale(step direction 2.0)
          Standard\assert(math.fabs(distance - 5.0) < 1e-6)
          Standard\assert(math.fabs(math.linear\vec3_len(direction) - 1.0) < 1e-6)
          Standard\assert(math.fabs(step[0] - 1.2) < 1e-6)
          Standard\assert(math.fabs(step[1] - 1.6) < 1e-6)
          Standard\puts("distance = 5; step = (1.2, 1.6, 0)")
          return: 0
  ```

  The target is 5 units away. The unit direction is (0.6,0.8,0), and the two-meter displacement is (1.2,1.6,0).

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-unit-direction.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-unit-direction.lm3&lang=en&ref=main#line-1)

- [`math.linear\linmath\vec3_reflect`](../../docs/core_catalog/bindings/math.lm2#L34224)

  **Call shape [`vec3_reflect`](../../docs/core_catalog/bindings/math.lm2#L34224):**

  ```lm2
  math.linear\linmath\vec3_reflect(input_r input_v input_n)
  ```

  **Implementation in header:** [linmath.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-81) · [LMX adapter: math.lm2:34217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34217)

  Source: [linmath.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-81) · [LMX adapter: math.lm2:34217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34217)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_763aa2eac7af0f53).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:81 (linmath: vec3_reflect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-81) · [LMX adapter: math.lm2:34217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34217)

  <a id="scenario-linmath-reflection"></a>
  **Reflecting velocity from a plane**

  Velocity (3,−4,0) points toward a horizontal plane whose unit normal is (0,1,0). Reflect the velocity about this normal and check that its length is unchanged.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"

  LinmathReflection:
      return: int
      run:
          math.linear\linmath\vec3:
              incoming := [3.0, -4.0, 0.0]
              normal := [0.0, 1.0, 0.0]
              reflected := [0.0, 0.0, 0.0]
          math.linear\linmath\vec3_reflect(reflected incoming normal)
          Standard\assert(reflected[0] = 3.0)
          Standard\assert(reflected[1] = 4.0)
          Standard\assert(reflected[2] = 0.0)
          Standard\assert(math.linear\vec3_len(reflected) = math.linear\vec3_len(incoming))
          Standard\puts("reflected velocity = (3, 4, 0); speed = 5")
          return: 0
  ```

  The reflected velocity is (3,4,0): the component along the plane is preserved, while the perpendicular component changes sign. Speed remains 5.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-reflection.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-reflection.lm3&lang=en&ref=main#line-1)

- [`math.linear\linmath\vec3_scale`](../../docs/core_catalog/bindings/math.lm2#L34173)

  **Call shape [`vec3_scale`](../../docs/core_catalog/bindings/math.lm2#L34173):**

  ```lm2
  math.linear\linmath\vec3_scale(input_r input_v input_s)
  ```

  **Implementation in header:** [linmath.h:71 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34165) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34165)

  Source: [linmath.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34165)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_47a40462dc5b626b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:71 (linmath: vec3_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34165)

- [`math.linear\linmath\vec3_sub`](../../docs/core_catalog/bindings/math.lm2#L34213)

  **Call shape [`vec3_sub`](../../docs/core_catalog/bindings/math.lm2#L34213):**

  ```lm2
  math.linear\linmath\vec3_sub(input_r input_a input_b)
  ```

  **Implementation in header:** [linmath.h:71 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34178) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34178)

  Source: [linmath.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34178)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_70258d73d1786e94).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:71 (linmath: vec3_sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-71) · [LMX adapter: math.lm2:34178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34178)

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

- [`math.linear\glms_vec4`](../../docs/core_catalog/bindings/math.lm2#L22631)

  init vec4 using vec3

  **Result:** destination

  **Call shape [`glms_vec4`](../../docs/core_catalog/bindings/math.lm2#L22631):**

  ```lm2
  math.linear\cglm\glms_vec4(input_v3 input_last)
  ```

  **Implementation in header:** [vec4.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-105) · [LMX adapter: math.lm2:22622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22622)

  Source: [vec4.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-96) · [LMX adapter: math.lm2:22622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22622) · [vec4.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-105) · [LMX adapter: math.lm2:22622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22622)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_27f5c2b409eddfd1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_`](../../docs/core_catalog/bindings/math.lm2#L8886)

  **Call shape [`glms_vec4_`](../../docs/core_catalog/bindings/math.lm2#L8886):**

  ```lm2
  math.linear\cglm\glms_vec4_(input_arg1)
  ```

  <details>
  <summary>Implementation in header — source variants (76)</summary>

  - [applesimd.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=en#line-117) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4-ext.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-56) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4-ext.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-70) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4-ext.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-84) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4-ext.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-96) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4-ext.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-107) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4-ext.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-119) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4-ext.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-131) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4-ext.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-142) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4-ext.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-153) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4-ext.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-165) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4-ext.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-177) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4-ext.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-189) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4-ext.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-203) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4-ext.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-217) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4-ext.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-231) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4-ext.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-245) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4-ext.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-260) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4-ext.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-276) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4-ext.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-292) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4-ext.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-307) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4-ext.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-319) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-119) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-133) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-149) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-164) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-181) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-196) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-209) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-225) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-242) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-255) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-275) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-294) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-307) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-322) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-337) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-352) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-367) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-382) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-397) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-412) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-427) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-444) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-460) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-476) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-492) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-508) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-524) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-540) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-556) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-572) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-588) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-604) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-620) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-633) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-646) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-660) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-673) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-686) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-701) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-717) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-734) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-752) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-770) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-788) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-803) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-819) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-835) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-853) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-871) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-885) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-902) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-916) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-931) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)
  - [vec4.h:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-957) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)

  </details>

  Source: [applesimd.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=en#line-117) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879) · [applesimd.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=en#line-117) · [LMX adapter: math.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8879)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_54c8e81651d3b795).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_abs`](../../docs/core_catalog/bindings/math.lm2#L29011)

  **Call shape [`glms_vec4_abs`](../../docs/core_catalog/bindings/math.lm2#L29011):**

  ```lm2
  math.linear\cglm\glms_vec4_abs(input_v)
  ```

  **Implementation in header:** [vec4-ext.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-217) · [LMX adapter: math.lm2:29006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29006)

  Source: [vec4-ext.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-217) · [LMX adapter: math.lm2:29006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29006) · [vec4-ext.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-212) · [LMX adapter: math.lm2:29006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29006)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1d9ea45941771144).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_add`](../../docs/core_catalog/bindings/math.lm2#L28844)

  **Call shape [`glms_vec4_add`](../../docs/core_catalog/bindings/math.lm2#L28844):**

  ```lm2
  math.linear\cglm\glms_vec4_add(input_a input_b)
  ```

  **Implementation in header:** [vec4.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-307) · [LMX adapter: math.lm2:28838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28838)

  Source: [vec4.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-307) · [LMX adapter: math.lm2:28838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28838) · [vec4.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-301) · [LMX adapter: math.lm2:28838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28838)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_46655c46060f2799).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L28762)

  **Call shape [`glms_vec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L28762):**

  ```lm2
  math.linear\cglm\glms_vec4_addadd(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec4.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-444) · [LMX adapter: math.lm2:28754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28754)

  Source: [vec4.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-444) · [LMX adapter: math.lm2:28754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28754) · [vec4.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-438) · [LMX adapter: math.lm2:28754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28754)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_01e4f302652ce405).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_adds`](../../docs/core_catalog/bindings/math.lm2#L23727)

  **Call shape [`glms_vec4_adds`](../../docs/core_catalog/bindings/math.lm2#L23727):**

  ```lm2
  math.linear\cglm\glms_vec4_adds(input_v input_s)
  ```

  **Implementation in header:** [vec4.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-322) · [LMX adapter: math.lm2:23719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23719)

  Source: [vec4.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-322) · [LMX adapter: math.lm2:23719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23719) · [vec4.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-317) · [LMX adapter: math.lm2:23719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23719)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_13c146de46b41383).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L28770)

  **Call shape [`glms_vec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L28770):**

  ```lm2
  math.linear\cglm\glms_vec4_addsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec4.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-556) · [LMX adapter: math.lm2:28754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28754)

  Source: [vec4.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-556) · [LMX adapter: math.lm2:28754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28754) · [vec4.h:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-550) · [LMX adapter: math.lm2:28754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28754)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_427f29e8d8a301b4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_broadcast`](../../docs/core_catalog/bindings/math.lm2#L10010)

  **Call shape [`glms_vec4_broadcast`](../../docs/core_catalog/bindings/math.lm2#L10010):**

  ```lm2
  math.linear\cglm\glms_vec4_broadcast(input_val)
  ```

  **Implementation in header:** [vec4-ext.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-56) · [LMX adapter: math.lm2:10005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10005)

  Source: [vec4-ext.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-56) · [LMX adapter: math.lm2:10005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10005) · [vec4-ext.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-51) · [LMX adapter: math.lm2:10005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10005)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3eef1085c1f4019e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L23779)

  **Call shape [`glms_vec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L23779):**

  ```lm2
  math.linear\cglm\glms_vec4_clamp(input_v input_minVal input_maxVal)
  ```

  **Implementation in header:** [vec4.h:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-717) · [LMX adapter: math.lm2:23768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23768)

  Source: [vec4.h:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-717) · [LMX adapter: math.lm2:23768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23768) · [vec4.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-712) · [LMX adapter: math.lm2:23768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23768)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6ac3660d5c4ae0bf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_copy`](../../docs/core_catalog/bindings/math.lm2#L29016)

  **Call shape [`glms_vec4_copy`](../../docs/core_catalog/bindings/math.lm2#L29016):**

  ```lm2
  math.linear\cglm\glms_vec4_copy(input_v)
  ```

  **Implementation in header:** [vec4.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-133) · [LMX adapter: math.lm2:29006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29006)

  Source: [vec4.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-133) · [LMX adapter: math.lm2:29006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29006) · [vec4.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-128) · [LMX adapter: math.lm2:29006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29006)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_af10535fee7ffccb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_copy3`](../../docs/core_catalog/bindings/math.lm2#L29139)

  **Call shape [`glms_vec4_copy3`](../../docs/core_catalog/bindings/math.lm2#L29139):**

  ```lm2
  math.linear\cglm\glms_vec4_copy3(input_v)
  ```

  **Implementation in header:** [vec4.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-119) · [LMX adapter: math.lm2:29134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29134)

  Source: [vec4.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-119) · [LMX adapter: math.lm2:29134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29134) · [vec4.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-114) · [LMX adapter: math.lm2:29134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29134)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2beb2f9d652fe428).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_cubic`](../../docs/core_catalog/bindings/math.lm2#L9594)

  **Call shape [`glms_vec4_cubic`](../../docs/core_catalog/bindings/math.lm2#L9594):**

  ```lm2
  math.linear\cglm\glms_vec4_cubic(input_s)
  ```

  **Implementation in header:** [vec4.h:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-885) · [LMX adapter: math.lm2:9588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9588)

  Source: [vec4.h:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-885) · [LMX adapter: math.lm2:9588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9588) · [vec4.h:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-880) · [LMX adapter: math.lm2:9588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9588)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0d6116319278409f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_distance`](../../docs/core_catalog/bindings/math.lm2#L28906)

  **Call shape [`glms_vec4_distance`](../../docs/core_catalog/bindings/math.lm2#L28906):**

  ```lm2
  math.linear\cglm\glms_vec4_distance(input_a input_b)
  ```

  **Implementation in header:** [vec4.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-660) · [LMX adapter: math.lm2:28898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28898)

  Source: [vec4.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-660) · [LMX adapter: math.lm2:28898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28898) · [vec4.h:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-654) · [LMX adapter: math.lm2:28898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28898)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8e63efaf7271d44c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L28914)

  **Call shape [`glms_vec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L28914):**

  ```lm2
  math.linear\cglm\glms_vec4_distance2(input_a input_b)
  ```

  **Implementation in header:** [vec4.h:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-673) · [LMX adapter: math.lm2:28898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28898)

  Source: [vec4.h:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-673) · [LMX adapter: math.lm2:28898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28898) · [vec4.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-667) · [LMX adapter: math.lm2:28898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28898)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_294c93075f40bf2f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_div`](../../docs/core_catalog/bindings/math.lm2#L28850)

  **Call shape [`glms_vec4_div`](../../docs/core_catalog/bindings/math.lm2#L28850):**

  ```lm2
  math.linear\cglm\glms_vec4_div(input_a input_b)
  ```

  **Implementation in header:** [vec4.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-412) · [LMX adapter: math.lm2:28838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28838)

  Source: [vec4.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-412) · [LMX adapter: math.lm2:28838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28838) · [vec4.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-406) · [LMX adapter: math.lm2:28838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28838)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d90e3323b77c1682).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_divs`](../../docs/core_catalog/bindings/math.lm2#L23734)

  **Call shape [`glms_vec4_divs`](../../docs/core_catalog/bindings/math.lm2#L23734):**

  ```lm2
  math.linear\cglm\glms_vec4_divs(input_v input_s)
  ```

  **Implementation in header:** [vec4.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-427) · [LMX adapter: math.lm2:23719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23719)

  Source: [vec4.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-427) · [LMX adapter: math.lm2:23719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23719) · [vec4.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-422) · [LMX adapter: math.lm2:23719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23719)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_70977a8adeb5b6a6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_dot`](../../docs/core_catalog/bindings/math.lm2#L28922)

  **Call shape [`glms_vec4_dot`](../../docs/core_catalog/bindings/math.lm2#L28922):**

  ```lm2
  math.linear\cglm\glms_vec4_dot(input_a input_b)
  ```

  **Implementation in header:** [vec4.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-225) · [LMX adapter: math.lm2:28898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28898)

  Source: [vec4.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-225) · [LMX adapter: math.lm2:28898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28898) · [vec4.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-218) · [LMX adapter: math.lm2:28898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28898)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_af6680cd0453d897).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Dot product](https://en.wikipedia.org/wiki/Dot_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_eq`](../../docs/core_catalog/bindings/math.lm2#L23707)

  **Call shape [`glms_vec4_eq`](../../docs/core_catalog/bindings/math.lm2#L23707):**

  ```lm2
  math.linear\cglm\glms_vec4_eq(input_v input_val)
  ```

  **Implementation in header:** [vec4-ext.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-84) · [LMX adapter: math.lm2:23699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23699)

  Source: [vec4-ext.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-84) · [LMX adapter: math.lm2:23699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23699) · [vec4-ext.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-79) · [LMX adapter: math.lm2:23699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23699)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c175fd04810136f9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_eq_all`](../../docs/core_catalog/bindings/math.lm2#L29073)

  **Call shape [`glms_vec4_eq_all`](../../docs/core_catalog/bindings/math.lm2#L29073):**

  ```lm2
  math.linear\cglm\glms_vec4_eq_all(input_v)
  ```

  **Implementation in header:** [vec4-ext.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-107) · [LMX adapter: math.lm2:29067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29067)

  Source: [vec4-ext.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-107) · [LMX adapter: math.lm2:29067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29067) · [vec4-ext.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-103) · [LMX adapter: math.lm2:29067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29067)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7733a4989a8db280).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L23715)

  **Call shape [`glms_vec4_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L23715):**

  ```lm2
  math.linear\cglm\glms_vec4_eq_eps(input_v input_val)
  ```

  **Implementation in header:** [vec4-ext.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-96) · [LMX adapter: math.lm2:23699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23699)

  Source: [vec4-ext.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-96) · [LMX adapter: math.lm2:23699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23699) · [vec4-ext.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-91) · [LMX adapter: math.lm2:23699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23699)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b215170bf6120e62).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_eqv`](../../docs/core_catalog/bindings/math.lm2#L28886)

  **Call shape [`glms_vec4_eqv`](../../docs/core_catalog/bindings/math.lm2#L28886):**

  ```lm2
  math.linear\cglm\glms_vec4_eqv(input_a input_b)
  ```

  **Implementation in header:** [vec4-ext.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-119) · [LMX adapter: math.lm2:28878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28878)

  Source: [vec4-ext.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-119) · [LMX adapter: math.lm2:28878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28878) · [vec4-ext.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-114) · [LMX adapter: math.lm2:28878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28878)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_018fb35803797cc3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L28894)

  **Call shape [`glms_vec4_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L28894):**

  ```lm2
  math.linear\cglm\glms_vec4_eqv_eps(input_a input_b)
  ```

  **Implementation in header:** [vec4-ext.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-131) · [LMX adapter: math.lm2:28878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28878)

  Source: [vec4-ext.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-131) · [LMX adapter: math.lm2:28878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28878) · [vec4-ext.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-126) · [LMX adapter: math.lm2:28878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28878)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7b0185a5d109b64f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_fill`](../../docs/core_catalog/bindings/math.lm2#L10015)

  **Call shape [`glms_vec4_fill`](../../docs/core_catalog/bindings/math.lm2#L10015):**

  ```lm2
  math.linear\cglm\glms_vec4_fill(input_val)
  ```

  **Implementation in header:** [vec4-ext.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-70) · [LMX adapter: math.lm2:10005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10005)

  Source: [vec4-ext.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-70) · [LMX adapter: math.lm2:10005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10005) · [vec4-ext.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-65) · [LMX adapter: math.lm2:10005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10005)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9d4f1c6608f8c3d5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_floor`](../../docs/core_catalog/bindings/math.lm2#L29022)

  **Call shape [`glms_vec4_floor`](../../docs/core_catalog/bindings/math.lm2#L29022):**

  ```lm2
  math.linear\cglm\glms_vec4_floor(input_v)
  ```

  **Implementation in header:** [vec4-ext.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-245) · [LMX adapter: math.lm2:29006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29006)

  Source: [vec4-ext.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-245) · [LMX adapter: math.lm2:29006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29006) · [vec4-ext.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-240) · [LMX adapter: math.lm2:29006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29006)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2d5df7f7d5bf2b07).

  **Further reading:** [DevDocs: floor (related C operation)](https://devdocs.io/c/numeric/math/floor) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_fract`](../../docs/core_catalog/bindings/math.lm2#L29027)

  **Call shape [`glms_vec4_fract`](../../docs/core_catalog/bindings/math.lm2#L29027):**

  ```lm2
  math.linear\cglm\glms_vec4_fract(input_v)
  ```

  **Implementation in header:** [vec4-ext.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-231) · [LMX adapter: math.lm2:29006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29006)

  Source: [vec4-ext.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-231) · [LMX adapter: math.lm2:29006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29006) · [vec4-ext.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-226) · [LMX adapter: math.lm2:29006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29006)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0f37d191e4f5840c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_hadd`](../../docs/core_catalog/bindings/math.lm2#L29098)

  **Call shape [`glms_vec4_hadd`](../../docs/core_catalog/bindings/math.lm2#L29098):**

  ```lm2
  math.linear\cglm\glms_vec4_hadd(input_v)
  ```

  **Implementation in header:** [vec4-ext.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-307) · [LMX adapter: math.lm2:29093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29093)

  Source: [vec4-ext.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-307) · [LMX adapter: math.lm2:29093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29093) · [vec4-ext.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-302) · [LMX adapter: math.lm2:29093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29093)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2bcd7a61c374563d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_isinf`](../../docs/core_catalog/bindings/math.lm2#L29078)

  **Call shape [`glms_vec4_isinf`](../../docs/core_catalog/bindings/math.lm2#L29078):**

  ```lm2
  math.linear\cglm\glms_vec4_isinf(input_v)
  ```

  **Implementation in header:** [vec4-ext.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-177) · [LMX adapter: math.lm2:29067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29067)

  Source: [vec4-ext.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-177) · [LMX adapter: math.lm2:29067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29067) · [vec4-ext.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-173) · [LMX adapter: math.lm2:29067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29067)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_55e814e3c32df070).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_isnan`](../../docs/core_catalog/bindings/math.lm2#L29083)

  **Call shape [`glms_vec4_isnan`](../../docs/core_catalog/bindings/math.lm2#L29083):**

  ```lm2
  math.linear\cglm\glms_vec4_isnan(input_v)
  ```

  **Implementation in header:** [vec4-ext.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-165) · [LMX adapter: math.lm2:29067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29067)

  Source: [vec4-ext.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-165) · [LMX adapter: math.lm2:29067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29067) · [vec4-ext.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-161) · [LMX adapter: math.lm2:29067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29067)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a6c41a2d4f7ae72a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_isvalid`](../../docs/core_catalog/bindings/math.lm2#L29089)

  **Call shape [`glms_vec4_isvalid`](../../docs/core_catalog/bindings/math.lm2#L29089):**

  ```lm2
  math.linear\cglm\glms_vec4_isvalid(input_v)
  ```

  **Implementation in header:** [vec4-ext.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-189) · [LMX adapter: math.lm2:29067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29067)

  Source: [vec4-ext.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-189) · [LMX adapter: math.lm2:29067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29067) · [vec4-ext.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-185) · [LMX adapter: math.lm2:29067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29067)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c662d0ad5233cc42).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_lerp`](../../docs/core_catalog/bindings/math.lm2#L23870)

  **Call shape [`glms_vec4_lerp`](../../docs/core_catalog/bindings/math.lm2#L23870):**

  ```lm2
  math.linear\cglm\glms_vec4_lerp(input_from input_to input_t)
  ```

  **Implementation in header:** [vec4.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-734) · [LMX adapter: math.lm2:23862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23862)

  Source: [vec4.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-734) · [LMX adapter: math.lm2:23862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23862) · [vec4.h:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-727) · [LMX adapter: math.lm2:23862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23862)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a8e851831a965a67).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_lerpc`](../../docs/core_catalog/bindings/math.lm2#L23880)

  **Call shape [`glms_vec4_lerpc`](../../docs/core_catalog/bindings/math.lm2#L23880):**

  ```lm2
  math.linear\cglm\glms_vec4_lerpc(input_from input_to input_t)
  ```

  **Implementation in header:** [vec4.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-752) · [LMX adapter: math.lm2:23862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23862)

  Source: [vec4.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-752) · [LMX adapter: math.lm2:23862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23862) · [vec4.h:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-745) · [LMX adapter: math.lm2:23862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23862)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4beb40d566cdf9da).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_make`](../../docs/core_catalog/bindings/math.lm2#L9018)

  **Call shape [`glms_vec4_make`](../../docs/core_catalog/bindings/math.lm2#L9018):**

  ```lm2
  math.linear\cglm\glms_vec4_make(input_src)
  ```

  **Implementation in header:** [vec4.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-916) · [LMX adapter: math.lm2:9012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9012)

  Source: [vec4.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-916) · [LMX adapter: math.lm2:9012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9012) · [vec4.h:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-911) · [LMX adapter: math.lm2:9012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9012)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_56f8abcb73f745dd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_max`](../../docs/core_catalog/bindings/math.lm2#L29103)

  **Call shape [`glms_vec4_max`](../../docs/core_catalog/bindings/math.lm2#L29103):**

  ```lm2
  math.linear\cglm\glms_vec4_max(input_v)
  ```

  **Implementation in header:** [vec4-ext.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-142) · [LMX adapter: math.lm2:29093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29093)

  Source: [vec4-ext.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-142) · [LMX adapter: math.lm2:29093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29093) · [vec4-ext.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-138) · [LMX adapter: math.lm2:29093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29093)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_276a6c75f330d127).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L28778)

  **Call shape [`glms_vec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L28778):**

  ```lm2
  math.linear\cglm\glms_vec4_maxadd(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec4.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-508) · [LMX adapter: math.lm2:28754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28754)

  Source: [vec4.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-508) · [LMX adapter: math.lm2:28754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28754) · [vec4.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-502) · [LMX adapter: math.lm2:28754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28754)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_916586b71e79405c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L28786)

  **Call shape [`glms_vec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L28786):**

  ```lm2
  math.linear\cglm\glms_vec4_maxsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec4.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-604) · [LMX adapter: math.lm2:28754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28754)

  Source: [vec4.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-604) · [LMX adapter: math.lm2:28754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28754) · [vec4.h:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-598) · [LMX adapter: math.lm2:28754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28754)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f11e6beb2287b50c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L28856)

  **Call shape [`glms_vec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L28856):**

  ```lm2
  math.linear\cglm\glms_vec4_maxv(input_a input_b)
  ```

  **Implementation in header:** [vec4.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-686) · [LMX adapter: math.lm2:28838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28838)

  Source: [vec4.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-686) · [LMX adapter: math.lm2:28838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28838) · [vec4.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-680) · [LMX adapter: math.lm2:28838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28838)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4cbec78953bc1523).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_min`](../../docs/core_catalog/bindings/math.lm2#L29108)

  **Call shape [`glms_vec4_min`](../../docs/core_catalog/bindings/math.lm2#L29108):**

  ```lm2
  math.linear\cglm\glms_vec4_min(input_v)
  ```

  **Implementation in header:** [vec4-ext.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-153) · [LMX adapter: math.lm2:29093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29093)

  Source: [vec4-ext.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-153) · [LMX adapter: math.lm2:29093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29093) · [vec4-ext.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-149) · [LMX adapter: math.lm2:29093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29093)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_daf2bb759f2534ee).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L28794)

  **Call shape [`glms_vec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L28794):**

  ```lm2
  math.linear\cglm\glms_vec4_minadd(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec4.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-524) · [LMX adapter: math.lm2:28754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28754)

  Source: [vec4.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-524) · [LMX adapter: math.lm2:28754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28754) · [vec4.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-518) · [LMX adapter: math.lm2:28754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28754)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8db9d0bc295315de).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L28802)

  **Call shape [`glms_vec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L28802):**

  ```lm2
  math.linear\cglm\glms_vec4_minsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec4.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-620) · [LMX adapter: math.lm2:28754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28754)

  Source: [vec4.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-620) · [LMX adapter: math.lm2:28754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28754) · [vec4.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-614) · [LMX adapter: math.lm2:28754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28754)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_26f7bb65b5aad8d6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_minv`](../../docs/core_catalog/bindings/math.lm2#L28862)

  **Call shape [`glms_vec4_minv`](../../docs/core_catalog/bindings/math.lm2#L28862):**

  ```lm2
  math.linear\cglm\glms_vec4_minv(input_a input_b)
  ```

  **Implementation in header:** [vec4.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-701) · [LMX adapter: math.lm2:28838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28838)

  Source: [vec4.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-701) · [LMX adapter: math.lm2:28838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28838) · [vec4.h:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-695) · [LMX adapter: math.lm2:28838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28838)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ea14be68bb95ed8d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_mix`](../../docs/core_catalog/bindings/math.lm2#L23887)

  **Call shape [`glms_vec4_mix`](../../docs/core_catalog/bindings/math.lm2#L23887):**

  ```lm2
  math.linear\cglm\glms_vec4_mix(input_from input_to input_t)
  ```

  **Implementation in header:** [vec4.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-770) · [LMX adapter: math.lm2:23862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23862)

  Source: [vec4.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-770) · [LMX adapter: math.lm2:23862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23862) · [vec4.h:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-763) · [LMX adapter: math.lm2:23862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23862)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2c7043a5a1ddbec3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_mixc`](../../docs/core_catalog/bindings/math.lm2#L23897)

  **Call shape [`glms_vec4_mixc`](../../docs/core_catalog/bindings/math.lm2#L23897):**

  ```lm2
  math.linear\cglm\glms_vec4_mixc(input_from input_to input_t)
  ```

  **Implementation in header:** [vec4.h:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-788) · [LMX adapter: math.lm2:23862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23862)

  Source: [vec4.h:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-788) · [LMX adapter: math.lm2:23862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23862) · [vec4.h:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-781) · [LMX adapter: math.lm2:23862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23862)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_93eddd8b10d58cc5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_mods`](../../docs/core_catalog/bindings/math.lm2#L23741)

  **Call shape [`glms_vec4_mods`](../../docs/core_catalog/bindings/math.lm2#L23741):**

  ```lm2
  math.linear\cglm\glms_vec4_mods(input_v input_s)
  ```

  **Implementation in header:** [vec4-ext.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-260) · [LMX adapter: math.lm2:23719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23719)

  Source: [vec4-ext.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-260) · [LMX adapter: math.lm2:23719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23719) · [vec4-ext.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-255) · [LMX adapter: math.lm2:23719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23719)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_671df23399ffb399).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_mul`](../../docs/core_catalog/bindings/math.lm2#L28868)

  **Call shape [`glms_vec4_mul`](../../docs/core_catalog/bindings/math.lm2#L28868):**

  ```lm2
  math.linear\cglm\glms_vec4_mul(input_a input_b)
  ```

  **Implementation in header:** [vec4.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-367) · [LMX adapter: math.lm2:28838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28838)

  Source: [vec4.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-367) · [LMX adapter: math.lm2:28838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28838) · [vec4.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-361) · [LMX adapter: math.lm2:28838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28838)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_662af5ca4fb8c527).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L28810)

  **Call shape [`glms_vec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L28810):**

  ```lm2
  math.linear\cglm\glms_vec4_muladd(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec4.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-476) · [LMX adapter: math.lm2:28754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28754)

  Source: [vec4.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-476) · [LMX adapter: math.lm2:28754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28754) · [vec4.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-470) · [LMX adapter: math.lm2:28754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28754)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4f11735530f7b317).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L23795)

  **Call shape [`glms_vec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L23795):**

  ```lm2
  math.linear\cglm\glms_vec4_muladds(input_a input_s input_dest)
  ```

  **Implementation in header:** [vec4.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-492) · [LMX adapter: math.lm2:23784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23784)

  Source: [vec4.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-492) · [LMX adapter: math.lm2:23784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23784) · [vec4.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-486) · [LMX adapter: math.lm2:23784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23784)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_572e70987b978fcb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L28818)

  **Call shape [`glms_vec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L28818):**

  ```lm2
  math.linear\cglm\glms_vec4_mulsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec4.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-572) · [LMX adapter: math.lm2:28754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28754)

  Source: [vec4.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-572) · [LMX adapter: math.lm2:28754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28754) · [vec4.h:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-566) · [LMX adapter: math.lm2:28754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28754)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_408f3f818c620321).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L23804)

  **Call shape [`glms_vec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L23804):**

  ```lm2
  math.linear\cglm\glms_vec4_mulsubs(input_a input_s input_dest)
  ```

  **Implementation in header:** [vec4.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-588) · [LMX adapter: math.lm2:23784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23784)

  Source: [vec4.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-588) · [LMX adapter: math.lm2:23784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23784) · [vec4.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-582) · [LMX adapter: math.lm2:23784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23784)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9f6eb55bdb15a714).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_negate`](../../docs/core_catalog/bindings/math.lm2#L29032)

  **Call shape [`glms_vec4_negate`](../../docs/core_catalog/bindings/math.lm2#L29032):**

  ```lm2
  math.linear\cglm\glms_vec4_negate(input_v)
  ```

  **Implementation in header:** [vec4.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-633) · [LMX adapter: math.lm2:29006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29006)

  Source: [vec4.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-633) · [LMX adapter: math.lm2:29006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29006) · [vec4.h:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-628) · [LMX adapter: math.lm2:29006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29006)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_30c3dcb9f7dda435).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L29113)

  **Call shape [`glms_vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L29113):**

  ```lm2
  math.linear\cglm\glms_vec4_norm(input_v)
  ```

  **Implementation in header:** [vec4.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-255) · [LMX adapter: math.lm2:29093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29093)

  Source: [vec4.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-255) · [LMX adapter: math.lm2:29093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29093) · [vec4.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-249) · [LMX adapter: math.lm2:29093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29093)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_32f78ef6008d2a83).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_norm2`](../../docs/core_catalog/bindings/math.lm2#L29118)

  **Call shape [`glms_vec4_norm2`](../../docs/core_catalog/bindings/math.lm2#L29118):**

  ```lm2
  math.linear\cglm\glms_vec4_norm2(input_v)
  ```

  **Implementation in header:** [vec4.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-242) · [LMX adapter: math.lm2:29093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29093)

  Source: [vec4.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-242) · [LMX adapter: math.lm2:29093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29093) · [vec4.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-236) · [LMX adapter: math.lm2:29093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29093)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_085409f124bbc9b2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L29124)

  **Call shape [`glms_vec4_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L29124):**

  ```lm2
  math.linear\cglm\glms_vec4_norm_inf(input_v)
  ```

  **Implementation in header:** [vec4.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-294) · [LMX adapter: math.lm2:29093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29093)

  Source: [vec4.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-294) · [LMX adapter: math.lm2:29093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29093) · [vec4.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-288) · [LMX adapter: math.lm2:29093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29093)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0ff1bd9f338e226f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_norm_one`](../../docs/core_catalog/bindings/math.lm2#L29130)

  **Call shape [`glms_vec4_norm_one`](../../docs/core_catalog/bindings/math.lm2#L29130):**

  ```lm2
  math.linear\cglm\glms_vec4_norm_one(input_v)
  ```

  **Implementation in header:** [vec4.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-275) · [LMX adapter: math.lm2:29093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29093)

  Source: [vec4.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-275) · [LMX adapter: math.lm2:29093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29093) · [vec4.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-269) · [LMX adapter: math.lm2:29093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29093)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_616efaab7da033d8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_normalize`](../../docs/core_catalog/bindings/math.lm2#L29037)

  **Call shape [`glms_vec4_normalize`](../../docs/core_catalog/bindings/math.lm2#L29037):**

  ```lm2
  math.linear\cglm\glms_vec4_normalize(input_v)
  ```

  **Implementation in header:** [vec4.h:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-646) · [LMX adapter: math.lm2:29006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29006)

  Source: [vec4.h:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-646) · [LMX adapter: math.lm2:29006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29006) · [vec4.h:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-641) · [LMX adapter: math.lm2:29006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29006)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8a40ba7f65a12b92).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_one`](../../docs/core_catalog/bindings/math.lm2#L24518)

  **Call shape [`glms_vec4_one`](../../docs/core_catalog/bindings/math.lm2#L24518):**

  ```lm2
  math.linear\cglm\glms_vec4_one()
  ```

  **Implementation in header:** [vec4.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-209) · [LMX adapter: math.lm2:24513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24513)

  Source: [vec4.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-209) · [LMX adapter: math.lm2:24513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24513)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_01b5b0075fe5a9b1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_pack`](../../docs/core_catalog/bindings/math.lm2#L23681)

  **Call shape [`glms_vec4_pack`](../../docs/core_catalog/bindings/math.lm2#L23681):**

  ```lm2
  math.linear\cglm\glms_vec4_pack(input_dst input_src input_len)
  ```

  **Implementation in header:** [vec4.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-164) · [LMX adapter: math.lm2:23670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23670)

  Source: [vec4.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-164) · [LMX adapter: math.lm2:23670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23670) · [vec4.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-158) · [LMX adapter: math.lm2:23670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23670)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bdac9e16d24d1ade).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_print`](../../docs/core_catalog/bindings/math.lm2#L23636)

  **Call shape [`glms_vec4_print`](../../docs/core_catalog/bindings/math.lm2#L23636):**

  ```lm2
  math.linear\cglm\glms_vec4_print(input_vec input_ostream)
  ```

  **Implementation in header:** [io.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-49) · [LMX adapter: math.lm2:23630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23630)

  Source: [io.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-49) · [LMX adapter: math.lm2:23630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23630) · [io.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-49) · [LMX adapter: math.lm2:23630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23630)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_33d6f37709b8ea8c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L29151)

  **Call shape [`glms_vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L29151):**

  ```lm2
  math.linear\cglm\glms_vec4_reflect(input_v input_n)
  ```

  **Implementation in header:** [vec4.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-931) · [LMX adapter: math.lm2:29143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29143)

  Source: [vec4.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-931) · [LMX adapter: math.lm2:29143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29143) · [vec4.h:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-926) · [LMX adapter: math.lm2:29143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29143)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_65bd5a8483d13b56).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_refract`](../../docs/core_catalog/bindings/math.lm2#L23933)

  **Call shape [`glms_vec4_refract`](../../docs/core_catalog/bindings/math.lm2#L23933):**

  ```lm2
  math.linear\cglm\glms_vec4_refract(input_v input_n input_eta input_dest)
  ```

  **Implementation in header:** [vec4.h:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-957) · [LMX adapter: math.lm2:23919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23919)

  Source: [vec4.h:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-957) · [LMX adapter: math.lm2:23919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23919) · [vec4.h:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-951) · [LMX adapter: math.lm2:23919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23919)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a1c6d9f2d5d59a0a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L23748)

  **Call shape [`glms_vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L23748):**

  ```lm2
  math.linear\cglm\glms_vec4_scale(input_v input_s)
  ```

  **Implementation in header:** [vec4.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-382) · [LMX adapter: math.lm2:23719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23719)

  Source: [vec4.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-382) · [LMX adapter: math.lm2:23719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23719) · [vec4.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-377) · [LMX adapter: math.lm2:23719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23719)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8e02c443c1268995).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_scale_as`](../../docs/core_catalog/bindings/math.lm2#L23756)

  **Call shape [`glms_vec4_scale_as`](../../docs/core_catalog/bindings/math.lm2#L23756):**

  ```lm2
  math.linear\cglm\glms_vec4_scale_as(input_v input_s)
  ```

  **Implementation in header:** [vec4.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-397) · [LMX adapter: math.lm2:23719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23719)

  Source: [vec4.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-397) · [LMX adapter: math.lm2:23719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23719) · [vec4.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-392) · [LMX adapter: math.lm2:23719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23719)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d8d060bcb2e21187).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_sign`](../../docs/core_catalog/bindings/math.lm2#L29042)

  **Call shape [`glms_vec4_sign`](../../docs/core_catalog/bindings/math.lm2#L29042):**

  ```lm2
  math.linear\cglm\glms_vec4_sign(input_v)
  ```

  **Implementation in header:** [vec4-ext.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-203) · [LMX adapter: math.lm2:29006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29006)

  Source: [vec4-ext.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-203) · [LMX adapter: math.lm2:29006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29006) · [vec4-ext.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-198) · [LMX adapter: math.lm2:29006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29006)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_be421d73451d1514).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L23904)

  **Call shape [`glms_vec4_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L23904):**

  ```lm2
  math.linear\cglm\glms_vec4_smoothinterp(input_from input_to input_t)
  ```

  **Implementation in header:** [vec4.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-853) · [LMX adapter: math.lm2:23862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23862)

  Source: [vec4.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-853) · [LMX adapter: math.lm2:23862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23862) · [vec4.h:846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-846) · [LMX adapter: math.lm2:23862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23862)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_88157b742b830365).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L23914)

  **Call shape [`glms_vec4_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L23914):**

  ```lm2
  math.linear\cglm\glms_vec4_smoothinterpc(input_from input_to input_t)
  ```

  **Implementation in header:** [vec4.h:871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-871) · [LMX adapter: math.lm2:23862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23862)

  Source: [vec4.h:871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-871) · [LMX adapter: math.lm2:23862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23862) · [vec4.h:864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-864) · [LMX adapter: math.lm2:23862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23862)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_56c0384e006f3acc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L28936)

  **Call shape [`glms_vec4_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L28936):**

  ```lm2
  math.linear\cglm\glms_vec4_smoothstep(input_edge0 input_edge1 input_x)
  ```

  **Implementation in header:** [vec4.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-835) · [LMX adapter: math.lm2:28926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28926)

  Source: [vec4.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-835) · [LMX adapter: math.lm2:28926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28926) · [vec4.h:828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-828) · [LMX adapter: math.lm2:28926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28926)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5a5cfa6b01507fc8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L14219)

  **Call shape [`glms_vec4_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L14219):**

  ```lm2
  math.linear\cglm\glms_vec4_smoothstep_uni(input_edge0 input_edge1 input_x)
  ```

  **Implementation in header:** [vec4.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-819) · [LMX adapter: math.lm2:14208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14208)

  Source: [vec4.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-819) · [LMX adapter: math.lm2:14208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14208) · [vec4.h:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-812) · [LMX adapter: math.lm2:14208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14208)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b59f6f5fc43aa827).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_sqrt`](../../docs/core_catalog/bindings/math.lm2#L29047)

  **Call shape [`glms_vec4_sqrt`](../../docs/core_catalog/bindings/math.lm2#L29047):**

  ```lm2
  math.linear\cglm\glms_vec4_sqrt(input_v)
  ```

  **Implementation in header:** [vec4-ext.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-319) · [LMX adapter: math.lm2:29006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29006)

  Source: [vec4-ext.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-319) · [LMX adapter: math.lm2:29006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29006) · [vec4-ext.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-314) · [LMX adapter: math.lm2:29006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29006)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e7b78e81fe02a142).

  **Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_step`](../../docs/core_catalog/bindings/math.lm2#L28947)

  **Call shape [`glms_vec4_step`](../../docs/core_catalog/bindings/math.lm2#L28947):**

  ```lm2
  math.linear\cglm\glms_vec4_step(input_edge input_x)
  ```

  **Implementation in header:** [vec4.h:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-803) · [LMX adapter: math.lm2:28940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28940)

  Source: [vec4.h:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-803) · [LMX adapter: math.lm2:28940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28940) · [vec4.h:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-797) · [LMX adapter: math.lm2:28940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28940)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fafafa361d2a9394).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_stepr`](../../docs/core_catalog/bindings/math.lm2#L23695)

  **Call shape [`glms_vec4_stepr`](../../docs/core_catalog/bindings/math.lm2#L23695):**

  ```lm2
  math.linear\cglm\glms_vec4_stepr(input_edge input_x)
  ```

  **Implementation in header:** [vec4-ext.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-292) · [LMX adapter: math.lm2:23686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23686)

  Source: [vec4-ext.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-292) · [LMX adapter: math.lm2:23686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23686) · [vec4-ext.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-286) · [LMX adapter: math.lm2:23686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23686)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_73cd35ed819b0ecf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_steps`](../../docs/core_catalog/bindings/math.lm2#L14691)

  **Call shape [`glms_vec4_steps`](../../docs/core_catalog/bindings/math.lm2#L14691):**

  ```lm2
  math.linear\cglm\glms_vec4_steps(input_edge input_x)
  ```

  **Implementation in header:** [vec4-ext.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-276) · [LMX adapter: math.lm2:14682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14682)

  Source: [vec4-ext.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-276) · [LMX adapter: math.lm2:14682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14682) · [vec4-ext.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=en#line-270) · [LMX adapter: math.lm2:14682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14682)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b08e3e9703584bc7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L28874)

  **Call shape [`glms_vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L28874):**

  ```lm2
  math.linear\cglm\glms_vec4_sub(input_a input_b)
  ```

  **Implementation in header:** [vec4.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-337) · [LMX adapter: math.lm2:28838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28838)

  Source: [vec4.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-337) · [LMX adapter: math.lm2:28838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28838) · [vec4.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-331) · [LMX adapter: math.lm2:28838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28838)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5c0281075c8b536e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L28826)

  **Call shape [`glms_vec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L28826):**

  ```lm2
  math.linear\cglm\glms_vec4_subadd(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec4.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-460) · [LMX adapter: math.lm2:28754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28754)

  Source: [vec4.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-460) · [LMX adapter: math.lm2:28754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28754) · [vec4.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-454) · [LMX adapter: math.lm2:28754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28754)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1978ffdb355d18ad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_subs`](../../docs/core_catalog/bindings/math.lm2#L23763)

  **Call shape [`glms_vec4_subs`](../../docs/core_catalog/bindings/math.lm2#L23763):**

  ```lm2
  math.linear\cglm\glms_vec4_subs(input_v input_s)
  ```

  **Implementation in header:** [vec4.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-352) · [LMX adapter: math.lm2:23719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23719)

  Source: [vec4.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-352) · [LMX adapter: math.lm2:23719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23719) · [vec4.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-347) · [LMX adapter: math.lm2:23719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23719)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3ffe915afe5a40a9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L28834)

  **Call shape [`glms_vec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L28834):**

  ```lm2
  math.linear\cglm\glms_vec4_subsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec4.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-540) · [LMX adapter: math.lm2:28754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28754)

  Source: [vec4.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-540) · [LMX adapter: math.lm2:28754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28754) · [vec4.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-534) · [LMX adapter: math.lm2:28754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28754)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5bd7857894331b0c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_swizzle`](../../docs/core_catalog/bindings/math.lm2#L23816)

  **Call shape [`glms_vec4_swizzle`](../../docs/core_catalog/bindings/math.lm2#L23816):**

  ```lm2
  math.linear\cglm\glms_vec4_swizzle(input_v input_mask)
  ```

  **Implementation in header:** [vec4.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-902) · [LMX adapter: math.lm2:23809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23809)

  Source: [vec4.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-902) · [LMX adapter: math.lm2:23809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23809) · [vec4.h:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-897) · [LMX adapter: math.lm2:23809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23809)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8b92470433789006).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L29052)

  **Call shape [`glms_vec4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L29052):**

  ```lm2
  math.linear\cglm\glms_vec4_ucopy(input_v)
  ```

  **Implementation in header:** [vec4.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-149) · [LMX adapter: math.lm2:29006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29006)

  Source: [vec4.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-149) · [LMX adapter: math.lm2:29006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29006) · [vec4.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-144) · [LMX adapter: math.lm2:29006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29006)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_aeb715f0006a3bd4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_unpack`](../../docs/core_catalog/bindings/math.lm2#L23118)

  **Call shape [`glms_vec4_unpack`](../../docs/core_catalog/bindings/math.lm2#L23118):**

  ```lm2
  math.linear\cglm\glms_vec4_unpack(input_dst input_src input_len)
  ```

  **Implementation in header:** [vec4.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-181) · [LMX adapter: math.lm2:23107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23107)

  Source: [vec4.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-181) · [LMX adapter: math.lm2:23107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23107) · [vec4.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-175) · [LMX adapter: math.lm2:23107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23107)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_75ad7bcb0e66ab18).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glms_vec4_zero`](../../docs/core_catalog/bindings/math.lm2#L24523)

  **Call shape [`glms_vec4_zero`](../../docs/core_catalog/bindings/math.lm2#L24523):**

  ```lm2
  math.linear\cglm\glms_vec4_zero()
  ```

  **Implementation in header:** [vec4.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-196) · [LMX adapter: math.lm2:24513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24513)

  Source: [vec4.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=en#line-196) · [LMX adapter: math.lm2:24513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24513)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b45158c3464b936e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\linmath\vec4_add`](../../docs/core_catalog/bindings/math.lm2#L34303)

  **Call shape [`vec4_add`](../../docs/core_catalog/bindings/math.lm2#L34303):**

  ```lm2
  math.linear\linmath\vec4_add(input_r input_a input_b)
  ```

  **Implementation in header:** [linmath.h:72 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34296) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34296)

  Source: [linmath.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34296)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_1054cdafabdcde67).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:72 (linmath: vec4_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34296)

- [`math.linear\vec4_dup`](../../docs/core_catalog/bindings/math.lm2#L34268)

  **Call shape [`vec4_dup`](../../docs/core_catalog/bindings/math.lm2#L34268):**

  ```lm2
  math.linear\linmath\vec4_dup(input_r input_src)
  ```

  **Implementation in header:** [linmath.h:72 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34262) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34262)

  Source: [linmath.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34262)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_592e2f3698f98abf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:72 (linmath: vec4_dup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34262)

- [`math.linear\vec4_len`](../../docs/core_catalog/bindings/math.lm2#L34459)

  **Call shape [`vec4_len`](../../docs/core_catalog/bindings/math.lm2#L34459):**

  ```lm2
  math.linear\linmath\vec4_len(input_v)
  ```

  <a id="worked-capi_fb32102f2f826c46"></a>
  **LMX example · `vec4_len`**

  Measure how far the result of `vec4_len` lies from `reference`.

  ```lm2
  float: observed := math.linear\linmath\vec4_len(v), difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **Implementation in header:** [linmath.h:72 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34454) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34454)

  Source: [linmath.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34454)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_fb32102f2f826c46).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:72 (linmath: vec4_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34454)

- [`math.linear\linmath\vec4_max`](../../docs/core_catalog/bindings/math.lm2#L34310)

  **Call shape [`vec4_max`](../../docs/core_catalog/bindings/math.lm2#L34310):**

  ```lm2
  math.linear\linmath\vec4_max(input_r input_a input_b)
  ```

  **Implementation in header:** [linmath.h:72 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34296) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34296)

  Source: [linmath.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34296)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_c2577f0dc927051e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:72 (linmath: vec4_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34296)

- [`math.linear\linmath\vec4_min`](../../docs/core_catalog/bindings/math.lm2#L34317)

  **Call shape [`vec4_min`](../../docs/core_catalog/bindings/math.lm2#L34317):**

  ```lm2
  math.linear\linmath\vec4_min(input_r input_a input_b)
  ```

  **Implementation in header:** [linmath.h:72 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34296) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34296)

  Source: [linmath.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34296)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_390b861e222afb84).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:72 (linmath: vec4_min)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34296)

- [`math.linear\vec4_mul_cross`](../../docs/core_catalog/bindings/math.lm2#L34324)

  **Call shape [`vec4_mul_cross`](../../docs/core_catalog/bindings/math.lm2#L34324):**

  ```lm2
  math.linear\linmath\vec4_mul_cross(input_r input_a input_b)
  ```

  **Implementation in header:** [linmath.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-89) · [LMX adapter: math.lm2:34296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34296)

  Source: [linmath.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-89) · [LMX adapter: math.lm2:34296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34296)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_2e7fc4260d3a971f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cross product](https://en.wikipedia.org/wiki/Cross_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:89 (linmath: vec4_mul_cross)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-89) · [LMX adapter: math.lm2:34296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34296)

- [`math.linear\vec4_mul_inner`](../../docs/core_catalog/bindings/math.lm2#L34450)

  **Call shape [`vec4_mul_inner`](../../docs/core_catalog/bindings/math.lm2#L34450):**

  ```lm2
  math.linear\linmath\vec4_mul_inner(input_a input_b)
  ```

  **Implementation in header:** [linmath.h:72 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34444) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34444)

  Source: [linmath.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34444)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_9b1fb88d351e0ac6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:72 (linmath: vec4_mul_inner)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34444)

- [`math.linear\linmath\vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L34278)

  **Call shape [`vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L34278):**

  ```lm2
  math.linear\linmath\vec4_norm(input_r input_v)
  ```

  **Implementation in header:** [linmath.h:72 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34272) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34272)

  Source: [linmath.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34272)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_9208b0b639fad5d1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:72 (linmath: vec4_norm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34272)

- [`math.linear\linmath\vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L34342)

  **Call shape [`vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L34342):**

  ```lm2
  math.linear\linmath\vec4_reflect(input_r input_v input_n)
  ```

  **Implementation in header:** [linmath.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-97) · [LMX adapter: math.lm2:34335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34335)

  Source: [linmath.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-97) · [LMX adapter: math.lm2:34335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34335)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_842a6b2a5bc01aa4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:97 (linmath: vec4_reflect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-97) · [LMX adapter: math.lm2:34335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34335)

- [`math.linear\linmath\vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L34291)

  **Call shape [`vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L34291):**

  ```lm2
  math.linear\linmath\vec4_scale(input_r input_v input_s)
  ```

  **Implementation in header:** [linmath.h:72 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34283) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34283)

  Source: [linmath.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34283)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_7ad0cbf141e70f42).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:72 (linmath: vec4_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34283)

- [`math.linear\linmath\vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L34331)

  **Call shape [`vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L34331):**

  ```lm2
  math.linear\linmath\vec4_sub(input_r input_a input_b)
  ```

  **Implementation in header:** [linmath.h:72 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34296) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34296)

  Source: [linmath.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34296)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_8633c19e00659e77).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:72 (linmath: vec4_sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-72) · [LMX adapter: math.lm2:34296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34296)

<a id="family-fixed"></a>
### Q16.16 calculations

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b` | Input `v2d`/`v3d` vectors with Q16.16 components; in `mul_s` and `div_s`, `b` is a scalar. |
| `dest` | Storage for the resulting vector. |
| `angle` | Rotation angle in radians, also in Q16.16. |

- [`math.linear\v2d_add`](../../docs/core_catalog/bindings/math.lm2#L33436)

  Basic arithmetic

  **Call shape [`v2d_add`](../../docs/core_catalog/bindings/math.lm2#L33436):**

  ```lm2
  math.linear\libfixmatrix\v2d_add(input_dest input_a input_b)
  ```

  **C implementation:** [fixvector2d.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=en#line-5)

  Source: [fixvector2d.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=en#line-4) · [fixvector2d.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=en#line-13) · [LMX adapter: math.lm2:33428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33428)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_bb07c74937b31e4f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)

- [`math.linear\v2d_div_s`](../../docs/core_catalog/bindings/math.lm2#L33416)

  **Call shape [`v2d_div_s`](../../docs/core_catalog/bindings/math.lm2#L33416):**

  ```lm2
  math.linear\libfixmatrix\v2d_div_s(input_dest input_a input_b)
  ```

  **C implementation:** [fixvector2d.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=en#line-23)

  Source: [fixvector2d.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=en#line-17) · [LMX adapter: math.lm2:33408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33408)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_fd8c7329fd804b48).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)

- [`math.linear\v2d_dot`](../../docs/core_catalog/bindings/math.lm2#L33585)

  Dot product

  **Call shape [`v2d_dot`](../../docs/core_catalog/bindings/math.lm2#L33585):**

  ```lm2
  math.linear\libfixmatrix\v2d_dot(input_a input_b)
  ```

  **C implementation:** [fixvector2d.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=en#line-41)

  Source: [fixvector2d.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=en#line-40) · [fixvector2d.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=en#line-23) · [LMX adapter: math.lm2:33578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33578)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_0200870c1a405c7c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Dot product](https://en.wikipedia.org/wiki/Dot_product) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)

- [`math.linear\v2d_mul_s`](../../docs/core_catalog/bindings/math.lm2#L33423)

  **Call shape [`v2d_mul_s`](../../docs/core_catalog/bindings/math.lm2#L33423):**

  ```lm2
  math.linear\libfixmatrix\v2d_mul_s(input_dest input_a input_b)
  ```

  **C implementation:** [fixvector2d.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=en#line-17)

  Source: [fixvector2d.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=en#line-16) · [LMX adapter: math.lm2:33408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33408)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_cabe3f5691f8419f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)

- [`math.linear\v2d_norm`](../../docs/core_catalog/bindings/math.lm2#L33574)

  Norm

  **Call shape [`v2d_norm`](../../docs/core_catalog/bindings/math.lm2#L33574):**

  ```lm2
  math.linear\libfixmatrix\v2d_norm(input_a)
  ```

  <a id="worked-capi_116d8407d7e2e312"></a>
  **LMX example · `v2d_norm`**

  Collect the inputs of `v2d_norm` in one method description.

  ```lm2
  ReadV2dNorm:
      const: @math.linear\libfixmatrix\v2d: a
      return: math.linear\libfixmatrix\fix16_t
      run:
          return: math.linear\libfixmatrix\v2d_norm(a)
  ```

  Calling `run` yields a `fix16_t` value that another method of the same input type can receive.

  **C implementation:** [fixvector2d.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=en#line-30)

  Source: [fixvector2d.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=en#line-29) · [fixvector2d.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=en#line-19) · [LMX adapter: math.lm2:33568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33568)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_116d8407d7e2e312).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)

- [`math.linear\v2d_normalize`](../../docs/core_catalog/bindings/math.lm2#L33390)

  **Call shape [`v2d_normalize`](../../docs/core_catalog/bindings/math.lm2#L33390):**

  ```lm2
  math.linear\libfixmatrix\v2d_normalize(input_dest input_a)
  ```

  **C implementation:** [fixvector2d.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=en#line-35)

  Source: [fixvector2d.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=en#line-21) · [LMX adapter: math.lm2:33384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33384)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_acaedb4ac69e43da).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)

- [`math.linear\v2d_rotate`](../../docs/core_catalog/bindings/math.lm2#L33404)

  Rotation (positive direction = counter-clockwise, angle in radians)

  **Call shape [`v2d_rotate`](../../docs/core_catalog/bindings/math.lm2#L33404):**

  ```lm2
  math.linear\libfixmatrix\v2d_rotate(input_dest input_a input_angle)
  ```

  **C implementation:** [fixvector2d.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=en#line-47)

  Source: [fixvector2d.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=en#line-46) · [fixvector2d.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=en#line-26) · [LMX adapter: math.lm2:33395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33395)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_8e0f0da3ab9f40da).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)

- [`math.linear\v2d_sub`](../../docs/core_catalog/bindings/math.lm2#L33443)

  **Call shape [`v2d_sub`](../../docs/core_catalog/bindings/math.lm2#L33443):**

  ```lm2
  math.linear\libfixmatrix\v2d_sub(input_dest input_a input_b)
  ```

  **C implementation:** [fixvector2d.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=en#line-11)

  Source: [fixvector2d.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=en#line-15) · [LMX adapter: math.lm2:33428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33428)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_5c8c60e05182f6b8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)

- [`math.linear\v3d_add`](../../docs/core_catalog/bindings/math.lm2#L33512)

  Basic arithmetic

  **Call shape [`v3d_add`](../../docs/core_catalog/bindings/math.lm2#L33512):**

  ```lm2
  math.linear\libfixmatrix\v3d_add(input_dest input_a input_b)
  ```

  **C implementation:** [fixvector3d.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=en#line-4)

  Source: [fixvector3d.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=en#line-14) · [LMX adapter: math.lm2:33504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33504) · [fixvector3d.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=en#line-15) · [LMX adapter: math.lm2:33504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33504)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_001a2a64d8f1e3ef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixvector3d.h:15 (libfixmatrix: v3d_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=en#line-15) · [LMX adapter: math.lm2:33504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33504)

- [`math.linear\v3d_cross`](../../docs/core_catalog/bindings/math.lm2#L33520)

  Cross product

  **Call shape [`v3d_cross`](../../docs/core_catalog/bindings/math.lm2#L33520):**

  ```lm2
  math.linear\libfixmatrix\v3d_cross(input_dest input_a input_b)
  ```

  **C implementation:** [fixvector3d.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=en#line-50)

  Source: [fixvector3d.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=en#line-49) · [fixvector3d.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=en#line-27) · [LMX adapter: math.lm2:33504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33504)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_b0f9f67632c9f374).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cross product](https://en.wikipedia.org/wiki/Cross_product) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixvector3d.h:28 (libfixmatrix: v3d_cross)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=en#line-28) · [LMX adapter: math.lm2:33504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33504)

- [`math.linear\v3d_div_s`](../../docs/core_catalog/bindings/math.lm2#L33492)

  **Call shape [`v3d_div_s`](../../docs/core_catalog/bindings/math.lm2#L33492):**

  ```lm2
  math.linear\libfixmatrix\v3d_div_s(input_dest input_a input_b)
  ```

  **C implementation:** [fixvector3d.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=en#line-25)

  Source: [fixvector3d.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=en#line-18) · [LMX adapter: math.lm2:33484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33484)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_ad09d934997d9760).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixvector3d.h:18 (libfixmatrix: v3d_div_s)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=en#line-18) · [LMX adapter: math.lm2:33484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33484)

- [`math.linear\v3d_dot`](../../docs/core_catalog/bindings/math.lm2#L33607)

  Dot product

  **Call shape [`v3d_dot`](../../docs/core_catalog/bindings/math.lm2#L33607):**

  ```lm2
  math.linear\libfixmatrix\v3d_dot(input_a input_b)
  ```

  **C implementation:** [fixvector3d.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=en#line-44)

  Source: [fixvector3d.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=en#line-43) · [fixvector3d.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=en#line-24) · [LMX adapter: math.lm2:33600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33600)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_d2a7f51042d2c690).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Dot product](https://en.wikipedia.org/wiki/Dot_product) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixvector3d.h:25 (libfixmatrix: v3d_dot)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=en#line-25) · [LMX adapter: math.lm2:33600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33600)

- [`math.linear\v3d_mul_s`](../../docs/core_catalog/bindings/math.lm2#L33499)

  **Call shape [`v3d_mul_s`](../../docs/core_catalog/bindings/math.lm2#L33499):**

  ```lm2
  math.linear\libfixmatrix\v3d_mul_s(input_dest input_a input_b)
  ```

  **C implementation:** [fixvector3d.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=en#line-18)

  Source: [fixvector3d.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=en#line-17) · [LMX adapter: math.lm2:33484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33484)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_2eca95d81c0327c1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixvector3d.h:17 (libfixmatrix: v3d_mul_s)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=en#line-17) · [LMX adapter: math.lm2:33484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33484)

- [`math.linear\v3d_norm`](../../docs/core_catalog/bindings/math.lm2#L33596)

  Norm

  **Call shape [`v3d_norm`](../../docs/core_catalog/bindings/math.lm2#L33596):**

  ```lm2
  math.linear\libfixmatrix\v3d_norm(input_a)
  ```

  **C implementation:** [fixvector3d.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=en#line-33)

  Source: [fixvector3d.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=en#line-32) · [fixvector3d.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=en#line-20) · [LMX adapter: math.lm2:33590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33590)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_b0bf8822bf94a129).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixvector3d.h:21 (libfixmatrix: v3d_norm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=en#line-21) · [LMX adapter: math.lm2:33590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33590)

- [`math.linear\v3d_normalize`](../../docs/core_catalog/bindings/math.lm2#L33479)

  **Call shape [`v3d_normalize`](../../docs/core_catalog/bindings/math.lm2#L33479):**

  ```lm2
  math.linear\libfixmatrix\v3d_normalize(input_dest input_a)
  ```

  **C implementation:** [fixvector3d.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=en#line-38)

  Source: [fixvector3d.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=en#line-22) · [LMX adapter: math.lm2:33473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33473)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_41ba0c60e8b9e45e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixvector3d.h:22 (libfixmatrix: v3d_normalize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=en#line-22) · [LMX adapter: math.lm2:33473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33473)

- [`math.linear\v3d_sub`](../../docs/core_catalog/bindings/math.lm2#L33527)

  **Call shape [`v3d_sub`](../../docs/core_catalog/bindings/math.lm2#L33527):**

  ```lm2
  math.linear\libfixmatrix\v3d_sub(input_dest input_a input_b)
  ```

  **C implementation:** [fixvector3d.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=en#line-11)

  Source: [fixvector3d.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=en#line-16) · [LMX adapter: math.lm2:33504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33504)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_9674cd49e2002f6a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixvector3d.h:16 (libfixmatrix: v3d_sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=en#line-16) · [LMX adapter: math.lm2:33504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33504)

<a id="example-capi_0200870c1a405c7c"></a>
#### LMX example · `v2d_dot`

Store vectors (1, 2) and (3, 4) in Q16.16, scaling each coordinate by 65536.

```lm2
DotProduct:
    const: @math.linear\libfixmatrix\v2d: first
    const: @math.linear\libfixmatrix\v2d: second
    return: math.linear\libfixmatrix\fix16_t
    run:
        return: math.linear\libfixmatrix\v2d_dot(first second)
```

The dot product is 1 × 3 + 2 × 4, or 11. In the same fixed-point format this is encoded as 720896.

[`v2d_dot`](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_0200870c1a405c7c) · [Reference inputs](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lm2#L57) · [Call check](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lm2#L71)

**Practical examples**

- [Scaling a point with a matrix](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#scenario-more_science_fixed_matrix_scale)

<a id="family-v2"></a>
### Two-component vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v` | Two-component `float` vectors; dot products and norms return a scalar. |
| `r` | Two-component destination vector. |
| `s` | Scalar scale factor. |
| `src` | The two source components for copying. |

- [`math.linear\linmath\vec2_add`](../../docs/core_catalog/bindings/math.lm2#L34105)

  **Call shape [`vec2_add`](../../docs/core_catalog/bindings/math.lm2#L34105):**

  ```lm2
  math.linear\linmath\vec2_add(input_r input_a input_b)
  ```

  **Implementation in header:** [linmath.h:70 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34098) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34098)

  Source: [linmath.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34098)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_7c57a17e3e2a4640).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:70 (linmath: vec2_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34098)

- [`math.linear\vec2_dup`](../../docs/core_catalog/bindings/math.lm2#L34070)

  **Call shape [`vec2_dup`](../../docs/core_catalog/bindings/math.lm2#L34070):**

  ```lm2
  math.linear\linmath\vec2_dup(input_r input_src)
  ```

  **Implementation in header:** [linmath.h:70 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34064) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34064)

  Source: [linmath.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34064)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_816ed4ecb7343a99).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:70 (linmath: vec2_dup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34064)

- [`math.linear\vec2_len`](../../docs/core_catalog/bindings/math.lm2#L34395)

  **Call shape [`vec2_len`](../../docs/core_catalog/bindings/math.lm2#L34395):**

  ```lm2
  math.linear\linmath\vec2_len(input_v)
  ```

  **Implementation in header:** [linmath.h:70 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34390) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34390)

  Source: [linmath.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34390)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_5c0df10b87cda4a9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:70 (linmath: vec2_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34390)

- [`math.linear\linmath\vec2_max`](../../docs/core_catalog/bindings/math.lm2#L34112)

  **Call shape [`vec2_max`](../../docs/core_catalog/bindings/math.lm2#L34112):**

  ```lm2
  math.linear\linmath\vec2_max(input_r input_a input_b)
  ```

  **Implementation in header:** [linmath.h:70 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34098) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34098)

  Source: [linmath.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34098)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_6fe99029c7aadc88).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:70 (linmath: vec2_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34098)

- [`math.linear\linmath\vec2_min`](../../docs/core_catalog/bindings/math.lm2#L34119)

  **Call shape [`vec2_min`](../../docs/core_catalog/bindings/math.lm2#L34119):**

  ```lm2
  math.linear\linmath\vec2_min(input_r input_a input_b)
  ```

  **Implementation in header:** [linmath.h:70 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34098) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34098)

  Source: [linmath.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34098)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_4526a73f6e67a342).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:70 (linmath: vec2_min)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34098)

- [`math.linear\vec2_mul_inner`](../../docs/core_catalog/bindings/math.lm2#L34386)

  **Call shape [`vec2_mul_inner`](../../docs/core_catalog/bindings/math.lm2#L34386):**

  ```lm2
  math.linear\linmath\vec2_mul_inner(input_a input_b)
  ```

  <a id="worked-capi_bef171615258660d"></a>
  **LMX example · `vec2_mul_inner`**

  The motion step is (−3, 2) and the east unit vector is (1, 0). Find the eastward component.

  ```lm2
  float: along := math.linear\linmath\vec2_mul_inner(step east)
  int: westward := along < 0.0
  ```

  The projection is −3. The object moved three units west.

  **Implementation in header:** [linmath.h:70 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34380) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34380)

  Source: [linmath.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34380)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_bef171615258660d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:70 (linmath: vec2_mul_inner)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34380)

- [`math.linear\linmath\vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L34080)

  **Call shape [`vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L34080):**

  ```lm2
  math.linear\linmath\vec2_norm(input_r input_v)
  ```

  **Implementation in header:** [linmath.h:70 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34074) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34074)

  Source: [linmath.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34074)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_36efb80671c9a764).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:70 (linmath: vec2_norm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34074)

- [`math.linear\linmath\vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L34093)

  **Call shape [`vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L34093):**

  ```lm2
  math.linear\linmath\vec2_scale(input_r input_v input_s)
  ```

  **Implementation in header:** [linmath.h:70 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34085) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34085)

  Source: [linmath.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34085)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_39048a8e9f420dac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:70 (linmath: vec2_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34085)

- [`math.linear\linmath\vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L34126)

  **Call shape [`vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L34126):**

  ```lm2
  math.linear\linmath\vec2_sub(input_r input_a input_b)
  ```

  **Implementation in header:** [linmath.h:70 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34098) · [macro body: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-14) · [LMX adapter: math.lm2:34098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34098)

  Source: [linmath.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34098)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_bb351ab02faf5012).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: linmath.h:70 (linmath: vec2_sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=en#line-70) · [LMX adapter: math.lm2:34098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-34098)

<a id="example-capi_5c0df10b87cda4a9"></a>
#### LMX example · `vec2_len`

A destination is 3 units to the right and 4 units up. Store those coordinates in the vector `displacement`.

```lm2
RoundTrip:
    const: math.linear\linmath\vec2: displacement
    return: float
    run:
        float: distance := math.linear\linmath\vec2_len(displacement)
        return: distance * 2.0
```

By the Pythagorean theorem the straight-line distance is 5. The round trip covers 10 units.

[`vec2_len`](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_5c0df10b87cda4a9) · [Reference inputs](../../docs/core_catalog/bindings/base_linmath.help.lm2#L52) · [Call check](../../docs/core_catalog/bindings/base_linmath.help.lm2#L66)

**Practical examples**

- [Turning a direction by a quarter rotation](../../docs/core_catalog/bindings/help/base_linmath.md#scenario-linmath-quaternion-turn)
- [Reflecting velocity from a plane](../../docs/core_catalog/bindings/help/base_linmath.md#scenario-linmath-reflection)
- [Translating a point and returning it](../../docs/core_catalog/bindings/help/base_linmath.md#scenario-linmath-transform-roundtrip)
- [A triangle area and surface normal](../../docs/core_catalog/bindings/help/base_linmath.md#scenario-linmath-triangle-normal)
- [A direction and one movement step](../../docs/core_catalog/bindings/help/base_linmath.md#scenario-linmath-unit-direction)
