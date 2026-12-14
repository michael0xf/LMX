# Vectors — 1

Vectors — the cglm library.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math.linear`.

Vector operations are grouped by component count. `dot` returns a scalar; three-dimensional `cross` returns a cross product, while its two-dimensional form returns `a₀b₁ − a₁b₀`. The `glm_`, `glmc_` and `glms_` variants provide different forms of the same interface families.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lm2) · [Example](../../docs/core_catalog/bindings/help/extras_cglm.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8587) | Vectors, matrices, quaternions and graphics transforms. |

<a id="purpose-vectors"></a>
## Vectors

Vector components, arithmetic, norms, directions and products.


<a id="family-v3"></a>
### Three-component vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v`, `src` | Input 3-component vectors (`vec3`). Array forms of `normalize` and `clamp` modify the vector in place; `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |
| `from`, `to`, `t`, `edge`, `edge0`, `edge1` | Interpolation endpoints and parameter `t`; `edge`, `edge0`, `edge1` specify `step`/`smoothstep` thresholds. |
| `n`, `eta`, `angle`, `axis` | For reflection, `n` is the normal; for refraction, `eta` is the refractive-index ratio. `angle` is in radians and `axis` specifies the rotation axis. |
| `mask` | `pack`/`unpack` converts `len` vectors between array and structure representations into `dst`; `mask` selects components for `swizzle`. |

- [`math\linear\cross`](../../docs/core_catalog/bindings/math.lm2#L25842)

  vec3 cross product

  **Call shape [`glm_cross`](../../docs/core_catalog/bindings/math.lm2#L25842):**

  ```lm2
  math\linear\cglm\cross(input_a input_b input_d)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this is just convenient wrapper

  </details>

  **Implementation in header:** [vec3.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1134) · [LMX adapter: math.lm2:25835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25835)

  Source: [vec3.h:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1123) · [LMX adapter: math.lm2:25835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25835) · [vec3.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1134) · [LMX adapter: math.lm2:25835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25835)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0f4e0195964cdd9f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cross product](https://en.wikipedia.org/wiki/Cross_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1134 (cglm: glm_cross)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1134) · [LMX adapter: math.lm2:25835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25835)

- [`math\linear\dot`](../../docs/core_catalog/bindings/math.lm2#L25743)

  vec3 dot product

  **Result:** dot product

  **Call shape [`glm_dot`](../../docs/core_catalog/bindings/math.lm2#L25743):**

  ```lm2
  math\linear\cglm\dot(input_a input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this is just convenient wrapper

  </details>

  **Implementation in header:** [vec3.h:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1150) · [LMX adapter: math.lm2:25735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25735)

  Source: [vec3.h:1138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1138) · [LMX adapter: math.lm2:25735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25735) · [vec3.h:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1150) · [LMX adapter: math.lm2:25735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25735)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8434446e96c9cf94).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Dot product](https://en.wikipedia.org/wiki/Dot_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1150 (cglm: glm_dot)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1150) · [LMX adapter: math.lm2:25735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25735)

- [`math\linear\normalize`](../../docs/core_catalog/bindings/math.lm2#L26254)

  normalize vec3 and store result in same vec

  **Call shape [`glm_normalize`](../../docs/core_catalog/bindings/math.lm2#L26254):**

  ```lm2
  math\linear\cglm\normalize(input_v)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this is just convenient wrapper

  </details>

  **Implementation in header:** [vec3.h:1163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1163) · [LMX adapter: math.lm2:26229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26229)

  Source: [vec3.h:1154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1154) · [LMX adapter: math.lm2:26229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26229) · [vec3.h:1163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1163) · [LMX adapter: math.lm2:26229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26229)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9e2191d835b5e686).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1163 (cglm: glm_normalize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1163) · [LMX adapter: math.lm2:26229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26229)

- [`math\linear\normalize_to`](../../docs/core_catalog/bindings/math.lm2#L25999)

  normalize vec3 to dest

  **Call shape [`glm_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L25999):**

  ```lm2
  math\linear\cglm\normalize_to(input_v input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this is just convenient wrapper

  </details>

  **Implementation in header:** [vec3.h:1177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1177) · [LMX adapter: math.lm2:25945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25945)

  Source: [vec3.h:1167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1167) · [LMX adapter: math.lm2:25945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25945) · [vec3.h:1177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1177) · [LMX adapter: math.lm2:25945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25945)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_de69953bc6c30be9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1177 (cglm: glm_normalize_to)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1177) · [LMX adapter: math.lm2:25945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25945)

- [`math\linear\perlin_vec3`](../../docs/core_catalog/bindings/math.lm2#L25931)

  Classic perlin noise

  **Result:** perlin noise value

  **Call shape [`glm_perlin_vec3`](../../docs/core_catalog/bindings/math.lm2#L25931):**

  ```lm2
  math\linear\cglm\perlin_vec3(input_point)
  ```

  **Implementation in header:** [noise.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fnoise.h&lang=en#line-508) · [LMX adapter: math.lm2:25919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25919)

  Source: [noise.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fnoise.h&lang=en#line-500) · [LMX adapter: math.lm2:25919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25919) · [noise.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fnoise.h&lang=en#line-508) · [LMX adapter: math.lm2:25919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25919)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_18a61c702d50bb2f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3`](../../docs/core_catalog/bindings/math.lm2#L22901)

  init vec3 using vec4

  **Call shape [`glm_vec3`](../../docs/core_catalog/bindings/math.lm2#L22901):**

  ```lm2
  math\linear\cglm\vec3(input_v4 input_dest)
  ```

  **Implementation in header:** [vec3.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-144) · [LMX adapter: math.lm2:22887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22887)

  Source: [vec3.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-136) · [LMX adapter: math.lm2:22887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22887) · [vec3.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-144) · [LMX adapter: math.lm2:22887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22887)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a67e8e8e2a036190).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:144 (cglm: glm_vec3)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-144) · [LMX adapter: math.lm2:22887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22887)

- [`math\linear\vec3_abs`](../../docs/core_catalog/bindings/math.lm2#L26006)

  absolute value of each vector item

  **Call shape [`glm_vec3_abs`](../../docs/core_catalog/bindings/math.lm2#L26006):**

  ```lm2
  math\linear\cglm\vec3_abs(input_v input_dest)
  ```

  **Implementation in header:** [vec3-ext.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-239) · [LMX adapter: math.lm2:25945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25945)

  Source: [vec3-ext.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-231) · [LMX adapter: math.lm2:25945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25945) · [vec3-ext.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-239) · [LMX adapter: math.lm2:25945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25945)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8904a08b735f2191).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3_add`](../../docs/core_catalog/bindings/math.lm2#L25545)

  add a vector to b vector store result in dest

  **Call shape [`glm_vec3_add`](../../docs/core_catalog/bindings/math.lm2#L25545):**

  ```lm2
  math\linear\cglm\vec3_add(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec3.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-283) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

  Source: [vec3.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-274) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405) · [vec3.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-283) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b7f20c36cf4ec81b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:283 (cglm: glm_vec3_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-283) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

- [`math\linear\vec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L25553)

  add two vectors and add result to sum

  **Call shape [`glm_vec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L25553):**

  ```lm2
  math\linear\cglm\vec3_addadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [vec3.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-426) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

  Source: [vec3.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-415) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405) · [vec3.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-426) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ad919c47cfd36f13).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:426 (cglm: glm_vec3_addadd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-426) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

- [`math\linear\vec3_adds`](../../docs/core_catalog/bindings/math.lm2#L20618)

  add scalar to v vector store result in dest (d = v + s)

  **Call shape [`glm_vec3_adds`](../../docs/core_catalog/bindings/math.lm2#L20618):**

  ```lm2
  math\linear\cglm\vec3_adds(input_v input_s input_dest)
  ```

  **Implementation in header:** [vec3.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-298) · [LMX adapter: math.lm2:20574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20574)

  Source: [vec3.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-289) · [LMX adapter: math.lm2:20574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20574) · [vec3.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-298) · [LMX adapter: math.lm2:20574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20574)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_740cee93aa29787d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:298 (cglm: glm_vec3_adds)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-298) · [LMX adapter: math.lm2:20574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20574)

- [`math\linear\vec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L25561)

  add two vectors and sub result to dest

  **Call shape [`glm_vec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L25561):**

  ```lm2
  math\linear\cglm\vec3_addsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [vec3.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-545) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

  Source: [vec3.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-534) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405) · [vec3.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-545) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f43e9741372c2e76).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:545 (cglm: glm_vec3_addsub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-545) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

- [`math\linear\vec3_angle`](../../docs/core_catalog/bindings/math.lm2#L25775)

  angle between two vector

  **Result:** angle as radians

  **Call shape [`glm_vec3_angle`](../../docs/core_catalog/bindings/math.lm2#L25775):**

  ```lm2
  math\linear\cglm\vec3_angle(input_a input_b)
  ```

  **Implementation in header:** [vec3.h:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-727) · [LMX adapter: math.lm2:25735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25735)

  Source: [vec3.h:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-717) · [LMX adapter: math.lm2:25735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25735) · [vec3.h:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-727) · [LMX adapter: math.lm2:25735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25735)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5ac615dd1cf689f6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:727 (cglm: glm_vec3_angle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-727) · [LMX adapter: math.lm2:25735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25735)

- [`math\linear\vec3_applesimd`](../../docs/core_catalog/bindings/math.lm2#L26225)

  converts vec3 to Apple's simd type simd_float3

  **Result:** simd_float3

  **Call shape [`glm_vec3_applesimd`](../../docs/core_catalog/bindings/math.lm2#L26225):**

  ```lm2
  math\linear\cglm\vec3_applesimd(input_v)
  ```

  **Implementation in header:** [applesimd.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=en#line-91) · [LMX adapter: math.lm2:26218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26218)

  Source: [applesimd.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=en#line-85) · [LMX adapter: math.lm2:26218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26218) · [applesimd.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=en#line-91) · [LMX adapter: math.lm2:26218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26218)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0b31d317012316c7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3_broadcast`](../../docs/core_catalog/bindings/math.lm2#L13986)

  fill a vector with specified value

  **Call shape [`glm_vec3_broadcast`](../../docs/core_catalog/bindings/math.lm2#L13986):**

  ```lm2
  math\linear\cglm\vec3_broadcast(input_val input_d)
  ```

  **Implementation in header:** [vec3-ext.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-51) · [LMX adapter: math.lm2:13973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13973)

  Source: [vec3-ext.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-43) · [LMX adapter: math.lm2:13973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13973) · [vec3-ext.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-51) · [LMX adapter: math.lm2:13973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13973)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_046863e1c4168f6c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3_center`](../../docs/core_catalog/bindings/math.lm2#L25569)

  find center point of two vector

  **Call shape [`glm_vec3_center`](../../docs/core_catalog/bindings/math.lm2#L25569):**

  ```lm2
  math\linear\cglm\vec3_center(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec3.h:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-854) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

  Source: [vec3.h:845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-845) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405) · [vec3.h:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-854) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_26b0363e28aeab06).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:854 (cglm: glm_vec3_center)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-854) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

- [`math\linear\vec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L20487)

  clamp vector's individual members between min and max values

  **Call shape [`glm_vec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L20487):**

  ```lm2
  math\linear\cglm\vec3_clamp(input_v input_minVal input_maxVal)
  ```

  **Implementation in header:** [vec3.h:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-941) · [LMX adapter: math.lm2:20472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20472)

  Source: [vec3.h:932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-932) · [LMX adapter: math.lm2:20472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20472) · [vec3.h:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-941) · [LMX adapter: math.lm2:20472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20472)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_60fad97bb09e1311).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:941 (cglm: glm_vec3_clamp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-941) · [LMX adapter: math.lm2:20472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20472)

- [`math\linear\vec3_copy`](../../docs/core_catalog/bindings/math.lm2#L25713)

  copy all members of [a] to [dest]

  **Call shape [`glm_vec3_copy`](../../docs/core_catalog/bindings/math.lm2#L25713):**

  ```lm2
  math\linear\cglm\vec3_copy(input_a input_dest)
  ```

  **Implementation in header:** [vec3.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-158) · [LMX adapter: math.lm2:25701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25701)

  Source: [vec3.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-150) · [LMX adapter: math.lm2:25701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25701) · [vec3.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-158) · [LMX adapter: math.lm2:25701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25701)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_23397551da1bf5bb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:158 (cglm: glm_vec3_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-158) · [LMX adapter: math.lm2:25701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25701)

- [`math\linear\vec3_cross`](../../docs/core_catalog/bindings/math.lm2#L25577)

  cross product of two vector (RH)

  **Call shape [`glm_vec3_cross`](../../docs/core_catalog/bindings/math.lm2#L25577):**

  ```lm2
  math\linear\cglm\vec3_cross(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec3.h:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-694) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

  Source: [vec3.h:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-685) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405) · [vec3.h:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-694) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5985de1a3cb85e46).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cross product](https://en.wikipedia.org/wiki/Cross_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:694 (cglm: glm_vec3_cross)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-694) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

- [`math\linear\vec3_crossn`](../../docs/core_catalog/bindings/math.lm2#L25585)

  cross product of two vector (RH) and normalize the result

  **Call shape [`glm_vec3_crossn`](../../docs/core_catalog/bindings/math.lm2#L25585):**

  ```lm2
  math\linear\cglm\vec3_crossn(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec3.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-712) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

  Source: [vec3.h:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-703) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405) · [vec3.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-712) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e02c7beccbdd593b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cross product](https://en.wikipedia.org/wiki/Cross_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:712 (cglm: glm_vec3_crossn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-712) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

- [`math\linear\vec3_distance`](../../docs/core_catalog/bindings/math.lm2#L25783)

  distance between two vectors

  **Result:** returns distance

  **Call shape [`glm_vec3_distance`](../../docs/core_catalog/bindings/math.lm2#L25783):**

  ```lm2
  math\linear\cglm\vec3_distance(input_a input_b)
  ```

  **Implementation in header:** [vec3.h:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-883) · [LMX adapter: math.lm2:25735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25735)

  Source: [vec3.h:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-874) · [LMX adapter: math.lm2:25735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25735) · [vec3.h:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-883) · [LMX adapter: math.lm2:25735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25735)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c67a8de2589fa0a0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:883 (cglm: glm_vec3_distance)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-883) · [LMX adapter: math.lm2:25735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25735)

- [`math\linear\vec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L25791)

  squared distance between two vectors

  **Result:** returns squared distance (distance * distance)

  **Call shape [`glm_vec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L25791):**

  ```lm2
  math\linear\cglm\vec3_distance2(input_a input_b)
  ```

  **Implementation in header:** [vec3.h:868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-868) · [LMX adapter: math.lm2:25735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25735)

  Source: [vec3.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-859) · [LMX adapter: math.lm2:25735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25735) · [vec3.h:868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-868) · [LMX adapter: math.lm2:25735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25735)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c064b1b590ea545d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:868 (cglm: glm_vec3_distance2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-868) · [LMX adapter: math.lm2:25735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25735)

- [`math\linear\vec3_div`](../../docs/core_catalog/bindings/math.lm2#L25593)

  div vector with another component-wise division: d = a / b

  **Call shape [`glm_vec3_div`](../../docs/core_catalog/bindings/math.lm2#L25593):**

  ```lm2
  math\linear\cglm\vec3_div(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec3.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-394) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

  Source: [vec3.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-385) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405) · [vec3.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-394) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b51dbd9c87aabbf1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:394 (cglm: glm_vec3_div)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-394) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

- [`math\linear\vec3_divs`](../../docs/core_catalog/bindings/math.lm2#L20626)

  div vector with scalar: d = v / s

  **Call shape [`glm_vec3_divs`](../../docs/core_catalog/bindings/math.lm2#L20626):**

  ```lm2
  math\linear\cglm\vec3_divs(input_v input_s input_dest)
  ```

  **Implementation in header:** [vec3.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-409) · [LMX adapter: math.lm2:20574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20574)

  Source: [vec3.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-400) · [LMX adapter: math.lm2:20574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20574) · [vec3.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-409) · [LMX adapter: math.lm2:20574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20574)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_205546adc3801bb1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:409 (cglm: glm_vec3_divs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-409) · [LMX adapter: math.lm2:20574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20574)

- [`math\linear\vec3_dot`](../../docs/core_catalog/bindings/math.lm2#L25799)

  vec3 dot product

  **Result:** dot product

  **Call shape [`glm_vec3_dot`](../../docs/core_catalog/bindings/math.lm2#L25799):**

  ```lm2
  math\linear\cglm\vec3_dot(input_a input_b)
  ```

  **Implementation in header:** [vec3.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-196) · [LMX adapter: math.lm2:25735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25735)

  Source: [vec3.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-186) · [LMX adapter: math.lm2:25735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25735) · [vec3.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-196) · [LMX adapter: math.lm2:25735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25735)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5556b3ac3b0eead1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Dot product](https://en.wikipedia.org/wiki/Dot_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:196 (cglm: glm_vec3_dot)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-196) · [LMX adapter: math.lm2:25735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25735)

- [`math\linear\vec3_eq`](../../docs/core_catalog/bindings/math.lm2#L20426)

  check if vector is equal to value (without epsilon)

  **Call shape [`glm_vec3_eq`](../../docs/core_catalog/bindings/math.lm2#L20426):**

  ```lm2
  math\linear\cglm\vec3_eq(input_v input_val)
  ```

  **Implementation in header:** [vec3-ext.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-75) · [LMX adapter: math.lm2:20418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20418)

  Source: [vec3-ext.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-67) · [LMX adapter: math.lm2:20418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20418) · [vec3-ext.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-75) · [LMX adapter: math.lm2:20418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20418)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d0a82037cbbaf9f6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3_eq_all`](../../docs/core_catalog/bindings/math.lm2#L26083)

  check if vector members are equal (without epsilon)

  **Call shape [`glm_vec3_eq_all`](../../docs/core_catalog/bindings/math.lm2#L26083):**

  ```lm2
  math\linear\cglm\vec3_eq_all(input_v)
  ```

  **Implementation in header:** [vec3-ext.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-100) · [LMX adapter: math.lm2:26077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26077)

  Source: [vec3-ext.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-93) · [LMX adapter: math.lm2:26077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26077) · [vec3-ext.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-100) · [LMX adapter: math.lm2:26077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26077)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ec13178c215d2893).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L20433)

  check if vector is equal to value (with epsilon)

  **Call shape [`glm_vec3_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L20433):**

  ```lm2
  math\linear\cglm\vec3_eq_eps(input_v input_val)
  ```

  **Implementation in header:** [vec3-ext.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-87) · [LMX adapter: math.lm2:20418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20418)

  Source: [vec3-ext.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-79) · [LMX adapter: math.lm2:20418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20418) · [vec3-ext.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-87) · [LMX adapter: math.lm2:20418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20418)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c5608425758860b6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L25724)

  check if vector is equal to another (without epsilon)

  **Call shape [`glm_vec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L25724):**

  ```lm2
  math\linear\cglm\vec3_eqv(input_a input_b)
  ```

  **Implementation in header:** [vec3-ext.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-112) · [LMX adapter: math.lm2:25717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25717)

  Source: [vec3-ext.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-104) · [LMX adapter: math.lm2:25717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25717) · [vec3-ext.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-112) · [LMX adapter: math.lm2:25717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25717)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e436724437abefb8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L25731)

  check if vector is equal to another (with epsilon)

  **Call shape [`glm_vec3_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L25731):**

  ```lm2
  math\linear\cglm\vec3_eqv_eps(input_a input_b)
  ```

  **Implementation in header:** [vec3-ext.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-126) · [LMX adapter: math.lm2:25717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25717)

  Source: [vec3-ext.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-118) · [LMX adapter: math.lm2:25717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25717) · [vec3-ext.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-126) · [LMX adapter: math.lm2:25717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25717)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6009df783d955fa5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3_faceforward`](../../docs/core_catalog/bindings/math.lm2#L25915)

  a vector pointing in the same direction as another

  **Call shape [`glm_vec3_faceforward`](../../docs/core_catalog/bindings/math.lm2#L25915):**

  ```lm2
  math\linear\cglm\vec3_faceforward(input_n input_v input_nref input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  orients a vector to point away from a surface as defined by its normal

  </details>

  **Implementation in header:** [vec3.h:1207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1207) · [LMX adapter: math.lm2:25899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25899)

  Source: [vec3.h:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1195) · [LMX adapter: math.lm2:25899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25899) · [vec3.h:1207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1207) · [LMX adapter: math.lm2:25899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25899)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fb063a7291c0b218).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1207 (cglm: glm_vec3_faceforward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1207) · [LMX adapter: math.lm2:25899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25899)

- [`math\linear\vec3_fill`](../../docs/core_catalog/bindings/math.lm2#L20467)

  fill a vector with specified value

  **Call shape [`glm_vec3_fill`](../../docs/core_catalog/bindings/math.lm2#L20467):**

  ```lm2
  math\linear\cglm\vec3_fill(input_v input_val)
  ```

  **Implementation in header:** [vec3-ext.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-63) · [LMX adapter: math.lm2:20454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20454)

  Source: [vec3-ext.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-55) · [LMX adapter: math.lm2:20454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20454) · [vec3-ext.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-63) · [LMX adapter: math.lm2:20454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20454)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b251256da5296e51).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3_floor`](../../docs/core_catalog/bindings/math.lm2#L26013)

  floor of each vector item

  **Call shape [`glm_vec3_floor`](../../docs/core_catalog/bindings/math.lm2#L26013):**

  ```lm2
  math\linear\cglm\vec3_floor(input_v input_dest)
  ```

  **Implementation in header:** [vec3-ext.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-267) · [LMX adapter: math.lm2:25945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25945)

  Source: [vec3-ext.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-259) · [LMX adapter: math.lm2:25945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25945) · [vec3-ext.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-267) · [LMX adapter: math.lm2:25945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25945)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ec7e5a000dba1d72).

  **Further reading:** [DevDocs: floor (related C operation)](https://devdocs.io/c/numeric/math/floor) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3_fract`](../../docs/core_catalog/bindings/math.lm2#L26020)

  fractional part of each vector item

  **Call shape [`glm_vec3_fract`](../../docs/core_catalog/bindings/math.lm2#L26020):**

  ```lm2
  math\linear\cglm\vec3_fract(input_v input_dest)
  ```

  **Implementation in header:** [vec3-ext.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-253) · [LMX adapter: math.lm2:25945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25945)

  Source: [vec3-ext.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-245) · [LMX adapter: math.lm2:25945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25945) · [vec3-ext.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-253) · [LMX adapter: math.lm2:25945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25945)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fb7789bb101153ef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3_hadd`](../../docs/core_catalog/bindings/math.lm2#L26147)

  vector reduction by summation

  **Result:** sum of all vector's elements

  **Call shape [`glm_vec3_hadd`](../../docs/core_catalog/bindings/math.lm2#L26147):**

  ```lm2
  math\linear\cglm\vec3_hadd(input_v)
  ```

  <a id="worked-capi_c7d59a88860f5568"></a>
  **LMX example · `glm_vec3_hadd`**

  Measure how far the result of `vec3_hadd` lies from `reference`.

  ```lm2
  float: observed := math\linear\cglm\vec3_hadd(v), difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  <details>
  <summary>Details from the library documentation</summary>

  warning: could overflow

  </details>

  **Implementation in header:** [vec3-ext.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-329) · [LMX adapter: math.lm2:26105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26105)

  Source: [vec3-ext.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-320) · [LMX adapter: math.lm2:26105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26105) · [vec3-ext.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-329) · [LMX adapter: math.lm2:26105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26105)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c7d59a88860f5568).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3_isinf`](../../docs/core_catalog/bindings/math.lm2#L26089)

  check if one of items is INFINITY you should only use this in DEBUG mode or very critical asserts

  **Call shape [`glm_vec3_isinf`](../../docs/core_catalog/bindings/math.lm2#L26089):**

  ```lm2
  math\linear\cglm\vec3_isinf(input_v)
  ```

  **Implementation in header:** [vec3-ext.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-195) · [LMX adapter: math.lm2:26077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26077)

  Source: [vec3-ext.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-187) · [LMX adapter: math.lm2:26077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26077) · [vec3-ext.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-195) · [LMX adapter: math.lm2:26077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26077)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b3dfecbb23ba014b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3_isnan`](../../docs/core_catalog/bindings/math.lm2#L26095)

  check if one of items is NaN (not a number) you should only use this in DEBUG mode or very critical asserts

  **Call shape [`glm_vec3_isnan`](../../docs/core_catalog/bindings/math.lm2#L26095):**

  ```lm2
  math\linear\cglm\vec3_isnan(input_v)
  ```

  **Implementation in header:** [vec3-ext.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-178) · [LMX adapter: math.lm2:26077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26077)

  Source: [vec3-ext.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-170) · [LMX adapter: math.lm2:26077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26077) · [vec3-ext.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-178) · [LMX adapter: math.lm2:26077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26077)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ae830a1173954ce2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3_isvalid`](../../docs/core_catalog/bindings/math.lm2#L26101)

  check if all items are valid number you should only use this in DEBUG mode or very critical asserts

  **Call shape [`glm_vec3_isvalid`](../../docs/core_catalog/bindings/math.lm2#L26101):**

  ```lm2
  math\linear\cglm\vec3_isvalid(input_v)
  ```

  **Implementation in header:** [vec3-ext.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-212) · [LMX adapter: math.lm2:26077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26077)

  Source: [vec3-ext.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-204) · [LMX adapter: math.lm2:26077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26077) · [vec3-ext.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-212) · [LMX adapter: math.lm2:26077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26077)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b56c23bbbac53880).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3_lerp`](../../docs/core_catalog/bindings/math.lm2#L21093)

  linear interpolation between two vectors

  **Call shape [`glm_vec3_lerp`](../../docs/core_catalog/bindings/math.lm2#L21093):**

  ```lm2
  math\linear\cglm\vec3_lerp(input_from input_to input_t input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  formula:  from + s * (to - from)

  </details>

  **Implementation in header:** [vec3.h:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-959) · [LMX adapter: math.lm2:21035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21035)

  Source: [vec3.h:947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-947) · [LMX adapter: math.lm2:21035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21035) · [vec3.h:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-959) · [LMX adapter: math.lm2:21035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21035)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c029e58fa25ea05b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:959 (cglm: glm_vec3_lerp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-959) · [LMX adapter: math.lm2:21035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21035)

- [`math\linear\vec3_lerpc`](../../docs/core_catalog/bindings/math.lm2#L21102)

  linear interpolation between two vectors (clamped)

  **Call shape [`glm_vec3_lerpc`](../../docs/core_catalog/bindings/math.lm2#L21102):**

  ```lm2
  math\linear\cglm\vec3_lerpc(input_from input_to input_t input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  formula:  from + s * (to - from)

  </details>

  **Implementation in header:** [vec3.h:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-981) · [LMX adapter: math.lm2:21035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21035)

  Source: [vec3.h:969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-969) · [LMX adapter: math.lm2:21035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21035) · [vec3.h:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-981) · [LMX adapter: math.lm2:21035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21035)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_36732bb8037a85cb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:981 (cglm: glm_vec3_lerpc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-981) · [LMX adapter: math.lm2:21035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21035)

- [`math\linear\vec3_make`](../../docs/core_catalog/bindings/math.lm2#L12998)

  Create three dimensional vector from pointer

  **Call shape [`glm_vec3_make`](../../docs/core_catalog/bindings/math.lm2#L12998):**

  ```lm2
  math\linear\cglm\vec3_make(input_src input_dest)
  ```

  **Implementation in header:** [vec3.h:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1189) · [LMX adapter: math.lm2:12985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12985)

  Source: [vec3.h:1181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1181) · [LMX adapter: math.lm2:12985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12985) · [vec3.h:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1189) · [LMX adapter: math.lm2:12985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12985)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5ca1f5037a3b5ea3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1189 (cglm: glm_vec3_make)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1189) · [LMX adapter: math.lm2:12985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12985)

- [`math\linear\vec3_max`](../../docs/core_catalog/bindings/math.lm2#L26153)

  max value of vector

  **Call shape [`glm_vec3_max`](../../docs/core_catalog/bindings/math.lm2#L26153):**

  ```lm2
  math\linear\cglm\vec3_max(input_v)
  ```

  **Implementation in header:** [vec3-ext.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-139) · [LMX adapter: math.lm2:26105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26105)

  Source: [vec3-ext.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-132) · [LMX adapter: math.lm2:26105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26105) · [vec3-ext.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-139) · [LMX adapter: math.lm2:26105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26105)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2aeda8b71dd3be6d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L25601)

  add max of two vectors to result/dest

  **Call shape [`glm_vec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L25601):**

  ```lm2
  math\linear\cglm\vec3_maxadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [vec3.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-494) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

  Source: [vec3.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-483) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405) · [vec3.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-494) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ae89655f9cedbeca).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:494 (cglm: glm_vec3_maxadd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-494) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

- [`math\linear\vec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L25609)

  sub max of two vectors to result/dest

  **Call shape [`glm_vec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L25609):**

  ```lm2
  math\linear\cglm\vec3_maxsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it applies -= operator so dest must be initialized

  </details>

  **Implementation in header:** [vec3.h:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-596) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

  Source: [vec3.h:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-585) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405) · [vec3.h:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-596) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4bf1f2a7716b98f3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:596 (cglm: glm_vec3_maxsub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-596) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

- [`math\linear\vec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L25617)

  max values of vectors

  **Call shape [`glm_vec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L25617):**

  ```lm2
  math\linear\cglm\vec3_maxv(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec3.h:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-896) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

  Source: [vec3.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-887) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405) · [vec3.h:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-896) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4920bb0f377ad3d0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:896 (cglm: glm_vec3_maxv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-896) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

- [`math\linear\vec3_min`](../../docs/core_catalog/bindings/math.lm2#L26159)

  min value of vector

  **Call shape [`glm_vec3_min`](../../docs/core_catalog/bindings/math.lm2#L26159):**

  ```lm2
  math\linear\cglm\vec3_min(input_v)
  ```

  **Implementation in header:** [vec3-ext.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-158) · [LMX adapter: math.lm2:26105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26105)

  Source: [vec3-ext.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-151) · [LMX adapter: math.lm2:26105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26105) · [vec3-ext.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-158) · [LMX adapter: math.lm2:26105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26105)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3b9e6ff7bccba406).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L25625)

  add min of two vectors to result/dest

  **Call shape [`glm_vec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L25625):**

  ```lm2
  math\linear\cglm\vec3_minadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [vec3.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-511) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

  Source: [vec3.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-500) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405) · [vec3.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-511) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ba022b5bf57e9709).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:511 (cglm: glm_vec3_minadd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-511) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

- [`math\linear\vec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L25633)

  sub min of two vectors to result/dest

  **Call shape [`glm_vec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L25633):**

  ```lm2
  math\linear\cglm\vec3_minsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it applies -= operator so dest must be initialized

  </details>

  **Implementation in header:** [vec3.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-613) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

  Source: [vec3.h:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-602) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405) · [vec3.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-613) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_61662b11829601e5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:613 (cglm: glm_vec3_minsub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-613) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

- [`math\linear\vec3_minv`](../../docs/core_catalog/bindings/math.lm2#L25641)

  min values of vectors

  **Call shape [`glm_vec3_minv`](../../docs/core_catalog/bindings/math.lm2#L25641):**

  ```lm2
  math\linear\cglm\vec3_minv(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec3.h:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-911) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

  Source: [vec3.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-902) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405) · [vec3.h:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-911) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_044481e0ded78687).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:911 (cglm: glm_vec3_minv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-911) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

- [`math\linear\vec3_mix`](../../docs/core_catalog/bindings/math.lm2#L21111)

  linear interpolation between two vectors

  **Call shape [`glm_vec3_mix`](../../docs/core_catalog/bindings/math.lm2#L21111):**

  ```lm2
  math\linear\cglm\vec3_mix(input_from input_to input_t input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  formula:  from + s * (to - from)

  </details>

  **Implementation in header:** [vec3.h:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-997) · [LMX adapter: math.lm2:21035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21035)

  Source: [vec3.h:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-985) · [LMX adapter: math.lm2:21035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21035) · [vec3.h:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-997) · [LMX adapter: math.lm2:21035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21035)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bb174a703748a722).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:997 (cglm: glm_vec3_mix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-997) · [LMX adapter: math.lm2:21035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21035)

- [`math\linear\vec3_mixc`](../../docs/core_catalog/bindings/math.lm2#L21120)

  linear interpolation between two vectors (clamped)

  **Call shape [`glm_vec3_mixc`](../../docs/core_catalog/bindings/math.lm2#L21120):**

  ```lm2
  math\linear\cglm\vec3_mixc(input_from input_to input_t input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  formula:  from + s * (to - from)

  </details>

  **Implementation in header:** [vec3.h:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1013) · [LMX adapter: math.lm2:21035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21035)

  Source: [vec3.h:1001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1001) · [LMX adapter: math.lm2:21035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21035) · [vec3.h:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1013) · [LMX adapter: math.lm2:21035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21035)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3af55615c0c16659).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1013 (cglm: glm_vec3_mixc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1013) · [LMX adapter: math.lm2:21035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21035)

- [`math\linear\vec3_mods`](../../docs/core_catalog/bindings/math.lm2#L20634)

  mod of each vector item, result is written to dest (dest = v % s)

  **Call shape [`glm_vec3_mods`](../../docs/core_catalog/bindings/math.lm2#L20634):**

  ```lm2
  math\linear\cglm\vec3_mods(input_v input_s input_dest)
  ```

  **Implementation in header:** [vec3-ext.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-282) · [LMX adapter: math.lm2:20574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20574)

  Source: [vec3-ext.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-273) · [LMX adapter: math.lm2:20574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20574) · [vec3-ext.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-282) · [LMX adapter: math.lm2:20574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20574)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_eae2402cdb32b6df).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3_mul`](../../docs/core_catalog/bindings/math.lm2#L25649)

  multiply two vectors (component-wise multiplication)

  **Call shape [`glm_vec3_mul`](../../docs/core_catalog/bindings/math.lm2#L25649):**

  ```lm2
  math\linear\cglm\vec3_mul(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec3.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-343) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

  Source: [vec3.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-334) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405) · [vec3.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-343) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8eb0932934ac6356).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:343 (cglm: glm_vec3_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-343) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

- [`math\linear\vec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L25657)

  mul two vectors and add result to dest

  **Call shape [`glm_vec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L25657):**

  ```lm2
  math\linear\cglm\vec3_muladd(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [vec3.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-460) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

  Source: [vec3.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-449) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405) · [vec3.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-460) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_579248bb9f1729b4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:460 (cglm: glm_vec3_muladd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-460) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

- [`math\linear\vec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L20522)

  mul vector with scalar and add result to sum

  **Call shape [`glm_vec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L20522):**

  ```lm2
  math\linear\cglm\vec3_muladds(input_a input_s input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [vec3.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-477) · [LMX adapter: math.lm2:20492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20492)

  Source: [vec3.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-466) · [LMX adapter: math.lm2:20492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20492) · [vec3.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-477) · [LMX adapter: math.lm2:20492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20492)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a4b18dc124658d3a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:477 (cglm: glm_vec3_muladds)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-477) · [LMX adapter: math.lm2:20492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20492)

- [`math\linear\vec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L25665)

  mul two vectors and sub result to dest

  **Call shape [`glm_vec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L25665):**

  ```lm2
  math\linear\cglm\vec3_mulsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it applies -= operator so dest must be initialized

  </details>

  **Implementation in header:** [vec3.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-562) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

  Source: [vec3.h:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-551) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405) · [vec3.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-562) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_725dd3440d3989b6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:562 (cglm: glm_vec3_mulsub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-562) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

- [`math\linear\vec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L20530)

  mul vector with scalar and sub result to dest

  **Call shape [`glm_vec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L20530):**

  ```lm2
  math\linear\cglm\vec3_mulsubs(input_a input_s input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it applies -= operator so dest must be initialized

  </details>

  **Implementation in header:** [vec3.h:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-579) · [LMX adapter: math.lm2:20492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20492)

  Source: [vec3.h:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-568) · [LMX adapter: math.lm2:20492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20492) · [vec3.h:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-579) · [LMX adapter: math.lm2:20492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20492)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5a3dca2dd6b6dfb7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:579 (cglm: glm_vec3_mulsubs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-579) · [LMX adapter: math.lm2:20492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20492)

- [`math\linear\vec3_negate`](../../docs/core_catalog/bindings/math.lm2#L26260)

  negate vector components

  **Call shape [`glm_vec3_negate`](../../docs/core_catalog/bindings/math.lm2#L26260):**

  ```lm2
  math\linear\cglm\vec3_negate(input_v)
  ```

  **Implementation in header:** [vec3.h:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-640) · [LMX adapter: math.lm2:26229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26229)

  Source: [vec3.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-633) · [LMX adapter: math.lm2:26229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26229) · [vec3.h:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-640) · [LMX adapter: math.lm2:26229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26229)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8b992572c9b0bb1b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:640 (cglm: glm_vec3_negate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-640) · [LMX adapter: math.lm2:26229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26229)

- [`math\linear\vec3_negate_to`](../../docs/core_catalog/bindings/math.lm2#L26027)

  negate vector components and store result in dest

  **Call shape [`glm_vec3_negate_to`](../../docs/core_catalog/bindings/math.lm2#L26027):**

  ```lm2
  math\linear\cglm\vec3_negate_to(input_v input_dest)
  ```

  **Implementation in header:** [vec3.h:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-627) · [LMX adapter: math.lm2:25945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25945)

  Source: [vec3.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-619) · [LMX adapter: math.lm2:25945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25945) · [vec3.h:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-627) · [LMX adapter: math.lm2:25945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25945)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b48333a733a576f3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:627 (cglm: glm_vec3_negate_to)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-627) · [LMX adapter: math.lm2:25945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25945)

- [`math\linear\vec3_norm`](../../docs/core_catalog/bindings/math.lm2#L26166)

  euclidean norm (magnitude), also called L2 norm this will give magnitude of vector in euclidean space

  **Result:** norm

  **Call shape [`glm_vec3_norm`](../../docs/core_catalog/bindings/math.lm2#L26166):**

  ```lm2
  math\linear\cglm\vec3_norm(input_v)
  ```

  **Implementation in header:** [vec3.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-227) · [LMX adapter: math.lm2:26105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26105)

  Source: [vec3.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-217) · [LMX adapter: math.lm2:26105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26105) · [vec3.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-227) · [LMX adapter: math.lm2:26105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26105)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b876ce0b9907a0ae).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:227 (cglm: glm_vec3_norm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-227) · [LMX adapter: math.lm2:26105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26105)

- [`math\linear\vec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L26173)

  norm * norm (magnitude) of vec

  **Result:** norm * norm

  **Call shape [`glm_vec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L26173):**

  ```lm2
  math\linear\cglm\vec3_norm2(input_v)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  we can use this func instead of calling norm * norm, because it would call
  sqrtf function twice but with this func we can avoid func call, maybe this is
  not good name for this func

  </details>

  **Implementation in header:** [vec3.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-213) · [LMX adapter: math.lm2:26105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26105)

  Source: [vec3.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-200) · [LMX adapter: math.lm2:26105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26105) · [vec3.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-213) · [LMX adapter: math.lm2:26105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26105)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b923e3ac2a9afff7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:213 (cglm: glm_vec3_norm2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-213) · [LMX adapter: math.lm2:26105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26105)

- [`math\linear\vec3_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L26181)

  infinity norm of vec3 Also known as Maximum norm. Infinity Norm is the largest magnitude among each element of a vector. It is calculated as the maximum of the absolute values of the vector components.

  **Result:** infinity norm

  **Call shape [`glm_vec3_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L26181):**

  ```lm2
  math\linear\cglm\vec3_norm_inf(input_v)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This computes:
  inf norm = max(|v[0]|, |v[1]|, |v[2]|)

  </details>

  **Implementation in header:** [vec3.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-268) · [LMX adapter: math.lm2:26105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26105)

  Source: [vec3.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-253) · [LMX adapter: math.lm2:26105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26105) · [vec3.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-268) · [LMX adapter: math.lm2:26105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26105)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_63f92a185085b8ca).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:268 (cglm: glm_vec3_norm_inf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-268) · [LMX adapter: math.lm2:26105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26105)

- [`math\linear\vec3_norm_one`](../../docs/core_catalog/bindings/math.lm2#L26190)

  L1 norm of vec3 Also known as Manhattan Distance or Taxicab norm. L1 Norm is the sum of the magnitudes of the vectors in a space. It is calculated as the sum of the absolute values of the vector components. In this norm, all the components of the vector are weighted equally.

  **Result:** L1 norm

  **Call shape [`glm_vec3_norm_one`](../../docs/core_catalog/bindings/math.lm2#L26190):**

  ```lm2
  math\linear\cglm\vec3_norm_one(input_v)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This computes:
  R = |v[0]| + |v[1]| + |v[2]|

  </details>

  **Implementation in header:** [vec3.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-247) · [LMX adapter: math.lm2:26105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26105)

  Source: [vec3.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-231) · [LMX adapter: math.lm2:26105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26105) · [vec3.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-247) · [LMX adapter: math.lm2:26105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26105)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_90f093f1568a00e9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:247 (cglm: glm_vec3_norm_one)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-247) · [LMX adapter: math.lm2:26105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26105)

- [`math\linear\vec3_normalize`](../../docs/core_catalog/bindings/math.lm2#L26266)

  normalize vec3 and store result in same vec

  **Call shape [`glm_vec3_normalize`](../../docs/core_catalog/bindings/math.lm2#L26266):**

  ```lm2
  math\linear\cglm\vec3_normalize(input_v)
  ```

  **Implementation in header:** [vec3.h:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-651) · [LMX adapter: math.lm2:26229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26229)

  Source: [vec3.h:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-644) · [LMX adapter: math.lm2:26229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26229) · [vec3.h:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-651) · [LMX adapter: math.lm2:26229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26229)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9a9bb78acc7adb32).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:651 (cglm: glm_vec3_normalize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-651) · [LMX adapter: math.lm2:26229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26229)

- [`math\linear\vec3_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L26034)

  normalize vec3 to dest

  **Call shape [`glm_vec3_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L26034):**

  ```lm2
  math\linear\cglm\vec3_normalize_to(input_v input_dest)
  ```

  **Implementation in header:** [vec3.h:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-672) · [LMX adapter: math.lm2:25945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25945)

  Source: [vec3.h:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-664) · [LMX adapter: math.lm2:25945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25945) · [vec3.h:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-672) · [LMX adapter: math.lm2:25945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25945)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9c668b3a072004c8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:672 (cglm: glm_vec3_normalize_to)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-672) · [LMX adapter: math.lm2:25945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25945)

- [`math\linear\vec3_one`](../../docs/core_catalog/bindings/math.lm2#L26272)

  make vector one

  **Call shape [`glm_vec3_one`](../../docs/core_catalog/bindings/math.lm2#L26272):**

  ```lm2
  math\linear\cglm\vec3_one(input_v)
  ```

  **Implementation in header:** [vec3.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-182) · [LMX adapter: math.lm2:26229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26229)

  Source: [vec3.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-175) · [LMX adapter: math.lm2:26229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26229) · [vec3.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-182) · [LMX adapter: math.lm2:26229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26229)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a3b4c0a2f84e11bb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:182 (cglm: glm_vec3_one)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-182) · [LMX adapter: math.lm2:26229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26229)

- [`math\linear\vec3_ortho`](../../docs/core_catalog/bindings/math.lm2#L26041)

  possible orthogonal/perpendicular vector

  **Call shape [`glm_vec3_ortho`](../../docs/core_catalog/bindings/math.lm2#L26041):**

  ```lm2
  math\linear\cglm\vec3_ortho(input_v input_dest)
  ```

  **Implementation in header:** [vec3.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-925) · [LMX adapter: math.lm2:25945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25945)

  Source: [vec3.h:917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-917) · [LMX adapter: math.lm2:25945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25945) · [vec3.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-925) · [LMX adapter: math.lm2:25945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25945)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3885261e5d4a4557).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: vec3.h:925 (cglm: glm_vec3_ortho)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-925) · [LMX adapter: math.lm2:25945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25945)

- [`math\linear\vec3_print`](../../docs/core_catalog/bindings/math.lm2#L20413)

  **Call shape [`glm_vec3_print`](../../docs/core_catalog/bindings/math.lm2#L20413):**

  ```lm2
  math\linear\cglm\vec3_print(input_vec input_ostream)
  ```

  **Implementation in header:** [io.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-287) · [LMX adapter: math.lm2:20401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20401)

  Source: [io.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-287) · [LMX adapter: math.lm2:20401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20401) · [io.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-287) · [LMX adapter: math.lm2:20401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20401)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_075c27239ea6f3be).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3_proj`](../../docs/core_catalog/bindings/math.lm2#L25673)

  project a vector onto b vector

  **Call shape [`glm_vec3_proj`](../../docs/core_catalog/bindings/math.lm2#L25673):**

  ```lm2
  math\linear\cglm\vec3_proj(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec3.h:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-839) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

  Source: [vec3.h:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-830) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405) · [vec3.h:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-839) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_465eea2101facc4c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:839 (cglm: glm_vec3_proj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-839) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

- [`math\linear\vec3_reflect`](../../docs/core_catalog/bindings/math.lm2#L26073)

  reflection vector using an incident ray and a surface normal

  **Call shape [`glm_vec3_reflect`](../../docs/core_catalog/bindings/math.lm2#L26073):**

  ```lm2
  math\linear\cglm\vec3_reflect(input_v input_n input_dest)
  ```

  **Implementation in header:** [vec3.h:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1226) · [LMX adapter: math.lm2:26059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26059)

  Source: [vec3.h:1217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1217) · [LMX adapter: math.lm2:26059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26059) · [vec3.h:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1226) · [LMX adapter: math.lm2:26059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26059)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_abc6058923b99acc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1226 (cglm: glm_vec3_reflect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1226) · [LMX adapter: math.lm2:26059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26059)

- [`math\linear\vec3_refract`](../../docs/core_catalog/bindings/math.lm2#L21176)

  computes refraction vector for an incident vector and a surface normal.

  **Result:** true if refraction occurs; false if total internal reflection occurs.

  **Call shape [`glm_vec3_refract`](../../docs/core_catalog/bindings/math.lm2#L21176):**

  ```lm2
  math\linear\cglm\vec3_refract(input_v input_n input_eta input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  calculates the refraction vector based on Snell's law. If total internal reflection
  occurs (angle too great given eta), dest is set to zero and returns false.
  Otherwise, computes refraction vector, stores it in dest, and returns true.

  </details>

  **Implementation in header:** [vec3.h:1248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1248) · [LMX adapter: math.lm2:21164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21164)

  Source: [vec3.h:1232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1232) · [LMX adapter: math.lm2:21164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21164) · [vec3.h:1248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1248) · [LMX adapter: math.lm2:21164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21164)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_17d5a06bb5fac1a2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1248 (cglm: glm_vec3_refract)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1248) · [LMX adapter: math.lm2:21164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21164)

- [`math\linear\vec3_rotate`](../../docs/core_catalog/bindings/math.lm2#L20570)

  rotate vec3 around axis by angle using Rodrigues' rotation formula

  **Call shape [`glm_vec3_rotate`](../../docs/core_catalog/bindings/math.lm2#L20570):**

  ```lm2
  math\linear\cglm\vec3_rotate(input_v input_angle input_axis)
  ```

  **Implementation in header:** [vec3.h:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-751) · [LMX adapter: math.lm2:20554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20554)

  Source: [vec3.h:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-742) · [LMX adapter: math.lm2:20554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20554) · [vec3.h:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-751) · [LMX adapter: math.lm2:20554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20554)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_102920dc93621ae7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:751 (cglm: glm_vec3_rotate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-751) · [LMX adapter: math.lm2:20554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20554)

- [`math\linear\vec3_rotate_m3`](../../docs/core_catalog/bindings/math.lm2#L16094)

  apply rotation matrix to vector

  **Call shape [`glm_vec3_rotate_m3`](../../docs/core_catalog/bindings/math.lm2#L16094):**

  ```lm2
  math\linear\cglm\vec3_rotate_m3(input_m input_v input_dest)
  ```

  **Implementation in header:** [vec3.h:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-812) · [LMX adapter: math.lm2:16064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16064)

  Source: [vec3.h:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-803) · [LMX adapter: math.lm2:16064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16064) · [vec3.h:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-812) · [LMX adapter: math.lm2:16064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16064)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b666ed1bcfad00f1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:812 (cglm: glm_vec3_rotate_m3)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-812) · [LMX adapter: math.lm2:16064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16064)

- [`math\linear\vec3_rotate_m4`](../../docs/core_catalog/bindings/math.lm2#L17992)

  apply rotation matrix to vector

  **Call shape [`glm_vec3_rotate_m4`](../../docs/core_catalog/bindings/math.lm2#L17992):**

  ```lm2
  math\linear\cglm\vec3_rotate_m4(input_m input_v input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  matrix format should be (no perspective):
  a  b  c  x
  e  f  g  y
  i  j  k  z
  0  0  0  w

  </details>

  **Implementation in header:** [vec3.h:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-789) · [LMX adapter: math.lm2:17977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17977)

  Source: [vec3.h:774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-774) · [LMX adapter: math.lm2:17977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17977) · [vec3.h:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-789) · [LMX adapter: math.lm2:17977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17977)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b158750a9c5a513e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:789 (cglm: glm_vec3_rotate_m4)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-789) · [LMX adapter: math.lm2:17977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17977)

- [`math\linear\vec3_scale`](../../docs/core_catalog/bindings/math.lm2#L20642)

  multiply/scale vec3 vector with scalar: result = v * s

  **Call shape [`glm_vec3_scale`](../../docs/core_catalog/bindings/math.lm2#L20642):**

  ```lm2
  math\linear\cglm\vec3_scale(input_v input_s input_dest)
  ```

  **Implementation in header:** [vec3.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-358) · [LMX adapter: math.lm2:20574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20574)

  Source: [vec3.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-349) · [LMX adapter: math.lm2:20574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20574) · [vec3.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-358) · [LMX adapter: math.lm2:20574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20574)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dbb776f86d1a4db8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:358 (cglm: glm_vec3_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-358) · [LMX adapter: math.lm2:20574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20574)

- [`math\linear\vec3_scale_as`](../../docs/core_catalog/bindings/math.lm2#L20650)

  make vec3 vector scale as specified: result = unit(v) * s

  **Call shape [`glm_vec3_scale_as`](../../docs/core_catalog/bindings/math.lm2#L20650):**

  ```lm2
  math\linear\cglm\vec3_scale_as(input_v input_s input_dest)
  ```

  **Implementation in header:** [vec3.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-373) · [LMX adapter: math.lm2:20574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20574)

  Source: [vec3.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-364) · [LMX adapter: math.lm2:20574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20574) · [vec3.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-373) · [LMX adapter: math.lm2:20574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20574)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4ddb6f54dd68cbd4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:373 (cglm: glm_vec3_scale_as)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-373) · [LMX adapter: math.lm2:20574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20574)

- [`math\linear\vec3_sign`](../../docs/core_catalog/bindings/math.lm2#L26048)

  get sign of 32 bit float as +1, -1, 0

  **Call shape [`glm_vec3_sign`](../../docs/core_catalog/bindings/math.lm2#L26048):**

  ```lm2
  math\linear\cglm\vec3_sign(input_v input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Important: It returns 0 for zero/NaN input

  </details>

  **Implementation in header:** [vec3-ext.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-225) · [LMX adapter: math.lm2:25945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25945)

  Source: [vec3-ext.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-216) · [LMX adapter: math.lm2:25945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25945) · [vec3-ext.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-225) · [LMX adapter: math.lm2:25945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25945)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_50549ce0840bbd17).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L21129)

  smooth Hermite interpolation between two vectors

  **Call shape [`glm_vec3_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L21129):**

  ```lm2
  math\linear\cglm\vec3_smoothinterp(input_from input_to input_t input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  formula:  from + s * (to - from)

  </details>

  **Implementation in header:** [vec3.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1076) · [LMX adapter: math.lm2:21035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21035)

  Source: [vec3.h:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1064) · [LMX adapter: math.lm2:21035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21035) · [vec3.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1076) · [LMX adapter: math.lm2:21035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21035)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e80a03a244dee8ac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1076 (cglm: glm_vec3_smoothinterp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1076) · [LMX adapter: math.lm2:21035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21035)

- [`math\linear\vec3_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L21138)

  smooth Hermite interpolation between two vectors (clamped)

  **Call shape [`glm_vec3_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L21138):**

  ```lm2
  math\linear\cglm\vec3_smoothinterpc(input_from input_to input_t input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  formula:  from + s * (to - from)

  </details>

  **Implementation in header:** [vec3.h:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1098) · [LMX adapter: math.lm2:21035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21035)

  Source: [vec3.h:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1086) · [LMX adapter: math.lm2:21035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21035) · [vec3.h:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1098) · [LMX adapter: math.lm2:21035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21035)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1a90baa609697a98).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1098 (cglm: glm_vec3_smoothinterpc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1098) · [LMX adapter: math.lm2:21035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21035)

- [`math\linear\vec3_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L25877)

  threshold function with a smooth transition

  **Call shape [`glm_vec3_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L25877):**

  ```lm2
  math\linear\cglm\vec3_smoothstep(input_edge0 input_edge1 input_x input_dest)
  ```

  **Implementation in header:** [vec3.h:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1058) · [LMX adapter: math.lm2:25861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25861)

  Source: [vec3.h:1048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1048) · [LMX adapter: math.lm2:25861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25861) · [vec3.h:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1058) · [LMX adapter: math.lm2:25861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25861)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_72ead695e142c490).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1058 (cglm: glm_vec3_smoothstep)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1058) · [LMX adapter: math.lm2:25861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25861)

- [`math\linear\vec3_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L13589)

  threshold function with a smooth transition (unidimensional)

  **Call shape [`glm_vec3_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L13589):**

  ```lm2
  math\linear\cglm\vec3_smoothstep_uni(input_edge0 input_edge1 input_x input_dest)
  ```

  **Implementation in header:** [vec3.h:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1042) · [LMX adapter: math.lm2:13572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13572)

  Source: [vec3.h:1032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1032) · [LMX adapter: math.lm2:13572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13572) · [vec3.h:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1042) · [LMX adapter: math.lm2:13572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13572)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f1e434cd9bca6222).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1042 (cglm: glm_vec3_smoothstep_uni)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1042) · [LMX adapter: math.lm2:13572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13572)

- [`math\linear\vec3_sqrt`](../../docs/core_catalog/bindings/math.lm2#L26055)

  square root of each vector item

  **Call shape [`glm_vec3_sqrt`](../../docs/core_catalog/bindings/math.lm2#L26055):**

  ```lm2
  math\linear\cglm\vec3_sqrt(input_v input_dest)
  ```

  **Implementation in header:** [vec3-ext.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-341) · [LMX adapter: math.lm2:25945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25945)

  Source: [vec3-ext.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-333) · [LMX adapter: math.lm2:25945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25945) · [vec3-ext.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-341) · [LMX adapter: math.lm2:25945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25945)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_885a7d6960637883).

  **Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3_step`](../../docs/core_catalog/bindings/math.lm2#L25895)

  threshold function

  **Call shape [`glm_vec3_step`](../../docs/core_catalog/bindings/math.lm2#L25895):**

  ```lm2
  math\linear\cglm\vec3_step(input_edge input_x input_dest)
  ```

  **Implementation in header:** [vec3.h:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1026) · [LMX adapter: math.lm2:25881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25881)

  Source: [vec3.h:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1017) · [LMX adapter: math.lm2:25881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25881) · [vec3.h:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1026) · [LMX adapter: math.lm2:25881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25881)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_96f41faf3dde2f89).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1026 (cglm: glm_vec3_step)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1026) · [LMX adapter: math.lm2:25881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25881)

- [`math\linear\vec3_stepr`](../../docs/core_catalog/bindings/math.lm2#L20550)

  threshold a value with *vector* as the threshold condition is: (x < edge[i]) ? 0.0 : 1.0

  **Call shape [`glm_vec3_stepr`](../../docs/core_catalog/bindings/math.lm2#L20550):**

  ```lm2
  math\linear\cglm\vec3_stepr(input_edge input_x input_dest)
  ```

  **Implementation in header:** [vec3-ext.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-314) · [LMX adapter: math.lm2:20534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20534)

  Source: [vec3-ext.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-304) · [LMX adapter: math.lm2:20534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20534) · [vec3-ext.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-314) · [LMX adapter: math.lm2:20534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20534)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_522f202e56072cc3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3_steps`](../../docs/core_catalog/bindings/math.lm2#L14006)

  threshold each vector item with scalar condition is: (x[i] < edge) ? 0.0 : 1.0

  **Call shape [`glm_vec3_steps`](../../docs/core_catalog/bindings/math.lm2#L14006):**

  ```lm2
  math\linear\cglm\vec3_steps(input_edge input_x input_dest)
  ```

  **Implementation in header:** [vec3-ext.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-298) · [LMX adapter: math.lm2:13991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13991)

  Source: [vec3-ext.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-288) · [LMX adapter: math.lm2:13991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13991) · [vec3-ext.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-298) · [LMX adapter: math.lm2:13991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13991)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d1f8411a9ae92dc2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3_sub`](../../docs/core_catalog/bindings/math.lm2#L25681)

  subtract b vector from a vector store result in dest

  **Call shape [`glm_vec3_sub`](../../docs/core_catalog/bindings/math.lm2#L25681):**

  ```lm2
  math\linear\cglm\vec3_sub(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec3.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-313) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

  Source: [vec3.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-304) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405) · [vec3.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-313) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_788401d6d0fab3e0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:313 (cglm: glm_vec3_sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-313) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

- [`math\linear\vec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L25689)

  sub two vectors and add result to dest

  **Call shape [`glm_vec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L25689):**

  ```lm2
  math\linear\cglm\vec3_subadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [vec3.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-443) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

  Source: [vec3.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-432) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405) · [vec3.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-443) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c8766349b6ed76c6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:443 (cglm: glm_vec3_subadd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-443) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

- [`math\linear\vec3_subs`](../../docs/core_catalog/bindings/math.lm2#L20658)

  subtract scalar from v vector store result in dest (d = v - s)

  **Call shape [`glm_vec3_subs`](../../docs/core_catalog/bindings/math.lm2#L20658):**

  ```lm2
  math\linear\cglm\vec3_subs(input_v input_s input_dest)
  ```

  **Implementation in header:** [vec3.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-328) · [LMX adapter: math.lm2:20574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20574)

  Source: [vec3.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-319) · [LMX adapter: math.lm2:20574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20574) · [vec3.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-328) · [LMX adapter: math.lm2:20574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20574)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2af3ed9b5d7ff9ab).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:328 (cglm: glm_vec3_subs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-328) · [LMX adapter: math.lm2:20574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20574)

- [`math\linear\vec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L25697)

  sub two vectors and sub result to dest

  **Call shape [`glm_vec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L25697):**

  ```lm2
  math\linear\cglm\vec3_subsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [vec3.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-528) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

  Source: [vec3.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-517) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405) · [vec3.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-528) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4f54ba71568cacfe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:528 (cglm: glm_vec3_subsub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-528) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25405)

- [`math\linear\vec3_swap`](../../docs/core_catalog/bindings/math.lm2#L25831)

  swap two vectors

  **Call shape [`glm_vec3_swap`](../../docs/core_catalog/bindings/math.lm2#L25831):**

  ```lm2
  math\linear\cglm\vec3_swap(input_a input_b)
  ```

  **Implementation in header:** [vec3.h:1270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1270) · [LMX adapter: math.lm2:25819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25819)

  Source: [vec3.h:1265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1265) · [LMX adapter: math.lm2:25819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25819) · [vec3.h:1270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1270) · [LMX adapter: math.lm2:25819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25819)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2be73a02bd30beae).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1270 (cglm: glm_vec3_swap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1270) · [LMX adapter: math.lm2:25819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25819)

- [`math\linear\vec3_swizzle`](../../docs/core_catalog/bindings/math.lm2#L20727)

  swizzle vector components

  **Call shape [`glm_vec3_swizzle`](../../docs/core_catalog/bindings/math.lm2#L20727):**

  ```lm2
  math\linear\cglm\vec3_swizzle(input_v input_mask input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  you can use existing masks e.g. GLM_XXX, GLM_ZYX

  </details>

  **Implementation in header:** [vec3.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1113) · [LMX adapter: math.lm2:20711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20711)

  Source: [vec3.h:1102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1102) · [LMX adapter: math.lm2:20711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20711) · [vec3.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1113) · [LMX adapter: math.lm2:20711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20711)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ac50ac16bd66dc10).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:1113 (cglm: glm_vec3_swizzle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1113) · [LMX adapter: math.lm2:20711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20711)

- [`math\linear\vec3_zero`](../../docs/core_catalog/bindings/math.lm2#L26278)

  make vector zero

  **Call shape [`glm_vec3_zero`](../../docs/core_catalog/bindings/math.lm2#L26278):**

  ```lm2
  math\linear\cglm\vec3_zero(input_v)
  ```

  **Implementation in header:** [vec3.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-171) · [LMX adapter: math.lm2:26229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26229)

  Source: [vec3.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-164) · [LMX adapter: math.lm2:26229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26229) · [vec3.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-171) · [LMX adapter: math.lm2:26229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26229)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a3446c797f417e76).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:171 (cglm: glm_vec3_zero)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-171) · [LMX adapter: math.lm2:26229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26229)

<a id="family-iv2"></a>
### Two-component integer vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v` | Input vectors of 2 integer components (`ivec2`); array `clamp` modifies it in place, while `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |

- [`math\linear\ivec2`](../../docs/core_catalog/bindings/math.lm2#L14133)

  init ivec2 using vec3 or vec4

  **Call shape [`glm_ivec2`](../../docs/core_catalog/bindings/math.lm2#L14133):**

  ```lm2
  math\linear\cglm\ivec2(input_v input_dest)
  ```

  **Implementation in header:** [ivec2.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-78) · [LMX adapter: math.lm2:14120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14120)

  Source: [ivec2.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-70) · [LMX adapter: math.lm2:14120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14120) · [ivec2.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-78) · [LMX adapter: math.lm2:14120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14120)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ac82061cb7b1de07).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_abs`](../../docs/core_catalog/bindings/math.lm2#L10261)

  absolute value of v

  **Call shape [`glm_ivec2_abs`](../../docs/core_catalog/bindings/math.lm2#L10261):**

  ```lm2
  math\linear\cglm\ivec2_abs(input_v input_dest)
  ```

  **Implementation in header:** [ivec2.h:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-654) · [LMX adapter: math.lm2:10249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10249)

  Source: [ivec2.h:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-646) · [LMX adapter: math.lm2:10249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10249) · [ivec2.h:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-654) · [LMX adapter: math.lm2:10249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10249)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_89838cdba260378e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_add`](../../docs/core_catalog/bindings/math.lm2#L10016)

  add vector [a] to vector [b] and store result in [dest]

  **Call shape [`glm_ivec2_add`](../../docs/core_catalog/bindings/math.lm2#L10016):**

  ```lm2
  math\linear\cglm\ivec2_add(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec2.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-157) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890)

  Source: [ivec2.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-148) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890) · [ivec2.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-157) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5164138d0063881d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L10024)

  add vector [a] with vector [b] and add result to vector [dest]

  **Call shape [`glm_ivec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L10024):**

  ```lm2
  math\linear\cglm\ivec2_addadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec2.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-285) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890)

  Source: [ivec2.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-274) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890) · [ivec2.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-285) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3c56971d7329bed5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_addadds`](../../docs/core_catalog/bindings/math.lm2#L14277)

  add scalar [s] onto vector [a] and add result to vector [dest]

  **Call shape [`glm_ivec2_addadds`](../../docs/core_catalog/bindings/math.lm2#L14277):**

  ```lm2
  math\linear\cglm\ivec2_addadds(input_a input_s input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec2.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-301) · [LMX adapter: math.lm2:14226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14226)

  Source: [ivec2.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-290) · [LMX adapter: math.lm2:14226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14226) · [ivec2.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-301) · [LMX adapter: math.lm2:14226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14226)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a7f8252426f006df).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_adds`](../../docs/core_catalog/bindings/math.lm2#L14358)

  add scalar s to vector [v] and store result in [dest]

  **Call shape [`glm_ivec2_adds`](../../docs/core_catalog/bindings/math.lm2#L14358):**

  ```lm2
  math\linear\cglm\ivec2_adds(input_v input_s input_dest)
  ```

  **Implementation in header:** [ivec2.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-171) · [LMX adapter: math.lm2:14321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14321)

  Source: [ivec2.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-162) · [LMX adapter: math.lm2:14321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14321) · [ivec2.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-171) · [LMX adapter: math.lm2:14321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14321)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_aea946a7e096521e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L10032)

  add vector [a] to vector [b] and subtract the result from [dest]

  **Call shape [`glm_ivec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L10032):**

  ```lm2
  math\linear\cglm\ivec2_addsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies -= operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec2.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-445) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890)

  Source: [ivec2.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-434) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890) · [ivec2.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-445) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1bba2f0366482984).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_addsubs`](../../docs/core_catalog/bindings/math.lm2#L14285)

  add scalar [s] to vector [a] and subtract the result from [dest]

  **Call shape [`glm_ivec2_addsubs`](../../docs/core_catalog/bindings/math.lm2#L14285):**

  ```lm2
  math\linear\cglm\ivec2_addsubs(input_a input_s input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies -= operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec2.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-461) · [LMX adapter: math.lm2:14226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14226)

  Source: [ivec2.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-450) · [LMX adapter: math.lm2:14226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14226) · [ivec2.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-461) · [LMX adapter: math.lm2:14226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14226)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_36bb0e966056cc47).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L14221)

  clamp each member of [v] between minVal and maxVal (inclusive)

  **Call shape [`glm_ivec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L14221):**

  ```lm2
  math\linear\cglm\ivec2_clamp(input_v input_minVal input_maxVal)
  ```

  **Implementation in header:** [ivec2.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-634) · [LMX adapter: math.lm2:14206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14206)

  Source: [ivec2.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-625) · [LMX adapter: math.lm2:14206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14206) · [ivec2.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-634) · [LMX adapter: math.lm2:14206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14206)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b55b5a06b04b095d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_copy`](../../docs/core_catalog/bindings/math.lm2#L10160)

  copy all members of [a] to [dest]

  **Call shape [`glm_ivec2_copy`](../../docs/core_catalog/bindings/math.lm2#L10160):**

  ```lm2
  math\linear\cglm\ivec2_copy(input_a input_dest)
  ```

  **Implementation in header:** [ivec2.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-91) · [LMX adapter: math.lm2:10148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10148)

  Source: [ivec2.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-83) · [LMX adapter: math.lm2:10148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10148) · [ivec2.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-91) · [LMX adapter: math.lm2:10148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10148)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_46fd903055b3620e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_cross`](../../docs/core_catalog/bindings/math.lm2#L10219)

  ivec2 cross product

  **Result:** Z component of cross product

  **Call shape [`glm_ivec2_cross`](../../docs/core_catalog/bindings/math.lm2#L10219):**

  ```lm2
  math\linear\cglm\ivec2_cross(input_a input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  REF: http://allenchou.net/2013/07/cross-product-of-2d-vectors/

  </details>

  **Implementation in header:** [ivec2.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-144) · [LMX adapter: math.lm2:10193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10193)

  Source: [ivec2.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-132) · [LMX adapter: math.lm2:10193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10193) · [ivec2.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-144) · [LMX adapter: math.lm2:10193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10193)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_db0ce1231c40ee20).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cross product](https://en.wikipedia.org/wiki/Cross_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_distance`](../../docs/core_catalog/bindings/math.lm2#L10189)

  distance between two vectors

  **Result:** returns distance

  **Call shape [`glm_ivec2_distance`](../../docs/core_catalog/bindings/math.lm2#L10189):**

  ```lm2
  math\linear\cglm\ivec2_distance(input_a input_b)
  ```

  **Implementation in header:** [ivec2.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-555) · [LMX adapter: math.lm2:10175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10175)

  Source: [ivec2.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-546) · [LMX adapter: math.lm2:10175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10175) · [ivec2.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-555) · [LMX adapter: math.lm2:10175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10175)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0713727b1eba3e48).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L10227)

  squared distance between two vectors

  **Result:** returns squared distance (distance * distance)

  **Call shape [`glm_ivec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L10227):**

  ```lm2
  math\linear\cglm\ivec2_distance2(input_a input_b)
  ```

  **Implementation in header:** [ivec2.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-539) · [LMX adapter: math.lm2:10193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10193)

  Source: [ivec2.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-530) · [LMX adapter: math.lm2:10193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10193) · [ivec2.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-539) · [LMX adapter: math.lm2:10193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10193)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c52d0a5f7fc939de).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_div`](../../docs/core_catalog/bindings/math.lm2#L10040)

  div vector with another component-wise division: d = a / b

  **Call shape [`glm_ivec2_div`](../../docs/core_catalog/bindings/math.lm2#L10040):**

  ```lm2
  math\linear\cglm\ivec2_div(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec2.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-241) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890)

  Source: [ivec2.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-232) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890) · [ivec2.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-241) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e7556832d441832a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_divs`](../../docs/core_catalog/bindings/math.lm2#L14366)

  div vector with scalar: d = v / s

  **Call shape [`glm_ivec2_divs`](../../docs/core_catalog/bindings/math.lm2#L14366):**

  ```lm2
  math\linear\cglm\ivec2_divs(input_v input_s input_dest)
  ```

  **Implementation in header:** [ivec2.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-255) · [LMX adapter: math.lm2:14321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14321)

  Source: [ivec2.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-246) · [LMX adapter: math.lm2:14321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14321) · [ivec2.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-255) · [LMX adapter: math.lm2:14321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14321)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7cbc7ae29bee6e01).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_dot`](../../docs/core_catalog/bindings/math.lm2#L10235)

  ivec2 dot product

  **Result:** dot product

  **Call shape [`glm_ivec2_dot`](../../docs/core_catalog/bindings/math.lm2#L10235):**

  ```lm2
  math\linear\cglm\ivec2_dot(input_a input_b)
  ```

  <a id="worked-capi_bbd7383ce32b8f69"></a>
  **LMX example · `glm_ivec2_dot`**

  Test whether the nonzero grid vectors (2, 1) and (−1, 2) are perpendicular.

  ```lm2
  int: product := math\linear\cglm\ivec2_dot(first second), perpendicular := product = 0
  ```

  Their dot product is −2 + 2 = 0. They form a right angle.

  **Implementation in header:** [ivec2.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-128) · [LMX adapter: math.lm2:10193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10193)

  Source: [ivec2.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-118) · [LMX adapter: math.lm2:10193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10193) · [ivec2.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-128) · [LMX adapter: math.lm2:10193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10193)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bbd7383ce32b8f69).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Dot product](https://en.wikipedia.org/wiki/Dot_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_eq`](../../docs/core_catalog/bindings/math.lm2#L14173)

  check if vector is equal to value

  **Call shape [`glm_ivec2_eq`](../../docs/core_catalog/bindings/math.lm2#L14173):**

  ```lm2
  math\linear\cglm\ivec2_eq(input_v input_val)
  ```

  **Implementation in header:** [ivec2.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-580) · [LMX adapter: math.lm2:14165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14165)

  Source: [ivec2.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-572) · [LMX adapter: math.lm2:14165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14165) · [ivec2.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-580) · [LMX adapter: math.lm2:14165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14165)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c204324e3cc14bcf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L10171)

  check if vector is equal to another

  **Call shape [`glm_ivec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L10171):**

  ```lm2
  math\linear\cglm\ivec2_eqv(input_a input_b)
  ```

  **Implementation in header:** [ivec2.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-592) · [LMX adapter: math.lm2:10164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10164)

  Source: [ivec2.h:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-584) · [LMX adapter: math.lm2:10164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10164) · [ivec2.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-592) · [LMX adapter: math.lm2:10164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10164)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cbfcd71271582377).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_fill`](../../docs/core_catalog/bindings/math.lm2#L14201)

  fill a vector with specified value

  **Call shape [`glm_ivec2_fill`](../../docs/core_catalog/bindings/math.lm2#L14201):**

  ```lm2
  math\linear\cglm\ivec2_fill(input_v input_val)
  ```

  **Implementation in header:** [ivec2.h:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-568) · [LMX adapter: math.lm2:14188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14188)

  Source: [ivec2.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-560) · [LMX adapter: math.lm2:14188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14188) · [ivec2.h:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-568) · [LMX adapter: math.lm2:14188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14188)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1256b484423f7f99).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L10048)

  add maximum of vector [a] and vector [b] to vector [dest]

  **Call shape [`glm_ivec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L10048):**

  ```lm2
  math\linear\cglm\ivec2_maxadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec2.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-381) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890)

  Source: [ivec2.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-370) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890) · [ivec2.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-381) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6066dae70e6b4b93).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L10056)

  subtract maximum of vector [a] and vector [b] from vector [dest]

  **Call shape [`glm_ivec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L10056):**

  ```lm2
  math\linear\cglm\ivec2_maxsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec2.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-509) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890)

  Source: [ivec2.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-498) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890) · [ivec2.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-509) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1f5c1809f98e3fa4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L10064)

  set each member of dest to greater of vector a and b

  **Call shape [`glm_ivec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L10064):**

  ```lm2
  math\linear\cglm\ivec2_maxv(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec2.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-606) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890)

  Source: [ivec2.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-597) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890) · [ivec2.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-606) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4c2c73d28ae29fac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L10072)

  add minimum of vector [a] and vector [b] to vector [dest]

  **Call shape [`glm_ivec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L10072):**

  ```lm2
  math\linear\cglm\ivec2_minadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec2.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-397) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890)

  Source: [ivec2.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-386) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890) · [ivec2.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-397) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_41eaeff61065f25f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L10080)

  subtract minimum of vector [a] and vector [b] from vector [dest]

  **Call shape [`glm_ivec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L10080):**

  ```lm2
  math\linear\cglm\ivec2_minsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies -= operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec2.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-525) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890)

  Source: [ivec2.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-514) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890) · [ivec2.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-525) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d28f5bb319fa2d6e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_minv`](../../docs/core_catalog/bindings/math.lm2#L10088)

  set each member of dest to lesser of vector a and b

  **Call shape [`glm_ivec2_minv`](../../docs/core_catalog/bindings/math.lm2#L10088):**

  ```lm2
  math\linear\cglm\ivec2_minv(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec2.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-620) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890)

  Source: [ivec2.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-611) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890) · [ivec2.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-620) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_11a99095528e59ab).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_mod`](../../docs/core_catalog/bindings/math.lm2#L10096)

  mod vector with another component-wise modulo: d = a % b

  **Call shape [`glm_ivec2_mod`](../../docs/core_catalog/bindings/math.lm2#L10096):**

  ```lm2
  math\linear\cglm\ivec2_mod(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec2.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-269) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890)

  Source: [ivec2.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-260) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890) · [ivec2.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-269) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1fa03c15516340f3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_mul`](../../docs/core_catalog/bindings/math.lm2#L10104)

  multiply vector [a] with vector [b] and store result in [dest]

  **Call shape [`glm_ivec2_mul`](../../docs/core_catalog/bindings/math.lm2#L10104):**

  ```lm2
  math\linear\cglm\ivec2_mul(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec2.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-213) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890)

  Source: [ivec2.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-204) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890) · [ivec2.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-213) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9adc18c63aaed0a0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L10112)

  multiply vector [a] with vector [b] and add result to [dest]

  **Call shape [`glm_ivec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L10112):**

  ```lm2
  math\linear\cglm\ivec2_muladd(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec2.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-349) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890)

  Source: [ivec2.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-338) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890) · [ivec2.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-349) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6ad72fadc9cfe2df).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L14293)

  multiply vector [a] with scalar [s] and add result to [dest]

  **Call shape [`glm_ivec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L14293):**

  ```lm2
  math\linear\cglm\ivec2_muladds(input_a input_s input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec2.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-365) · [LMX adapter: math.lm2:14226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14226)

  Source: [ivec2.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-354) · [LMX adapter: math.lm2:14226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14226) · [ivec2.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-365) · [LMX adapter: math.lm2:14226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14226)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3bb266e3ba71c902).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L10120)

  multiply vector [a] and vector [b] and subtract the result from [dest]

  **Call shape [`glm_ivec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L10120):**

  ```lm2
  math\linear\cglm\ivec2_mulsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies -= operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec2.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-477) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890)

  Source: [ivec2.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-466) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890) · [ivec2.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-477) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_923b897375134df5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L14301)

  multiply vector [a] with scalar [s] and subtract the result from [dest]

  **Call shape [`glm_ivec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L14301):**

  ```lm2
  math\linear\cglm\ivec2_mulsubs(input_a input_s input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies -= operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec2.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-493) · [LMX adapter: math.lm2:14226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14226)

  Source: [ivec2.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-482) · [LMX adapter: math.lm2:14226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14226) · [ivec2.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-493) · [LMX adapter: math.lm2:14226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14226)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_35a10e0c239c45fb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_one`](../../docs/core_catalog/bindings/math.lm2#L10280)

  set all members of [v] to one

  **Call shape [`glm_ivec2_one`](../../docs/core_catalog/bindings/math.lm2#L10280):**

  ```lm2
  math\linear\cglm\ivec2_one(input_v)
  ```

  **Implementation in header:** [ivec2.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-114) · [LMX adapter: math.lm2:10265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10265)

  Source: [ivec2.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-107) · [LMX adapter: math.lm2:10265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10265) · [ivec2.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-114) · [LMX adapter: math.lm2:10265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10265)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_326ff72bd56f6008).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_print`](../../docs/core_catalog/bindings/math.lm2#L14160)

  **Call shape [`glm_ivec2_print`](../../docs/core_catalog/bindings/math.lm2#L14160):**

  ```lm2
  math\linear\cglm\ivec2_print(input_vec input_ostream)
  ```

  **Implementation in header:** [io.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-349) · [LMX adapter: math.lm2:14154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14154)

  Source: [io.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-349) · [LMX adapter: math.lm2:14154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14154) · [io.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-349) · [LMX adapter: math.lm2:14154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14154)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3651fe38bc869034).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_scale`](../../docs/core_catalog/bindings/math.lm2#L14374)

  multiply vector [a] with scalar s and store result in [dest]

  **Call shape [`glm_ivec2_scale`](../../docs/core_catalog/bindings/math.lm2#L14374):**

  ```lm2
  math\linear\cglm\ivec2_scale(input_v input_s input_dest)
  ```

  **Implementation in header:** [ivec2.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-227) · [LMX adapter: math.lm2:14321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14321)

  Source: [ivec2.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-218) · [LMX adapter: math.lm2:14321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14321) · [ivec2.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-227) · [LMX adapter: math.lm2:14321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14321)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2372f2257055a54d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_sub`](../../docs/core_catalog/bindings/math.lm2#L10128)

  subtract vector [b] from vector [a] and store result in [dest]

  **Call shape [`glm_ivec2_sub`](../../docs/core_catalog/bindings/math.lm2#L10128):**

  ```lm2
  math\linear\cglm\ivec2_sub(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec2.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-185) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890)

  Source: [ivec2.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-176) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890) · [ivec2.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-185) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_31f3cb8016c420b8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L10136)

  subtract vector [a] from vector [b] and add result to [dest]

  **Call shape [`glm_ivec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L10136):**

  ```lm2
  math\linear\cglm\ivec2_subadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec2.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-317) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890)

  Source: [ivec2.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-306) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890) · [ivec2.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-317) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b7ae2ae386191809).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_subadds`](../../docs/core_catalog/bindings/math.lm2#L14309)

  subtract scalar [s] from vector [a] and add result to [dest]

  **Call shape [`glm_ivec2_subadds`](../../docs/core_catalog/bindings/math.lm2#L14309):**

  ```lm2
  math\linear\cglm\ivec2_subadds(input_a input_s input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec2.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-333) · [LMX adapter: math.lm2:14226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14226)

  Source: [ivec2.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-322) · [LMX adapter: math.lm2:14226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14226) · [ivec2.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-333) · [LMX adapter: math.lm2:14226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14226)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_097a0a523bfe7c58).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_subs`](../../docs/core_catalog/bindings/math.lm2#L14382)

  subtract scalar s from vector [v] and store result in [dest]

  **Call shape [`glm_ivec2_subs`](../../docs/core_catalog/bindings/math.lm2#L14382):**

  ```lm2
  math\linear\cglm\ivec2_subs(input_v input_s input_dest)
  ```

  **Implementation in header:** [ivec2.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-199) · [LMX adapter: math.lm2:14321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14321)

  Source: [ivec2.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-190) · [LMX adapter: math.lm2:14321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14321) · [ivec2.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-199) · [LMX adapter: math.lm2:14321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14321)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_eee87348465f8b1b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L10144)

  subtract vector [a] from vector [b] and subtract result from [dest]

  **Call shape [`glm_ivec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L10144):**

  ```lm2
  math\linear\cglm\ivec2_subsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies -= operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec2.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-413) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890)

  Source: [ivec2.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-402) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890) · [ivec2.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-413) · [LMX adapter: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9890)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_18e2112b4c12470c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_subsubs`](../../docs/core_catalog/bindings/math.lm2#L14317)

  subtract scalar [s] from vector [a] and subtract result from [dest]

  **Call shape [`glm_ivec2_subsubs`](../../docs/core_catalog/bindings/math.lm2#L14317):**

  ```lm2
  math\linear\cglm\ivec2_subsubs(input_a input_s input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies -= operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec2.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-429) · [LMX adapter: math.lm2:14226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14226)

  Source: [ivec2.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-418) · [LMX adapter: math.lm2:14226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14226) · [ivec2.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-429) · [LMX adapter: math.lm2:14226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14226)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2068944cfe82280b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_zero`](../../docs/core_catalog/bindings/math.lm2#L10286)

  set all members of [v] to zero

  **Call shape [`glm_ivec2_zero`](../../docs/core_catalog/bindings/math.lm2#L10286):**

  ```lm2
  math\linear\cglm\ivec2_zero(input_v)
  ```

  **Implementation in header:** [ivec2.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-103) · [LMX adapter: math.lm2:10265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10265)

  Source: [ivec2.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-96) · [LMX adapter: math.lm2:10265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10265) · [ivec2.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-103) · [LMX adapter: math.lm2:10265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10265)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_32d9ca6681b1d81f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

<a id="family-iv3"></a>
### Three-component integer vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v` | Input vectors of 3 integer components (`ivec3`); array `clamp` modifies it in place, while `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |

- [`math\linear\ivec3`](../../docs/core_catalog/bindings/math.lm2#L15176)

  init ivec3 using ivec4

  **Call shape [`glm_ivec3`](../../docs/core_catalog/bindings/math.lm2#L15176):**

  ```lm2
  math\linear\cglm\ivec3(input_v4 input_dest)
  ```

  **Implementation in header:** [ivec3.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-79) · [LMX adapter: math.lm2:15163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15163)

  Source: [ivec3.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-71) · [LMX adapter: math.lm2:15163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15163) · [ivec3.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-79) · [LMX adapter: math.lm2:15163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15163)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0ea4629b008bbd46).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_abs`](../../docs/core_catalog/bindings/math.lm2#L10844)

  absolute value of v

  **Call shape [`glm_ivec3_abs`](../../docs/core_catalog/bindings/math.lm2#L10844):**

  ```lm2
  math\linear\cglm\ivec3_abs(input_v input_dest)
  ```

  **Implementation in header:** [ivec3.h:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-707) · [LMX adapter: math.lm2:10832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10832)

  Source: [ivec3.h:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-699) · [LMX adapter: math.lm2:10832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10832) · [ivec3.h:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-707) · [LMX adapter: math.lm2:10832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10832)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e76fdd31feb5a723).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_add`](../../docs/core_catalog/bindings/math.lm2#L10613)

  add vector [a] to vector [b] and store result in [dest]

  **Call shape [`glm_ivec3_add`](../../docs/core_catalog/bindings/math.lm2#L10613):**

  ```lm2
  math\linear\cglm\ivec3_add(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec3.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-175) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487)

  Source: [ivec3.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-166) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487) · [ivec3.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-175) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6333e127491c9d2b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L10621)

  add vector [a] with vector [b] and add result to vector [dest]

  **Call shape [`glm_ivec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L10621):**

  ```lm2
  math\linear\cglm\ivec3_addadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec3.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-314) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487)

  Source: [ivec3.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-303) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487) · [ivec3.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-314) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6b1971be0e2c05c7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_addadds`](../../docs/core_catalog/bindings/math.lm2#L14676)

  add scalar [s] onto vector [a] and add result to vector [dest]

  **Call shape [`glm_ivec3_addadds`](../../docs/core_catalog/bindings/math.lm2#L14676):**

  ```lm2
  math\linear\cglm\ivec3_addadds(input_a input_s input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec3.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-331) · [LMX adapter: math.lm2:14625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14625)

  Source: [ivec3.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-320) · [LMX adapter: math.lm2:14625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14625) · [ivec3.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-331) · [LMX adapter: math.lm2:14625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14625)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_eba3cd3391e0eb6e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_adds`](../../docs/core_catalog/bindings/math.lm2#L14757)

  add scalar s to vector [v] and store result in [dest]

  **Call shape [`glm_ivec3_adds`](../../docs/core_catalog/bindings/math.lm2#L14757):**

  ```lm2
  math\linear\cglm\ivec3_adds(input_v input_s input_dest)
  ```

  **Implementation in header:** [ivec3.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-190) · [LMX adapter: math.lm2:14720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14720)

  Source: [ivec3.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-181) · [LMX adapter: math.lm2:14720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14720) · [ivec3.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-190) · [LMX adapter: math.lm2:14720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14720)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7171d61dd77e5fbb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L10629)

  add vector [a] to vector [b] and subtract the result from [dest]

  **Call shape [`glm_ivec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L10629):**

  ```lm2
  math\linear\cglm\ivec3_addsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies -= operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec3.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-484) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487)

  Source: [ivec3.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-473) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487) · [ivec3.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-484) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7060b285e2a81845).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_addsubs`](../../docs/core_catalog/bindings/math.lm2#L14684)

  add scalar [s] to vector [a] and subtract the result from [dest]

  **Call shape [`glm_ivec3_addsubs`](../../docs/core_catalog/bindings/math.lm2#L14684):**

  ```lm2
  math\linear\cglm\ivec3_addsubs(input_a input_s input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies -= operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec3.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-501) · [LMX adapter: math.lm2:14625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14625)

  Source: [ivec3.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-490) · [LMX adapter: math.lm2:14625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14625) · [ivec3.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-501) · [LMX adapter: math.lm2:14625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14625)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_20d94f16b57064a2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L14620)

  clamp each member of [v] between minVal and maxVal (inclusive)

  **Call shape [`glm_ivec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L14620):**

  ```lm2
  math\linear\cglm\ivec3_clamp(input_v input_minVal input_maxVal)
  ```

  **Implementation in header:** [ivec3.h:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-682) · [LMX adapter: math.lm2:14605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14605)

  Source: [ivec3.h:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-673) · [LMX adapter: math.lm2:14605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14605) · [ivec3.h:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-682) · [LMX adapter: math.lm2:14605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14605)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_716f2f9136df255e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_copy`](../../docs/core_catalog/bindings/math.lm2#L10757)

  copy all members of [a] to [dest]

  **Call shape [`glm_ivec3_copy`](../../docs/core_catalog/bindings/math.lm2#L10757):**

  ```lm2
  math\linear\cglm\ivec3_copy(input_a input_dest)
  ```

  **Implementation in header:** [ivec3.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-93) · [LMX adapter: math.lm2:10745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10745)

  Source: [ivec3.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-85) · [LMX adapter: math.lm2:10745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10745) · [ivec3.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-93) · [LMX adapter: math.lm2:10745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10745)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b31a6244c3d16522).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_distance`](../../docs/core_catalog/bindings/math.lm2#L10786)

  distance between two vectors

  **Result:** returns distance

  **Call shape [`glm_ivec3_distance`](../../docs/core_catalog/bindings/math.lm2#L10786):**

  ```lm2
  math\linear\cglm\ivec3_distance(input_a input_b)
  ```

  **Implementation in header:** [ivec3.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-601) · [LMX adapter: math.lm2:10772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10772)

  Source: [ivec3.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-592) · [LMX adapter: math.lm2:10772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10772) · [ivec3.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-601) · [LMX adapter: math.lm2:10772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10772)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7eb37bb20dba91d6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L10810)

  squared distance between two vectors

  **Result:** returns squared distance (distance * distance)

  **Call shape [`glm_ivec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L10810):**

  ```lm2
  math\linear\cglm\ivec3_distance2(input_a input_b)
  ```

  **Implementation in header:** [ivec3.h:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-584) · [LMX adapter: math.lm2:10790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10790)

  Source: [ivec3.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-575) · [LMX adapter: math.lm2:10790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10790) · [ivec3.h:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-584) · [LMX adapter: math.lm2:10790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10790)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bac5aaa0065f568f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_div`](../../docs/core_catalog/bindings/math.lm2#L10637)

  div vector with another component-wise division: d = a / b

  **Call shape [`glm_ivec3_div`](../../docs/core_catalog/bindings/math.lm2#L10637):**

  ```lm2
  math\linear\cglm\ivec3_div(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec3.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-265) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487)

  Source: [ivec3.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-256) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487) · [ivec3.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-265) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f73f04d06ab6ecd4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_divs`](../../docs/core_catalog/bindings/math.lm2#L14765)

  div vector with scalar: d = v / s

  **Call shape [`glm_ivec3_divs`](../../docs/core_catalog/bindings/math.lm2#L14765):**

  ```lm2
  math\linear\cglm\ivec3_divs(input_v input_s input_dest)
  ```

  **Implementation in header:** [ivec3.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-280) · [LMX adapter: math.lm2:14720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14720)

  Source: [ivec3.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-271) · [LMX adapter: math.lm2:14720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14720) · [ivec3.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-280) · [LMX adapter: math.lm2:14720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14720)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c529f2855e42b39f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_dot`](../../docs/core_catalog/bindings/math.lm2#L10818)

  ivec3 dot product

  **Result:** dot product

  **Call shape [`glm_ivec3_dot`](../../docs/core_catalog/bindings/math.lm2#L10818):**

  ```lm2
  math\linear\cglm\ivec3_dot(input_a input_b)
  ```

  **Implementation in header:** [ivec3.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-131) · [LMX adapter: math.lm2:10790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10790)

  Source: [ivec3.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-121) · [LMX adapter: math.lm2:10790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10790) · [ivec3.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-131) · [LMX adapter: math.lm2:10790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10790)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9aee21e673a1bc4b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Dot product](https://en.wikipedia.org/wiki/Dot_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_eq`](../../docs/core_catalog/bindings/math.lm2#L14572)

  check if vector is equal to value

  **Call shape [`glm_ivec3_eq`](../../docs/core_catalog/bindings/math.lm2#L14572):**

  ```lm2
  math\linear\cglm\ivec3_eq(input_v input_val)
  ```

  **Implementation in header:** [ivec3.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-625) · [LMX adapter: math.lm2:14564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14564)

  Source: [ivec3.h:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-617) · [LMX adapter: math.lm2:14564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14564) · [ivec3.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-625) · [LMX adapter: math.lm2:14564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14564)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d40785b278c850fe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L10768)

  check if vector is equal to another

  **Call shape [`glm_ivec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L10768):**

  ```lm2
  math\linear\cglm\ivec3_eqv(input_a input_b)
  ```

  **Implementation in header:** [ivec3.h:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-637) · [LMX adapter: math.lm2:10761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10761)

  Source: [ivec3.h:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-629) · [LMX adapter: math.lm2:10761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10761) · [ivec3.h:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-637) · [LMX adapter: math.lm2:10761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10761)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5c502d34ce941ebe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_fill`](../../docs/core_catalog/bindings/math.lm2#L14600)

  fill a vector with specified value

  **Call shape [`glm_ivec3_fill`](../../docs/core_catalog/bindings/math.lm2#L14600):**

  ```lm2
  math\linear\cglm\ivec3_fill(input_v input_val)
  ```

  **Implementation in header:** [ivec3.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-613) · [LMX adapter: math.lm2:14587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14587)

  Source: [ivec3.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-605) · [LMX adapter: math.lm2:14587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14587) · [ivec3.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-613) · [LMX adapter: math.lm2:14587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14587)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9eb187898786cb59).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L10645)

  add maximum of vector [a] and vector [b] to vector [dest]

  **Call shape [`glm_ivec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L10645):**

  ```lm2
  math\linear\cglm\ivec3_maxadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec3.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-416) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487)

  Source: [ivec3.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-405) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487) · [ivec3.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-416) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_860eb00e06469abf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L10653)

  subtract maximum of vector [a] and vector [b] from vector [dest]

  **Call shape [`glm_ivec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L10653):**

  ```lm2
  math\linear\cglm\ivec3_maxsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec3.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-552) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487)

  Source: [ivec3.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-541) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487) · [ivec3.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-552) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d211c917c0edf1a6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L10661)

  set each member of dest to greater of vector a and b

  **Call shape [`glm_ivec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L10661):**

  ```lm2
  math\linear\cglm\ivec3_maxv(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec3.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-652) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487)

  Source: [ivec3.h:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-643) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487) · [ivec3.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-652) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f246f51f20e7d322).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L10669)

  add minimum of vector [a] and vector [b] to vector [dest]

  **Call shape [`glm_ivec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L10669):**

  ```lm2
  math\linear\cglm\ivec3_minadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec3.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-433) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487)

  Source: [ivec3.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-422) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487) · [ivec3.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-433) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_332ed961106cfbf3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L10677)

  subtract minimum of vector [a] and vector [b] from vector [dest]

  **Call shape [`glm_ivec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L10677):**

  ```lm2
  math\linear\cglm\ivec3_minsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies -= operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec3.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-569) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487)

  Source: [ivec3.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-558) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487) · [ivec3.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-569) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7cb1115ae831ccd3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_minv`](../../docs/core_catalog/bindings/math.lm2#L10685)

  set each member of dest to lesser of vector a and b

  **Call shape [`glm_ivec3_minv`](../../docs/core_catalog/bindings/math.lm2#L10685):**

  ```lm2
  math\linear\cglm\ivec3_minv(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec3.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-667) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487)

  Source: [ivec3.h:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-658) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487) · [ivec3.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-667) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f0a081dd80f6fa85).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_mod`](../../docs/core_catalog/bindings/math.lm2#L10693)

  Element-wise modulo operation on ivec3 vectors: dest = a % b

  **Call shape [`glm_ivec3_mod`](../../docs/core_catalog/bindings/math.lm2#L10693):**

  ```lm2
  math\linear\cglm\ivec3_mod(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Performs element-wise modulo on each component of vectors `a` and `b`.

  </details>

  **Implementation in header:** [ivec3.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-297) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487)

  Source: [ivec3.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-286) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487) · [ivec3.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-297) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_00c347d3c173b10d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_mul`](../../docs/core_catalog/bindings/math.lm2#L10701)

  multiply vector [a] with vector [b] and store result in [dest]

  **Call shape [`glm_ivec3_mul`](../../docs/core_catalog/bindings/math.lm2#L10701):**

  ```lm2
  math\linear\cglm\ivec3_mul(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec3.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-235) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487)

  Source: [ivec3.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-226) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487) · [ivec3.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-235) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d20cff28cc384a9f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L10709)

  multiply vector [a] with vector [b] and add result to [dest]

  **Call shape [`glm_ivec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L10709):**

  ```lm2
  math\linear\cglm\ivec3_muladd(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec3.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-382) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487)

  Source: [ivec3.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-371) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487) · [ivec3.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-382) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fbef0625e02af51b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L14692)

  multiply vector [a] with scalar [s] and add result to [dest]

  **Call shape [`glm_ivec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L14692):**

  ```lm2
  math\linear\cglm\ivec3_muladds(input_a input_s input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec3.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-399) · [LMX adapter: math.lm2:14625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14625)

  Source: [ivec3.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-388) · [LMX adapter: math.lm2:14625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14625) · [ivec3.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-399) · [LMX adapter: math.lm2:14625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14625)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6aa7c2d128f861e0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L10717)

  multiply vector [a] and vector [b] and subtract the result from [dest]

  **Call shape [`glm_ivec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L10717):**

  ```lm2
  math\linear\cglm\ivec3_mulsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies -= operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec3.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-518) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487)

  Source: [ivec3.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-507) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487) · [ivec3.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-518) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_66075354957bb1b3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L14700)

  multiply vector [a] with scalar [s] and subtract the result from [dest]

  **Call shape [`glm_ivec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L14700):**

  ```lm2
  math\linear\cglm\ivec3_mulsubs(input_a input_s input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies -= operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec3.h:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-535) · [LMX adapter: math.lm2:14625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14625)

  Source: [ivec3.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-524) · [LMX adapter: math.lm2:14625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14625) · [ivec3.h:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-535) · [LMX adapter: math.lm2:14625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14625)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7eee04e2fcd7ba14).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_norm`](../../docs/core_catalog/bindings/math.lm2#L10865)

  euclidean norm (magnitude), also called L2 norm this will give magnitude of vector in euclidean space

  **Result:** norm

  **Call shape [`glm_ivec3_norm`](../../docs/core_catalog/bindings/math.lm2#L10865):**

  ```lm2
  math\linear\cglm\ivec3_norm(input_v)
  ```

  <a id="worked-capi_7b8a3b71460854ec"></a>
  **LMX example · `glm_ivec3_norm`**

  Compare the result of `ivec3_norm` with a reference value `expected` of the same type.

  ```lm2
  int: observed := math\linear\cglm\ivec3_norm(v), matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **Implementation in header:** [ivec3.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-162) · [LMX adapter: math.lm2:10848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10848)

  Source: [ivec3.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-152) · [LMX adapter: math.lm2:10848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10848) · [ivec3.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-162) · [LMX adapter: math.lm2:10848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10848)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7b8a3b71460854ec).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L10872)

  norm * norm (magnitude) of vec

  **Result:** norm * norm

  **Call shape [`glm_ivec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L10872):**

  ```lm2
  math\linear\cglm\ivec3_norm2(input_v)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  we can use this func instead of calling norm * norm, because it would call
  sqrtf function twice but with this func we can avoid func call, maybe this is
  not good name for this func

  </details>

  **Implementation in header:** [ivec3.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-148) · [LMX adapter: math.lm2:10848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10848)

  Source: [ivec3.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-135) · [LMX adapter: math.lm2:10848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10848) · [ivec3.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-148) · [LMX adapter: math.lm2:10848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10848)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f745c705d963c51f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_one`](../../docs/core_catalog/bindings/math.lm2#L10891)

  set all members of [v] to one

  **Call shape [`glm_ivec3_one`](../../docs/core_catalog/bindings/math.lm2#L10891):**

  ```lm2
  math\linear\cglm\ivec3_one(input_v)
  ```

  **Implementation in header:** [ivec3.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-117) · [LMX adapter: math.lm2:10876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10876)

  Source: [ivec3.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-110) · [LMX adapter: math.lm2:10876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10876) · [ivec3.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-117) · [LMX adapter: math.lm2:10876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10876)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8fe8a99a78a9d81b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_print`](../../docs/core_catalog/bindings/math.lm2#L14559)

  **Call shape [`glm_ivec3_print`](../../docs/core_catalog/bindings/math.lm2#L14559):**

  ```lm2
  math\linear\cglm\ivec3_print(input_vec input_ostream)
  ```

  **Implementation in header:** [io.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-309) · [LMX adapter: math.lm2:14553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14553)

  Source: [io.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-309) · [LMX adapter: math.lm2:14553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14553) · [io.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-309) · [LMX adapter: math.lm2:14553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14553)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ec03bd9128410dbc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_scale`](../../docs/core_catalog/bindings/math.lm2#L14773)

  multiply vector [a] with scalar s and store result in [dest]

  **Call shape [`glm_ivec3_scale`](../../docs/core_catalog/bindings/math.lm2#L14773):**

  ```lm2
  math\linear\cglm\ivec3_scale(input_v input_s input_dest)
  ```

  **Implementation in header:** [ivec3.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-250) · [LMX adapter: math.lm2:14720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14720)

  Source: [ivec3.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-241) · [LMX adapter: math.lm2:14720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14720) · [ivec3.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-250) · [LMX adapter: math.lm2:14720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14720)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fca18ee1ab7b7ae5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_sub`](../../docs/core_catalog/bindings/math.lm2#L10725)

  subtract vector [b] from vector [a] and store result in [dest]

  **Call shape [`glm_ivec3_sub`](../../docs/core_catalog/bindings/math.lm2#L10725):**

  ```lm2
  math\linear\cglm\ivec3_sub(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec3.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-205) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487)

  Source: [ivec3.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-196) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487) · [ivec3.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-205) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b7f00bd5431d8a9e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L10733)

  subtract vector [a] from vector [b] and add result to [dest]

  **Call shape [`glm_ivec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L10733):**

  ```lm2
  math\linear\cglm\ivec3_subadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec3.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-348) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487)

  Source: [ivec3.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-337) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487) · [ivec3.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-348) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_106465eb7602c8fd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_subadds`](../../docs/core_catalog/bindings/math.lm2#L14708)

  subtract scalar [s] from vector [a] and add result to [dest]

  **Call shape [`glm_ivec3_subadds`](../../docs/core_catalog/bindings/math.lm2#L14708):**

  ```lm2
  math\linear\cglm\ivec3_subadds(input_a input_s input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec3.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-365) · [LMX adapter: math.lm2:14625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14625)

  Source: [ivec3.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-354) · [LMX adapter: math.lm2:14625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14625) · [ivec3.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-365) · [LMX adapter: math.lm2:14625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14625)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4185b1021f83f22d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_subs`](../../docs/core_catalog/bindings/math.lm2#L14781)

  subtract scalar s from vector [v] and store result in [dest]

  **Call shape [`glm_ivec3_subs`](../../docs/core_catalog/bindings/math.lm2#L14781):**

  ```lm2
  math\linear\cglm\ivec3_subs(input_v input_s input_dest)
  ```

  **Implementation in header:** [ivec3.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-220) · [LMX adapter: math.lm2:14720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14720)

  Source: [ivec3.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-211) · [LMX adapter: math.lm2:14720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14720) · [ivec3.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-220) · [LMX adapter: math.lm2:14720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14720)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bb9c94bc047110a2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L10741)

  subtract vector [a] from vector [b] and subtract result from [dest]

  **Call shape [`glm_ivec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L10741):**

  ```lm2
  math\linear\cglm\ivec3_subsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies -= operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec3.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-450) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487)

  Source: [ivec3.h:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-439) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487) · [ivec3.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-450) · [LMX adapter: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10487)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_08e5ba41cfac1180).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_subsubs`](../../docs/core_catalog/bindings/math.lm2#L14716)

  subtract scalar [s] from vector [a] and subtract result from [dest]

  **Call shape [`glm_ivec3_subsubs`](../../docs/core_catalog/bindings/math.lm2#L14716):**

  ```lm2
  math\linear\cglm\ivec3_subsubs(input_a input_s input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies -= operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec3.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-467) · [LMX adapter: math.lm2:14625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14625)

  Source: [ivec3.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-456) · [LMX adapter: math.lm2:14625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14625) · [ivec3.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-467) · [LMX adapter: math.lm2:14625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14625)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_eac7c2f622ab7845).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_zero`](../../docs/core_catalog/bindings/math.lm2#L10897)

  set all members of [v] to zero

  **Call shape [`glm_ivec3_zero`](../../docs/core_catalog/bindings/math.lm2#L10897):**

  ```lm2
  math\linear\cglm\ivec3_zero(input_v)
  ```

  **Implementation in header:** [ivec3.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-106) · [LMX adapter: math.lm2:10876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10876)

  Source: [ivec3.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-99) · [LMX adapter: math.lm2:10876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10876) · [ivec3.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-106) · [LMX adapter: math.lm2:10876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10876)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a4d3428cc4044c8d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

<a id="family-iv4"></a>
### Four-component integer vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v` | Input vectors of 4 integer components (`ivec4`); array `clamp` modifies it in place, while `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |

- [`math\linear\ivec4`](../../docs/core_catalog/bindings/math.lm2#L14802)

  init ivec4 using ivec3

  **Call shape [`glm_ivec4`](../../docs/core_catalog/bindings/math.lm2#L14802):**

  ```lm2
  math\linear\cglm\ivec4(input_v3 input_last input_dest)
  ```

  **Implementation in header:** [ivec4.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-71) · [LMX adapter: math.lm2:14786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14786)

  Source: [ivec4.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-62) · [LMX adapter: math.lm2:14786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14786) · [ivec4.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-71) · [LMX adapter: math.lm2:14786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14786)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_acea7d827a5919b5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_abs`](../../docs/core_catalog/bindings/math.lm2#L11397)

  absolute value of v

  **Call shape [`glm_ivec4_abs`](../../docs/core_catalog/bindings/math.lm2#L11397):**

  ```lm2
  math\linear\cglm\ivec4_abs(input_v input_dest)
  ```

  **Implementation in header:** [ivec4.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-601) · [LMX adapter: math.lm2:11385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11385)

  Source: [ivec4.h:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-593) · [LMX adapter: math.lm2:11385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11385) · [ivec4.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-601) · [LMX adapter: math.lm2:11385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11385)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1843fa4e4c99c36c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_add`](../../docs/core_catalog/bindings/math.lm2#L11217)

  add vector [a] to vector [b] and store result in [dest]

  **Call shape [`glm_ivec4_add`](../../docs/core_catalog/bindings/math.lm2#L11217):**

  ```lm2
  math\linear\cglm\ivec4_add(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec4.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-124) · [LMX adapter: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11105)

  Source: [ivec4.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-115) · [LMX adapter: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11105) · [ivec4.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-124) · [LMX adapter: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11105)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e61a104db4653919).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L11225)

  add vector [a] with vector [b] and add result to vector [dest]

  **Call shape [`glm_ivec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L11225):**

  ```lm2
  math\linear\cglm\ivec4_addadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec4.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-222) · [LMX adapter: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11105)

  Source: [ivec4.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-211) · [LMX adapter: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11105) · [ivec4.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-222) · [LMX adapter: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11105)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_204d733b80ed920b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_addadds`](../../docs/core_catalog/bindings/math.lm2#L15068)

  add scalar [s] onto vector [a] and add result to vector [dest]

  **Call shape [`glm_ivec4_addadds`](../../docs/core_catalog/bindings/math.lm2#L15068):**

  ```lm2
  math\linear\cglm\ivec4_addadds(input_a input_s input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec4.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-240) · [LMX adapter: math.lm2:15017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15017)

  Source: [ivec4.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-229) · [LMX adapter: math.lm2:15017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15017) · [ivec4.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-240) · [LMX adapter: math.lm2:15017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15017)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f54b61fb1f3cc85c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_adds`](../../docs/core_catalog/bindings/math.lm2#L15142)

  add scalar s to vector [v] and store result in [dest]

  **Call shape [`glm_ivec4_adds`](../../docs/core_catalog/bindings/math.lm2#L15142):**

  ```lm2
  math\linear\cglm\ivec4_adds(input_v input_s input_dest)
  ```

  **Implementation in header:** [ivec4.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-140) · [LMX adapter: math.lm2:15112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15112)

  Source: [ivec4.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-131) · [LMX adapter: math.lm2:15112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15112) · [ivec4.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-140) · [LMX adapter: math.lm2:15112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15112)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7a6fd84797a4533f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L11233)

  add vector [a] to vector [b] and subtract the result from [dest]

  **Call shape [`glm_ivec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L11233):**

  ```lm2
  math\linear\cglm\ivec4_addsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies -= operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec4.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-402) · [LMX adapter: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11105)

  Source: [ivec4.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-391) · [LMX adapter: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11105) · [ivec4.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-402) · [LMX adapter: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11105)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a8133f8d9db25652).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_addsubs`](../../docs/core_catalog/bindings/math.lm2#L15076)

  add scalar [s] to vector [a] and subtract the result from [dest]

  **Call shape [`glm_ivec4_addsubs`](../../docs/core_catalog/bindings/math.lm2#L15076):**

  ```lm2
  math\linear\cglm\ivec4_addsubs(input_a input_s input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies -= operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec4.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-420) · [LMX adapter: math.lm2:15017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15017)

  Source: [ivec4.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-409) · [LMX adapter: math.lm2:15017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15017) · [ivec4.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-420) · [LMX adapter: math.lm2:15017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15017)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_00c35b36a9b49c3c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L15012)

  clamp each member of [v] between minVal and maxVal (inclusive)

  **Call shape [`glm_ivec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L15012):**

  ```lm2
  math\linear\cglm\ivec4_clamp(input_v input_minVal input_maxVal)
  ```

  **Implementation in header:** [ivec4.h:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-571) · [LMX adapter: math.lm2:14997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14997)

  Source: [ivec4.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-562) · [LMX adapter: math.lm2:14997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14997) · [ivec4.h:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-571) · [LMX adapter: math.lm2:14997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14997)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ebc145abeb5fe912).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_copy`](../../docs/core_catalog/bindings/math.lm2#L11345)

  copy all members of [a] to [dest]

  **Call shape [`glm_ivec4_copy`](../../docs/core_catalog/bindings/math.lm2#L11345):**

  ```lm2
  math\linear\cglm\ivec4_copy(input_a input_dest)
  ```

  **Implementation in header:** [ivec4.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-86) · [LMX adapter: math.lm2:11333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11333)

  Source: [ivec4.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-78) · [LMX adapter: math.lm2:11333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11333) · [ivec4.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-86) · [LMX adapter: math.lm2:11333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11333)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7eaea3117288b2f5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_distance`](../../docs/core_catalog/bindings/math.lm2#L11363)

  distance between two vectors

  **Result:** returns distance

  **Call shape [`glm_ivec4_distance`](../../docs/core_catalog/bindings/math.lm2#L11363):**

  ```lm2
  math\linear\cglm\ivec4_distance(input_a input_b)
  ```

  <a id="worked-capi_f9eb8dcdc35706b4"></a>
  **LMX example · `glm_ivec4_distance`**

  Measure how far the result of `ivec4_distance` lies from `reference`.

  ```lm2
  float:
      observed := math\linear\cglm\ivec4_distance(a b)
      difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **Implementation in header:** [ivec4.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-526) · [LMX adapter: math.lm2:11349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11349)

  Source: [ivec4.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-517) · [LMX adapter: math.lm2:11349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11349) · [ivec4.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-526) · [LMX adapter: math.lm2:11349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11349)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f9eb8dcdc35706b4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L11381)

  squared distance between two vectors

  **Result:** returns squared distance (distance * distance)

  **Call shape [`glm_ivec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L11381):**

  ```lm2
  math\linear\cglm\ivec4_distance2(input_a input_b)
  ```

  **Implementation in header:** [ivec4.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-508) · [LMX adapter: math.lm2:11367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11367)

  Source: [ivec4.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-499) · [LMX adapter: math.lm2:11367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11367) · [ivec4.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-508) · [LMX adapter: math.lm2:11367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11367)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c1aa4ddfee64e75d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L11241)

  add maximum of vector [a] and vector [b] to vector [dest]

  **Call shape [`glm_ivec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L11241):**

  ```lm2
  math\linear\cglm\ivec4_maxadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec4.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-330) · [LMX adapter: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11105)

  Source: [ivec4.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-319) · [LMX adapter: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11105) · [ivec4.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-330) · [LMX adapter: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11105)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a8a561c1e0ba023a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L11249)

  subtract maximum of vector [a] and vector [b] from vector [dest]

  **Call shape [`glm_ivec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L11249):**

  ```lm2
  math\linear\cglm\ivec4_maxsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec4.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-474) · [LMX adapter: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11105)

  Source: [ivec4.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-463) · [LMX adapter: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11105) · [ivec4.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-474) · [LMX adapter: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11105)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_26b1855cece213b5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L11257)

  set each member of dest to greater of vector a and b

  **Call shape [`glm_ivec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L11257):**

  ```lm2
  math\linear\cglm\ivec4_maxv(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec4.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-539) · [LMX adapter: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11105)

  Source: [ivec4.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-530) · [LMX adapter: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11105) · [ivec4.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-539) · [LMX adapter: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11105)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9f180399108fcb79).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L11265)

  add minimum of vector [a] and vector [b] to vector [dest]

  **Call shape [`glm_ivec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L11265):**

  ```lm2
  math\linear\cglm\ivec4_minadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec4.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-348) · [LMX adapter: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11105)

  Source: [ivec4.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-337) · [LMX adapter: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11105) · [ivec4.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-348) · [LMX adapter: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11105)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fb36bdee07c4d64d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L11273)

  subtract minimum of vector [a] and vector [b] from vector [dest]

  **Call shape [`glm_ivec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L11273):**

  ```lm2
  math\linear\cglm\ivec4_minsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies -= operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec4.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-492) · [LMX adapter: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11105)

  Source: [ivec4.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-481) · [LMX adapter: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11105) · [ivec4.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-492) · [LMX adapter: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11105)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_04bd76197bea806a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_minv`](../../docs/core_catalog/bindings/math.lm2#L11281)

  set each member of dest to lesser of vector a and b

  **Call shape [`glm_ivec4_minv`](../../docs/core_catalog/bindings/math.lm2#L11281):**

  ```lm2
  math\linear\cglm\ivec4_minv(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec4.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-555) · [LMX adapter: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11105)

  Source: [ivec4.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-546) · [LMX adapter: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11105) · [ivec4.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-555) · [LMX adapter: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11105)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ef1835e47bef66ff).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_mul`](../../docs/core_catalog/bindings/math.lm2#L11289)

  multiply vector [a] with vector [b] and store result in [dest]

  **Call shape [`glm_ivec4_mul`](../../docs/core_catalog/bindings/math.lm2#L11289):**

  ```lm2
  math\linear\cglm\ivec4_mul(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec4.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-188) · [LMX adapter: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11105)

  Source: [ivec4.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-179) · [LMX adapter: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11105) · [ivec4.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-188) · [LMX adapter: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11105)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_162d608a37e454f5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L11297)

  multiply vector [a] with vector [b] and add result to [dest]

  **Call shape [`glm_ivec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L11297):**

  ```lm2
  math\linear\cglm\ivec4_muladd(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec4.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-294) · [LMX adapter: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11105)

  Source: [ivec4.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-283) · [LMX adapter: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11105) · [ivec4.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-294) · [LMX adapter: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11105)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c8ebc65d21e1f5fd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L15084)

  multiply vector [a] with scalar [s] and add result to [dest]

  **Call shape [`glm_ivec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L15084):**

  ```lm2
  math\linear\cglm\ivec4_muladds(input_a input_s input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec4.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-312) · [LMX adapter: math.lm2:15017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15017)

  Source: [ivec4.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-301) · [LMX adapter: math.lm2:15017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15017) · [ivec4.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-312) · [LMX adapter: math.lm2:15017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15017)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d5d61f0b0a391dfe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L11305)

  multiply vector [a] and vector [b] and subtract the result from [dest]

  **Call shape [`glm_ivec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L11305):**

  ```lm2
  math\linear\cglm\ivec4_mulsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies -= operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec4.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-438) · [LMX adapter: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11105)

  Source: [ivec4.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-427) · [LMX adapter: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11105) · [ivec4.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-438) · [LMX adapter: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11105)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c8e0688d1ee8dfa1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L15092)

  multiply vector [a] with scalar [s] and subtract the result from [dest]

  **Call shape [`glm_ivec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L15092):**

  ```lm2
  math\linear\cglm\ivec4_mulsubs(input_a input_s input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies -= operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec4.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-456) · [LMX adapter: math.lm2:15017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15017)

  Source: [ivec4.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-445) · [LMX adapter: math.lm2:15017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15017) · [ivec4.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-456) · [LMX adapter: math.lm2:15017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15017)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f5155b973083b486).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_one`](../../docs/core_catalog/bindings/math.lm2#L11416)

  set all members of [v] to one

  **Call shape [`glm_ivec4_one`](../../docs/core_catalog/bindings/math.lm2#L11416):**

  ```lm2
  math\linear\cglm\ivec4_one(input_v)
  ```

  **Implementation in header:** [ivec4.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-111) · [LMX adapter: math.lm2:11401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11401)

  Source: [ivec4.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-104) · [LMX adapter: math.lm2:11401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11401) · [ivec4.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-111) · [LMX adapter: math.lm2:11401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11401)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_466cd8b3ee34ba2e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_print`](../../docs/core_catalog/bindings/math.lm2#L14992)

  **Call shape [`glm_ivec4_print`](../../docs/core_catalog/bindings/math.lm2#L14992):**

  ```lm2
  math\linear\cglm\ivec4_print(input_vec input_ostream)
  ```

  **Implementation in header:** [io.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-269) · [LMX adapter: math.lm2:14986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14986)

  Source: [io.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-269) · [LMX adapter: math.lm2:14986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14986) · [io.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-269) · [LMX adapter: math.lm2:14986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14986)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4a96c8a9760d93d8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_scale`](../../docs/core_catalog/bindings/math.lm2#L15150)

  multiply vector [a] with scalar s and store result in [dest]

  **Call shape [`glm_ivec4_scale`](../../docs/core_catalog/bindings/math.lm2#L15150):**

  ```lm2
  math\linear\cglm\ivec4_scale(input_v input_s input_dest)
  ```

  **Implementation in header:** [ivec4.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-204) · [LMX adapter: math.lm2:15112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15112)

  Source: [ivec4.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-195) · [LMX adapter: math.lm2:15112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15112) · [ivec4.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-204) · [LMX adapter: math.lm2:15112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15112)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_95befbe790832486).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_sub`](../../docs/core_catalog/bindings/math.lm2#L11313)

  subtract vector [b] from vector [a] and store result in [dest]

  **Call shape [`glm_ivec4_sub`](../../docs/core_catalog/bindings/math.lm2#L11313):**

  ```lm2
  math\linear\cglm\ivec4_sub(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec4.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-156) · [LMX adapter: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11105)

  Source: [ivec4.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-147) · [LMX adapter: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11105) · [ivec4.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-156) · [LMX adapter: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11105)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_785299f87000ce49).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L11321)

  subtract vector [a] from vector [b] and add result to [dest]

  **Call shape [`glm_ivec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L11321):**

  ```lm2
  math\linear\cglm\ivec4_subadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec4.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-258) · [LMX adapter: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11105)

  Source: [ivec4.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-247) · [LMX adapter: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11105) · [ivec4.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-258) · [LMX adapter: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11105)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3f5e88a88975a92b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_subadds`](../../docs/core_catalog/bindings/math.lm2#L15100)

  subtract scalar [s] from vector [a] and add result to [dest]

  **Call shape [`glm_ivec4_subadds`](../../docs/core_catalog/bindings/math.lm2#L15100):**

  ```lm2
  math\linear\cglm\ivec4_subadds(input_a input_s input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec4.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-276) · [LMX adapter: math.lm2:15017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15017)

  Source: [ivec4.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-265) · [LMX adapter: math.lm2:15017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15017) · [ivec4.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-276) · [LMX adapter: math.lm2:15017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15017)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a78eb4016c1ed281).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_subs`](../../docs/core_catalog/bindings/math.lm2#L15158)

  subtract scalar s from vector [v] and store result in [dest]

  **Call shape [`glm_ivec4_subs`](../../docs/core_catalog/bindings/math.lm2#L15158):**

  ```lm2
  math\linear\cglm\ivec4_subs(input_v input_s input_dest)
  ```

  **Implementation in header:** [ivec4.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-172) · [LMX adapter: math.lm2:15112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15112)

  Source: [ivec4.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-163) · [LMX adapter: math.lm2:15112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15112) · [ivec4.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-172) · [LMX adapter: math.lm2:15112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15112)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ac4ac7194066c5c6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L11329)

  subtract vector [a] from vector [b] and subtract result from [dest]

  **Call shape [`glm_ivec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L11329):**

  ```lm2
  math\linear\cglm\ivec4_subsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies -= operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec4.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-366) · [LMX adapter: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11105)

  Source: [ivec4.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-355) · [LMX adapter: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11105) · [ivec4.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-366) · [LMX adapter: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11105)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e5b37a2cceaa4fd3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_subsubs`](../../docs/core_catalog/bindings/math.lm2#L15108)

  subtract scalar [s] from vector [a] and subtract result from [dest]

  **Call shape [`glm_ivec4_subsubs`](../../docs/core_catalog/bindings/math.lm2#L15108):**

  ```lm2
  math\linear\cglm\ivec4_subsubs(input_a input_s input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  applies -= operator so dest must be initialized

  </details>

  **Implementation in header:** [ivec4.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-384) · [LMX adapter: math.lm2:15017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15017)

  Source: [ivec4.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-373) · [LMX adapter: math.lm2:15017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15017) · [ivec4.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-384) · [LMX adapter: math.lm2:15017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15017)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4f81d0fea0116127).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_zero`](../../docs/core_catalog/bindings/math.lm2#L11422)

  set all members of [v] to zero

  **Call shape [`glm_ivec4_zero`](../../docs/core_catalog/bindings/math.lm2#L11422):**

  ```lm2
  math\linear\cglm\ivec4_zero(input_v)
  ```

  **Implementation in header:** [ivec4.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-100) · [LMX adapter: math.lm2:11401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11401)

  Source: [ivec4.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-93) · [LMX adapter: math.lm2:11401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11401) · [ivec4.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-100) · [LMX adapter: math.lm2:11401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11401)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4c297658d3c2f921).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

<a id="family-v2"></a>
### Two-component vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v`, `src` | Input 2-component vectors (`vec2`). Array forms of `normalize` and `clamp` modify the vector in place; `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val`, `minval`, `maxval` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |
| `from`, `to`, `t`, `edge` | Interpolation endpoints and parameter `t`; `edge`, `edge0`, `edge1` specify `step`/`smoothstep` thresholds. |
| `n`, `eta`, `angle` | For reflection, `n` is the normal; for refraction, `eta` is the refractive-index ratio. `angle` is in radians and `axis` specifies the rotation axis. |
| `mask` | `pack`/`unpack` converts `len` vectors between array and structure representations into `dst`; `mask` selects components for `swizzle`. |

- [`math\linear\perlin_vec2`](../../docs/core_catalog/bindings/math.lm2#L24667)

  Classic perlin noise

  **Result:** perlin noise value

  **Call shape [`glm_perlin_vec2`](../../docs/core_catalog/bindings/math.lm2#L24667):**

  ```lm2
  math\linear\cglm\perlin_vec2(input_point)
  ```

  **Implementation in header:** [noise.h:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fnoise.h&lang=en#line-635) · [LMX adapter: math.lm2:24655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24655)

  Source: [noise.h:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fnoise.h&lang=en#line-627) · [LMX adapter: math.lm2:24655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24655) · [noise.h:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fnoise.h&lang=en#line-635) · [LMX adapter: math.lm2:24655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24655)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7ff83dca358632db).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2`](../../docs/core_catalog/bindings/math.lm2#L13934)

  init vec2 using another vector

  **Call shape [`glm_vec2`](../../docs/core_catalog/bindings/math.lm2#L13934):**

  ```lm2
  math\linear\cglm\vec2(input_v input_dest)
  ```

  **Implementation in header:** [vec2.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-86) · [LMX adapter: math.lm2:13921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13921)

  Source: [vec2.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-78) · [LMX adapter: math.lm2:13921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13921) · [vec2.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-86) · [LMX adapter: math.lm2:13921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13921)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2b0d827d90cb424d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_abs`](../../docs/core_catalog/bindings/math.lm2#L24707)

  absolute value of v

  **Call shape [`glm_vec2_abs`](../../docs/core_catalog/bindings/math.lm2#L24707):**

  ```lm2
  math\linear\cglm\vec2_abs(input_v input_dest)
  ```

  **Implementation in header:** [vec2-ext.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-203) · [LMX adapter: math.lm2:24671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24671)

  Source: [vec2-ext.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-195) · [LMX adapter: math.lm2:24671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24671) · [vec2-ext.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-203) · [LMX adapter: math.lm2:24671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24671)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4ea4abd893f7b841).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_add`](../../docs/core_catalog/bindings/math.lm2#L24356)

  add a vector to b vector store result in dest

  **Call shape [`glm_vec2_add`](../../docs/core_catalog/bindings/math.lm2#L24356):**

  ```lm2
  math\linear\cglm\vec2_add(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec2.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-196) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216)

  Source: [vec2.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-187) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216) · [vec2.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-196) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_796cab86fbac86c2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L24364)

  add two vectors and add result to sum

  **Call shape [`glm_vec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L24364):**

  ```lm2
  math\linear\cglm\vec2_addadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [vec2.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-331) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216)

  Source: [vec2.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-320) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216) · [vec2.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-331) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_21e3e73f734f7c1f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_adds`](../../docs/core_catalog/bindings/math.lm2#L19629)

  add scalar to v vector store result in dest (d = v + s)

  **Call shape [`glm_vec2_adds`](../../docs/core_catalog/bindings/math.lm2#L19629):**

  ```lm2
  math\linear\cglm\vec2_adds(input_v input_s input_dest)
  ```

  **Implementation in header:** [vec2.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-210) · [LMX adapter: math.lm2:19578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19578)

  Source: [vec2.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-201) · [LMX adapter: math.lm2:19578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19578) · [vec2.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-210) · [LMX adapter: math.lm2:19578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19578)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1fff91b822e3e2ba).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L24372)

  add two vectors and sub result to dest

  **Call shape [`glm_vec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L24372):**

  ```lm2
  math\linear\cglm\vec2_addsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it applies -= operator so dest must be initialized

  </details>

  **Implementation in header:** [vec2.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-443) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216)

  Source: [vec2.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-432) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216) · [vec2.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-443) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_685945d35b2db017).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_center`](../../docs/core_catalog/bindings/math.lm2#L24380)

  find center point of two vector

  **Call shape [`glm_vec2_center`](../../docs/core_catalog/bindings/math.lm2#L24380):**

  ```lm2
  math\linear\cglm\vec2_center(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec2.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-612) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216)

  Source: [vec2.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-603) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216) · [vec2.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-612) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0950b036650b417a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L19498)

  clamp vector's individual members between min and max values

  **Call shape [`glm_vec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L19498):**

  ```lm2
  math\linear\cglm\vec2_clamp(input_v input_minval input_maxval)
  ```

  **Implementation in header:** [vec2.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-680) · [LMX adapter: math.lm2:19483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19483)

  Source: [vec2.h:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-671) · [LMX adapter: math.lm2:19483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19483) · [vec2.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-680) · [LMX adapter: math.lm2:19483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19483)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7758e515a6a6037d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_complex_conjugate`](../../docs/core_catalog/bindings/math.lm2#L24522)

  treat the vector as a complex number and conjugate it as such.

  **Call shape [`glm_vec2_complex_conjugate`](../../docs/core_catalog/bindings/math.lm2#L24522):**

  ```lm2
  math\linear\cglm\vec2_complex_conjugate(input_a input_dest)
  ```

  **Implementation in header:** [vec2-ext.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-334) · [LMX adapter: math.lm2:24504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24504)

  Source: [vec2-ext.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-326) · [LMX adapter: math.lm2:24504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24504) · [vec2-ext.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-334) · [LMX adapter: math.lm2:24504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24504)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_12853873f2170d65).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_complex_div`](../../docs/core_catalog/bindings/math.lm2#L24388)

  treat vectors as complex numbers and divide them as such.

  **Call shape [`glm_vec2_complex_div`](../../docs/core_catalog/bindings/math.lm2#L24388):**

  ```lm2
  math\linear\cglm\vec2_complex_div(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec2-ext.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-317) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216)

  Source: [vec2-ext.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-308) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216) · [vec2-ext.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-317) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d5255d73b5d73275).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_complex_mul`](../../docs/core_catalog/bindings/math.lm2#L24396)

  treat vectors as complex numbers and multiply them as such.

  **Call shape [`glm_vec2_complex_mul`](../../docs/core_catalog/bindings/math.lm2#L24396):**

  ```lm2
  math\linear\cglm\vec2_complex_mul(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec2-ext.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-270) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216)

  Source: [vec2-ext.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-261) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216) · [vec2-ext.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-270) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f53a728f7cefdad9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_copy`](../../docs/core_catalog/bindings/math.lm2#L24529)

  copy all members of [a] to [dest]

  **Call shape [`glm_vec2_copy`](../../docs/core_catalog/bindings/math.lm2#L24529):**

  ```lm2
  math\linear\cglm\vec2_copy(input_a input_dest)
  ```

  **Implementation in header:** [vec2.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-99) · [LMX adapter: math.lm2:24504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24504)

  Source: [vec2.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-91) · [LMX adapter: math.lm2:24504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24504) · [vec2.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-99) · [LMX adapter: math.lm2:24504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24504)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8671ddb867a3ec15).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_cross`](../../docs/core_catalog/bindings/math.lm2#L24583)

  vec2 cross product

  **Result:** Z component of cross product

  **Call shape [`glm_vec2_cross`](../../docs/core_catalog/bindings/math.lm2#L24583):**

  ```lm2
  math\linear\cglm\vec2_cross(input_a input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  REF: http://allenchou.net/2013/07/cross-product-of-2d-vectors/

  </details>

  **Implementation in header:** [vec2.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-152) · [LMX adapter: math.lm2:24551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24551)

  Source: [vec2.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-140) · [LMX adapter: math.lm2:24551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24551) · [vec2.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-152) · [LMX adapter: math.lm2:24551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24551)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fc6d5709c28170d6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cross product](https://en.wikipedia.org/wiki/Cross_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_distance`](../../docs/core_catalog/bindings/math.lm2#L24591)

  distance between two vectors

  **Result:** returns distance

  **Call shape [`glm_vec2_distance`](../../docs/core_catalog/bindings/math.lm2#L24591):**

  ```lm2
  math\linear\cglm\vec2_distance(input_a input_b)
  ```

  **Implementation in header:** [vec2.h:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-639) · [LMX adapter: math.lm2:24551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24551)

  Source: [vec2.h:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-630) · [LMX adapter: math.lm2:24551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24551) · [vec2.h:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-639) · [LMX adapter: math.lm2:24551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24551)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f1604a7f1ca46639).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L24599)

  squared distance between two vectors

  **Result:** returns squared distance (distance * distance)

  **Call shape [`glm_vec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L24599):**

  ```lm2
  math\linear\cglm\vec2_distance2(input_a input_b)
  ```

  **Implementation in header:** [vec2.h:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-626) · [LMX adapter: math.lm2:24551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24551)

  Source: [vec2.h:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-617) · [LMX adapter: math.lm2:24551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24551) · [vec2.h:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-626) · [LMX adapter: math.lm2:24551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24551)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_53016d5fc778222b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_div`](../../docs/core_catalog/bindings/math.lm2#L24404)

  div vector with another component-wise division: d = a / b

  **Call shape [`glm_vec2_div`](../../docs/core_catalog/bindings/math.lm2#L24404):**

  ```lm2
  math\linear\cglm\vec2_div(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec2.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-301) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216)

  Source: [vec2.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-292) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216) · [vec2.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-301) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_15a14a82ac437470).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_divs`](../../docs/core_catalog/bindings/math.lm2#L19637)

  div vector with scalar: d = v / s

  **Call shape [`glm_vec2_divs`](../../docs/core_catalog/bindings/math.lm2#L19637):**

  ```lm2
  math\linear\cglm\vec2_divs(input_v input_s input_dest)
  ```

  **Implementation in header:** [vec2.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-315) · [LMX adapter: math.lm2:19578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19578)

  Source: [vec2.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-306) · [LMX adapter: math.lm2:19578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19578) · [vec2.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-315) · [LMX adapter: math.lm2:19578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19578)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d5c61563e829bccc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_dot`](../../docs/core_catalog/bindings/math.lm2#L24607)

  vec2 dot product

  **Result:** dot product

  **Call shape [`glm_vec2_dot`](../../docs/core_catalog/bindings/math.lm2#L24607):**

  ```lm2
  math\linear\cglm\vec2_dot(input_a input_b)
  ```

  **Implementation in header:** [vec2.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-136) · [LMX adapter: math.lm2:24551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24551)

  Source: [vec2.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-126) · [LMX adapter: math.lm2:24551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24551) · [vec2.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-136) · [LMX adapter: math.lm2:24551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24551)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a032ce975e6f5efc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Dot product](https://en.wikipedia.org/wiki/Dot_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_eq`](../../docs/core_catalog/bindings/math.lm2#L19443)

  check if vector is equal to value (without epsilon)

  **Call shape [`glm_vec2_eq`](../../docs/core_catalog/bindings/math.lm2#L19443):**

  ```lm2
  math\linear\cglm\vec2_eq(input_v input_val)
  ```

  **Implementation in header:** [vec2-ext.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-60) · [LMX adapter: math.lm2:19435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19435)

  Source: [vec2-ext.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-52) · [LMX adapter: math.lm2:19435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19435) · [vec2-ext.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-60) · [LMX adapter: math.lm2:19435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19435)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d0b5eb473aae4e54).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_eq_all`](../../docs/core_catalog/bindings/math.lm2#L24777)

  check if vector members are equal (without epsilon)

  **Call shape [`glm_vec2_eq_all`](../../docs/core_catalog/bindings/math.lm2#L24777):**

  ```lm2
  math\linear\cglm\vec2_eq_all(input_v)
  ```

  **Implementation in header:** [vec2-ext.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-84) · [LMX adapter: math.lm2:24771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24771)

  Source: [vec2-ext.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-77) · [LMX adapter: math.lm2:24771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24771) · [vec2-ext.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-84) · [LMX adapter: math.lm2:24771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24771)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4a8b644b757722fd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L19450)

  check if vector is equal to value (with epsilon)

  **Call shape [`glm_vec2_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L19450):**

  ```lm2
  math\linear\cglm\vec2_eq_eps(input_v input_val)
  ```

  **Implementation in header:** [vec2-ext.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-72) · [LMX adapter: math.lm2:19435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19435)

  Source: [vec2-ext.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-64) · [LMX adapter: math.lm2:19435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19435) · [vec2-ext.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-72) · [LMX adapter: math.lm2:19435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19435)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ebde96948e034196).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L24540)

  check if vector is equal to another (without epsilon)

  **Call shape [`glm_vec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L24540):**

  ```lm2
  math\linear\cglm\vec2_eqv(input_a input_b)
  ```

  **Implementation in header:** [vec2-ext.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-96) · [LMX adapter: math.lm2:24533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24533)

  Source: [vec2-ext.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-88) · [LMX adapter: math.lm2:24533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24533) · [vec2-ext.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-96) · [LMX adapter: math.lm2:24533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24533)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8cb20ee498a54e33).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L24547)

  check if vector is equal to another (with epsilon)

  **Call shape [`glm_vec2_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L24547):**

  ```lm2
  math\linear\cglm\vec2_eqv_eps(input_a input_b)
  ```

  **Implementation in header:** [vec2-ext.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-108) · [LMX adapter: math.lm2:24533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24533)

  Source: [vec2-ext.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-100) · [LMX adapter: math.lm2:24533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24533) · [vec2-ext.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-108) · [LMX adapter: math.lm2:24533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24533)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_54df2cc3030fc1ed).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_fill`](../../docs/core_catalog/bindings/math.lm2#L19478)

  fill a vector with specified value

  **Call shape [`glm_vec2_fill`](../../docs/core_catalog/bindings/math.lm2#L19478):**

  ```lm2
  math\linear\cglm\vec2_fill(input_v input_val)
  ```

  **Implementation in header:** [vec2-ext.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-48) · [LMX adapter: math.lm2:19465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19465)

  Source: [vec2-ext.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-40) · [LMX adapter: math.lm2:19465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19465) · [vec2-ext.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-48) · [LMX adapter: math.lm2:19465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19465)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cc7a1b06c74b6230).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_floor`](../../docs/core_catalog/bindings/math.lm2#L24714)

  floor of each vector item

  **Call shape [`glm_vec2_floor`](../../docs/core_catalog/bindings/math.lm2#L24714):**

  ```lm2
  math\linear\cglm\vec2_floor(input_v input_dest)
  ```

  **Implementation in header:** [vec2-ext.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-229) · [LMX adapter: math.lm2:24671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24671)

  Source: [vec2-ext.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-221) · [LMX adapter: math.lm2:24671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24671) · [vec2-ext.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-229) · [LMX adapter: math.lm2:24671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24671)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7e77f12a9bac9634).

  **Further reading:** [DevDocs: floor (related C operation)](https://devdocs.io/c/numeric/math/floor) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_fract`](../../docs/core_catalog/bindings/math.lm2#L24721)

  fractional part of each vector item

  **Call shape [`glm_vec2_fract`](../../docs/core_catalog/bindings/math.lm2#L24721):**

  ```lm2
  math\linear\cglm\vec2_fract(input_v input_dest)
  ```

  **Implementation in header:** [vec2-ext.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-216) · [LMX adapter: math.lm2:24671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24671)

  Source: [vec2-ext.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-208) · [LMX adapter: math.lm2:24671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24671) · [vec2-ext.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-216) · [LMX adapter: math.lm2:24671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24671)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b346081db6c84ab9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_isinf`](../../docs/core_catalog/bindings/math.lm2#L24783)

  check if one of items is INFINITY you should only use this in DEBUG mode or very critical asserts

  **Call shape [`glm_vec2_isinf`](../../docs/core_catalog/bindings/math.lm2#L24783):**

  ```lm2
  math\linear\cglm\vec2_isinf(input_v)
  ```

  **Implementation in header:** [vec2-ext.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-160) · [LMX adapter: math.lm2:24771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24771)

  Source: [vec2-ext.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-152) · [LMX adapter: math.lm2:24771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24771) · [vec2-ext.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-160) · [LMX adapter: math.lm2:24771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24771)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a512f00c6e19c426).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_isnan`](../../docs/core_catalog/bindings/math.lm2#L24789)

  check if one of items is NaN (not a number) you should only use this in DEBUG mode or very critical asserts

  **Call shape [`glm_vec2_isnan`](../../docs/core_catalog/bindings/math.lm2#L24789):**

  ```lm2
  math\linear\cglm\vec2_isnan(input_v)
  ```

  **Implementation in header:** [vec2-ext.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-143) · [LMX adapter: math.lm2:24771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24771)

  Source: [vec2-ext.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-135) · [LMX adapter: math.lm2:24771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24771) · [vec2-ext.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-143) · [LMX adapter: math.lm2:24771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24771)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5a258933b957af22).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_isvalid`](../../docs/core_catalog/bindings/math.lm2#L24795)

  check if all items are valid number you should only use this in DEBUG mode or very critical asserts

  **Call shape [`glm_vec2_isvalid`](../../docs/core_catalog/bindings/math.lm2#L24795):**

  ```lm2
  math\linear\cglm\vec2_isvalid(input_v)
  ```

  **Implementation in header:** [vec2-ext.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-177) · [LMX adapter: math.lm2:24771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24771)

  Source: [vec2-ext.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-169) · [LMX adapter: math.lm2:24771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24771) · [vec2-ext.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-177) · [LMX adapter: math.lm2:24771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24771)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e16742566e886bee).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_lerp`](../../docs/core_catalog/bindings/math.lm2#L19736)

  linear interpolation between two vector

  **Call shape [`glm_vec2_lerp`](../../docs/core_catalog/bindings/math.lm2#L19736):**

  ```lm2
  math\linear\cglm\vec2_lerp(input_from input_to input_t input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  formula:  from + s * (to - from)

  </details>

  **Implementation in header:** [vec2.h:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-715) · [LMX adapter: math.lm2:19718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19718)

  Source: [vec2.h:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-703) · [LMX adapter: math.lm2:19718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19718) · [vec2.h:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-715) · [LMX adapter: math.lm2:19718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19718)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f9111b7408eb4e42).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_make`](../../docs/core_catalog/bindings/math.lm2#L12980)

  Create two dimensional vector from pointer

  **Call shape [`glm_vec2_make`](../../docs/core_catalog/bindings/math.lm2#L12980):**

  ```lm2
  math\linear\cglm\vec2_make(input_src input_dest)
  ```

  **Implementation in header:** [vec2.h:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-747) · [LMX adapter: math.lm2:12967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12967)

  Source: [vec2.h:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-739) · [LMX adapter: math.lm2:12967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12967) · [vec2.h:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-747) · [LMX adapter: math.lm2:12967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12967)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2ac70cd84b82a384).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_max`](../../docs/core_catalog/bindings/math.lm2#L24815)

  max value of vector

  **Call shape [`glm_vec2_max`](../../docs/core_catalog/bindings/math.lm2#L24815):**

  ```lm2
  math\linear\cglm\vec2_max(input_v)
  ```

  **Implementation in header:** [vec2-ext.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-120) · [LMX adapter: math.lm2:24799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24799)

  Source: [vec2-ext.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-113) · [LMX adapter: math.lm2:24799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24799) · [vec2-ext.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-120) · [LMX adapter: math.lm2:24799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24799)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1053f417003b7c70).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L24412)

  add max of two vectors to result/dest

  **Call shape [`glm_vec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L24412):**

  ```lm2
  math\linear\cglm\vec2_maxadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [vec2.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-395) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216)

  Source: [vec2.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-384) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216) · [vec2.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-395) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a2fce02890a8bce3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L24420)

  sub max of two vectors to result/dest

  **Call shape [`glm_vec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L24420):**

  ```lm2
  math\linear\cglm\vec2_maxsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it applies -= operator so dest must be initialized

  </details>

  **Implementation in header:** [vec2.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-491) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216)

  Source: [vec2.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-480) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216) · [vec2.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-491) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d2134ceebba6259d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L24428)

  max values of vectors

  **Call shape [`glm_vec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L24428):**

  ```lm2
  math\linear\cglm\vec2_maxv(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec2.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-652) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216)

  Source: [vec2.h:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-643) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216) · [vec2.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-652) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_add03bebdb976aa0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_min`](../../docs/core_catalog/bindings/math.lm2#L24821)

  min value of vector

  **Call shape [`glm_vec2_min`](../../docs/core_catalog/bindings/math.lm2#L24821):**

  ```lm2
  math\linear\cglm\vec2_min(input_v)
  ```

  **Implementation in header:** [vec2-ext.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-131) · [LMX adapter: math.lm2:24799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24799)

  Source: [vec2-ext.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-124) · [LMX adapter: math.lm2:24799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24799) · [vec2-ext.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-131) · [LMX adapter: math.lm2:24799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24799)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3ac602afb9d666d7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L24436)

  add min of two vectors to result/dest

  **Call shape [`glm_vec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L24436):**

  ```lm2
  math\linear\cglm\vec2_minadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [vec2.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-411) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216)

  Source: [vec2.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-400) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216) · [vec2.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-411) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9040ea1d7aa73c91).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L24444)

  sub min of two vectors to result/dest

  **Call shape [`glm_vec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L24444):**

  ```lm2
  math\linear\cglm\vec2_minsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it applies -= operator so dest must be initialized

  </details>

  **Implementation in header:** [vec2.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-507) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216)

  Source: [vec2.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-496) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216) · [vec2.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-507) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7c465dc7a59cfce0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_minv`](../../docs/core_catalog/bindings/math.lm2#L24452)

  min values of vectors

  **Call shape [`glm_vec2_minv`](../../docs/core_catalog/bindings/math.lm2#L24452):**

  ```lm2
  math\linear\cglm\vec2_minv(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec2.h:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-666) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216)

  Source: [vec2.h:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-657) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216) · [vec2.h:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-666) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_99f4c6bd87597cb4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_mods`](../../docs/core_catalog/bindings/math.lm2#L19645)

  mod of each vector item, result is written to dest (dest = v % s)

  **Call shape [`glm_vec2_mods`](../../docs/core_catalog/bindings/math.lm2#L19645):**

  ```lm2
  math\linear\cglm\vec2_mods(input_v input_s input_dest)
  ```

  **Implementation in header:** [vec2-ext.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-243) · [LMX adapter: math.lm2:19578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19578)

  Source: [vec2-ext.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-234) · [LMX adapter: math.lm2:19578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19578) · [vec2-ext.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-243) · [LMX adapter: math.lm2:19578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19578)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_95614fda92aa5278).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_mul`](../../docs/core_catalog/bindings/math.lm2#L24460)

  multiply two vectors (component-wise multiplication)

  **Call shape [`glm_vec2_mul`](../../docs/core_catalog/bindings/math.lm2#L24460):**

  ```lm2
  math\linear\cglm\vec2_mul(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec2.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-252) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216)

  Source: [vec2.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-243) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216) · [vec2.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-252) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c12bd6c988061c7d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L24468)

  mul two vectors and add result to dest

  **Call shape [`glm_vec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L24468):**

  ```lm2
  math\linear\cglm\vec2_muladd(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [vec2.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-363) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216)

  Source: [vec2.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-352) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216) · [vec2.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-363) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3b5e772d5612d3e7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L19526)

  mul vector with scalar and add result to sum

  **Call shape [`glm_vec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L19526):**

  ```lm2
  math\linear\cglm\vec2_muladds(input_a input_s input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [vec2.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-379) · [LMX adapter: math.lm2:19503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19503)

  Source: [vec2.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-368) · [LMX adapter: math.lm2:19503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19503) · [vec2.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-379) · [LMX adapter: math.lm2:19503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19503)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5b5277784cb3ca0b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L24476)

  mul two vectors and sub result to dest

  **Call shape [`glm_vec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L24476):**

  ```lm2
  math\linear\cglm\vec2_mulsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it applies -= operator so dest must be initialized

  </details>

  **Implementation in header:** [vec2.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-459) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216)

  Source: [vec2.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-448) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216) · [vec2.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-459) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e5a9d58cf157aa5c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L19534)

  mul vector with scalar and sub result to sum

  **Call shape [`glm_vec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L19534):**

  ```lm2
  math\linear\cglm\vec2_mulsubs(input_a input_s input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it applies -= operator so dest must be initialized

  </details>

  **Implementation in header:** [vec2.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-475) · [LMX adapter: math.lm2:19503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19503)

  Source: [vec2.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-464) · [LMX adapter: math.lm2:19503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19503) · [vec2.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-475) · [LMX adapter: math.lm2:19503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19503)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5394961ad4412744).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_negate`](../../docs/core_catalog/bindings/math.lm2#L24857)

  negate vector components

  **Call shape [`glm_vec2_negate`](../../docs/core_catalog/bindings/math.lm2#L24857):**

  ```lm2
  math\linear\cglm\vec2_negate(input_v)
  ```

  **Implementation in header:** [vec2.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-532) · [LMX adapter: math.lm2:24832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24832)

  Source: [vec2.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-525) · [LMX adapter: math.lm2:24832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24832) · [vec2.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-532) · [LMX adapter: math.lm2:24832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24832)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0c6361825e2afd6d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_negate_to`](../../docs/core_catalog/bindings/math.lm2#L24728)

  negate vector components and store result in dest

  **Call shape [`glm_vec2_negate_to`](../../docs/core_catalog/bindings/math.lm2#L24728):**

  ```lm2
  math\linear\cglm\vec2_negate_to(input_v input_dest)
  ```

  **Implementation in header:** [vec2.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-520) · [LMX adapter: math.lm2:24671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24671)

  Source: [vec2.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-512) · [LMX adapter: math.lm2:24671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24671) · [vec2.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-520) · [LMX adapter: math.lm2:24671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24671)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9c53acdb17501659).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L24886)

  norm (magnitude) of vec2

  **Result:** norm

  **Call shape [`glm_vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L24886):**

  ```lm2
  math\linear\cglm\vec2_norm(input_vec)
  ```

  <a id="worked-capi_a028f3301369c1d8"></a>
  **LMX example · `glm_vec2_norm`**

  The pointer moves six pixels across and eight down. Check a five-pixel drag threshold.

  ```lm2
  pixels :float math\linear\cglm\vec2_norm(delta)
  dragging :int (pixels >= 5.0)
  ```

  The length of delta is ten pixels, so dragging may begin.

  **Implementation in header:** [vec2.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-183) · [LMX adapter: math.lm2:24879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24879)

  Source: [vec2.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-174) · [LMX adapter: math.lm2:24879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24879) · [vec2.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-183) · [LMX adapter: math.lm2:24879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24879)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a028f3301369c1d8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_norm2`](../../docs/core_catalog/bindings/math.lm2#L24828)

  norm * norm (magnitude) of vec

  **Result:** norm * norm

  **Call shape [`glm_vec2_norm2`](../../docs/core_catalog/bindings/math.lm2#L24828):**

  ```lm2
  math\linear\cglm\vec2_norm2(input_v)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  we can use this func instead of calling norm * norm, because it would call
  sqrtf function twice but with this func we can avoid func call, maybe this is
  not good name for this func

  </details>

  **Implementation in header:** [vec2.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-170) · [LMX adapter: math.lm2:24799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24799)

  Source: [vec2.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-157) · [LMX adapter: math.lm2:24799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24799) · [vec2.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-170) · [LMX adapter: math.lm2:24799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24799)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4cfeb91638383d19).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_normalize`](../../docs/core_catalog/bindings/math.lm2#L24863)

  normalize vector and store result in same vec

  **Call shape [`glm_vec2_normalize`](../../docs/core_catalog/bindings/math.lm2#L24863):**

  ```lm2
  math\linear\cglm\vec2_normalize(input_v)
  ```

  **Implementation in header:** [vec2.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-543) · [LMX adapter: math.lm2:24832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24832)

  Source: [vec2.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-536) · [LMX adapter: math.lm2:24832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24832) · [vec2.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-543) · [LMX adapter: math.lm2:24832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24832)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_06629f3df06bda1d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L24735)

  normalize vector to dest

  **Call shape [`glm_vec2_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L24735):**

  ```lm2
  math\linear\cglm\vec2_normalize_to(input_v input_dest)
  ```

  **Implementation in header:** [vec2.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-564) · [LMX adapter: math.lm2:24671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24671)

  Source: [vec2.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-556) · [LMX adapter: math.lm2:24671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24671) · [vec2.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-564) · [LMX adapter: math.lm2:24671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24671)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_57dfbf894ffabc64).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_one`](../../docs/core_catalog/bindings/math.lm2#L24869)

  make vector one

  **Call shape [`glm_vec2_one`](../../docs/core_catalog/bindings/math.lm2#L24869):**

  ```lm2
  math\linear\cglm\vec2_one(input_v)
  ```

  **Implementation in header:** [vec2.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-122) · [LMX adapter: math.lm2:24832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24832)

  Source: [vec2.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-115) · [LMX adapter: math.lm2:24832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24832) · [vec2.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-122) · [LMX adapter: math.lm2:24832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24832)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fe8eae2de0eacdb6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_print`](../../docs/core_catalog/bindings/math.lm2#L19430)

  **Call shape [`glm_vec2_print`](../../docs/core_catalog/bindings/math.lm2#L19430):**

  ```lm2
  math\linear\cglm\vec2_print(input_vec input_ostream)
  ```

  **Implementation in header:** [io.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-327) · [LMX adapter: math.lm2:19424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19424)

  Source: [io.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-327) · [LMX adapter: math.lm2:19424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19424) · [io.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-327) · [LMX adapter: math.lm2:19424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19424)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1a4e29a09707a731).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_reflect`](../../docs/core_catalog/bindings/math.lm2#L24767)

  reflection vector using an incident ray and a surface normal

  **Call shape [`glm_vec2_reflect`](../../docs/core_catalog/bindings/math.lm2#L24767):**

  ```lm2
  math\linear\cglm\vec2_reflect(input_v input_n input_dest)
  ```

  **Implementation in header:** [vec2.h:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-760) · [LMX adapter: math.lm2:24753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24753)

  Source: [vec2.h:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-751) · [LMX adapter: math.lm2:24753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24753) · [vec2.h:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-760) · [LMX adapter: math.lm2:24753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24753)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_13df33954609e8ea).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_refract`](../../docs/core_catalog/bindings/math.lm2#L19752)

  computes refraction vector for an incident vector and a surface normal.

  **Result:** true if refraction occurs; false if total internal reflection occurs.

  **Call shape [`glm_vec2_refract`](../../docs/core_catalog/bindings/math.lm2#L19752):**

  ```lm2
  math\linear\cglm\vec2_refract(input_v input_n input_eta input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  calculates the refraction vector based on Snell's law. If total internal reflection
  occurs (angle too great given eta), dest is set to zero and returns false.
  Otherwise, computes refraction vector, stores it in dest, and returns true.

  </details>

  **Implementation in header:** [vec2.h:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-782) · [LMX adapter: math.lm2:19740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19740)

  Source: [vec2.h:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-766) · [LMX adapter: math.lm2:19740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19740) · [vec2.h:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-782) · [LMX adapter: math.lm2:19740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19740)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_31b8780b5a5b79e9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_rotate`](../../docs/core_catalog/bindings/math.lm2#L19574)

  rotate vec2 around origin by angle (CCW: counterclockwise)

  **Call shape [`glm_vec2_rotate`](../../docs/core_catalog/bindings/math.lm2#L19574):**

  ```lm2
  math\linear\cglm\vec2_rotate(input_v input_angle input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Formula:
  𝑥2 = cos(a)𝑥1 − sin(a)𝑦1
  𝑦2 = sin(a)𝑥1 + cos(a)𝑦1

  </details>

  **Implementation in header:** [vec2.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-590) · [LMX adapter: math.lm2:19558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19558)

  Source: [vec2.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-577) · [LMX adapter: math.lm2:19558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19558) · [vec2.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-590) · [LMX adapter: math.lm2:19558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19558)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_236d1e18a7f77ceb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L19653)

  multiply/scale vector with scalar: result = v * s

  **Call shape [`glm_vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L19653):**

  ```lm2
  math\linear\cglm\vec2_scale(input_v input_s input_dest)
  ```

  **Implementation in header:** [vec2.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-266) · [LMX adapter: math.lm2:19578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19578)

  Source: [vec2.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-257) · [LMX adapter: math.lm2:19578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19578) · [vec2.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-266) · [LMX adapter: math.lm2:19578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19578)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_995b7a6f2281016a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_scale_as`](../../docs/core_catalog/bindings/math.lm2#L19661)

  scale as vector specified: result = unit(v) * s

  **Call shape [`glm_vec2_scale_as`](../../docs/core_catalog/bindings/math.lm2#L19661):**

  ```lm2
  math\linear\cglm\vec2_scale_as(input_v input_s input_dest)
  ```

  **Implementation in header:** [vec2.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-280) · [LMX adapter: math.lm2:19578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19578)

  Source: [vec2.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-271) · [LMX adapter: math.lm2:19578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19578) · [vec2.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-280) · [LMX adapter: math.lm2:19578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19578)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_184533f317a1eb58).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_sign`](../../docs/core_catalog/bindings/math.lm2#L24742)

  get sign of 32 bit float as +1, -1, 0

  **Call shape [`glm_vec2_sign`](../../docs/core_catalog/bindings/math.lm2#L24742):**

  ```lm2
  math\linear\cglm\vec2_sign(input_v input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Important: It returns 0 for zero/NaN input

  </details>

  **Implementation in header:** [vec2-ext.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-190) · [LMX adapter: math.lm2:24671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24671)

  Source: [vec2-ext.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-181) · [LMX adapter: math.lm2:24671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24671) · [vec2-ext.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-190) · [LMX adapter: math.lm2:24671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24671)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_845abc0de66baa34).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_sqrt`](../../docs/core_catalog/bindings/math.lm2#L24749)

  square root of each vector item

  **Call shape [`glm_vec2_sqrt`](../../docs/core_catalog/bindings/math.lm2#L24749):**

  ```lm2
  math\linear\cglm\vec2_sqrt(input_v input_dest)
  ```

  **Implementation in header:** [vec2-ext.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-256) · [LMX adapter: math.lm2:24671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24671)

  Source: [vec2-ext.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-248) · [LMX adapter: math.lm2:24671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24671) · [vec2-ext.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-256) · [LMX adapter: math.lm2:24671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24671)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cef6056245112e08).

  **Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_step`](../../docs/core_catalog/bindings/math.lm2#L24651)

  threshold function

  **Call shape [`glm_vec2_step`](../../docs/core_catalog/bindings/math.lm2#L24651):**

  ```lm2
  math\linear\cglm\vec2_step(input_edge input_x input_dest)
  ```

  **Implementation in header:** [vec2.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-734) · [LMX adapter: math.lm2:24637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24637)

  Source: [vec2.h:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-725) · [LMX adapter: math.lm2:24637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24637) · [vec2.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-734) · [LMX adapter: math.lm2:24637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24637)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_348a30150cb08272).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_stepr`](../../docs/core_catalog/bindings/math.lm2#L19554)

  threshold a value with *vector* as the threshold condition is: (x < edge[i]) ? 0.0 : 1.0

  **Call shape [`glm_vec2_stepr`](../../docs/core_catalog/bindings/math.lm2#L19554):**

  ```lm2
  math\linear\cglm\vec2_stepr(input_edge input_x input_dest)
  ```

  **Implementation in header:** [vec2-ext.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-303) · [LMX adapter: math.lm2:19538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19538)

  Source: [vec2-ext.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-293) · [LMX adapter: math.lm2:19538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19538) · [vec2-ext.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-303) · [LMX adapter: math.lm2:19538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19538)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_70744632611b697d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_steps`](../../docs/core_catalog/bindings/math.lm2#L13954)

  threshold each vector item with scalar condition is: (x[i] < edge) ? 0.0 : 1.0

  **Call shape [`glm_vec2_steps`](../../docs/core_catalog/bindings/math.lm2#L13954):**

  ```lm2
  math\linear\cglm\vec2_steps(input_edge input_x input_dest)
  ```

  **Implementation in header:** [vec2-ext.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-288) · [LMX adapter: math.lm2:13939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13939)

  Source: [vec2-ext.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-278) · [LMX adapter: math.lm2:13939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13939) · [vec2-ext.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-288) · [LMX adapter: math.lm2:13939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13939)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_acd1dce4430408e1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L24484)

  subtract b vector from a vector store result in dest

  **Call shape [`glm_vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L24484):**

  ```lm2
  math\linear\cglm\vec2_sub(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec2.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-224) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216)

  Source: [vec2.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-215) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216) · [vec2.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-224) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2be91ccd5dc673dd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L24492)

  sub two vectors and add result to dest

  **Call shape [`glm_vec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L24492):**

  ```lm2
  math\linear\cglm\vec2_subadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [vec2.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-347) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216)

  Source: [vec2.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-336) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216) · [vec2.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-347) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7213a5235147e653).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_subs`](../../docs/core_catalog/bindings/math.lm2#L19669)

  subtract scalar from v vector store result in dest (d = v - s)

  **Call shape [`glm_vec2_subs`](../../docs/core_catalog/bindings/math.lm2#L19669):**

  ```lm2
  math\linear\cglm\vec2_subs(input_v input_s input_dest)
  ```

  **Implementation in header:** [vec2.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-238) · [LMX adapter: math.lm2:19578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19578)

  Source: [vec2.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-229) · [LMX adapter: math.lm2:19578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19578) · [vec2.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-238) · [LMX adapter: math.lm2:19578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19578)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_22df6b0e29aee6f7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L24500)

  sub two vectors and sub result to dest

  **Call shape [`glm_vec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L24500):**

  ```lm2
  math\linear\cglm\vec2_subsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it applies -= operator so dest must be initialized

  </details>

  **Implementation in header:** [vec2.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-427) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216)

  Source: [vec2.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-416) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216) · [vec2.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-427) · [LMX adapter: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24216)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bd578dee95e3a8e2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_swap`](../../docs/core_catalog/bindings/math.lm2#L24633)

  swap two vectors

  **Call shape [`glm_vec2_swap`](../../docs/core_catalog/bindings/math.lm2#L24633):**

  ```lm2
  math\linear\cglm\vec2_swap(input_a input_b)
  ```

  **Implementation in header:** [vec2.h:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-804) · [LMX adapter: math.lm2:24621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24621)

  Source: [vec2.h:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-799) · [LMX adapter: math.lm2:24621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24621) · [vec2.h:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-804) · [LMX adapter: math.lm2:24621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24621)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c103b6e88a79d26f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_swizzle`](../../docs/core_catalog/bindings/math.lm2#L19690)

  swizzle vector components

  **Call shape [`glm_vec2_swizzle`](../../docs/core_catalog/bindings/math.lm2#L19690):**

  ```lm2
  math\linear\cglm\vec2_swizzle(input_v input_mask input_dest)
  ```

  **Implementation in header:** [vec2.h:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-694) · [LMX adapter: math.lm2:19674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19674)

  Source: [vec2.h:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-685) · [LMX adapter: math.lm2:19674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19674) · [vec2.h:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-694) · [LMX adapter: math.lm2:19674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19674)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5331241c5cc408e2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_zero`](../../docs/core_catalog/bindings/math.lm2#L24875)

  make vector zero

  **Call shape [`glm_vec2_zero`](../../docs/core_catalog/bindings/math.lm2#L24875):**

  ```lm2
  math\linear\cglm\vec2_zero(input_v)
  ```

  **Implementation in header:** [vec2.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-111) · [LMX adapter: math.lm2:24832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24832)

  Source: [vec2.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-104) · [LMX adapter: math.lm2:24832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24832) · [vec2.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-111) · [LMX adapter: math.lm2:24832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24832)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9a85a56675983cf6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

<a id="family-v4"></a>
### Four-component vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v` | Input 4-component vectors (`vec4`). Array forms of `normalize` and `clamp` modify the vector in place; `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |

- [`math\linear\perlin_vec4`](../../docs/core_catalog/bindings/math.lm2#L27625)

  Classic perlin noise

  **Result:** perlin noise value

  **Call shape [`glm_perlin_vec4`](../../docs/core_catalog/bindings/math.lm2#L27625):**

  ```lm2
  math\linear\cglm\perlin_vec4(input_point)
  ```

  <a id="worked-capi_35a2e3dae8c83f74"></a>
  **LMX example · `glm_perlin_vec4`**

  Measure how far the result of `perlin_vec4` lies from `reference`.

  ```lm2
  float: observed := math\linear\cglm\perlin_vec4(point), difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **Implementation in header:** [noise.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fnoise.h&lang=en#line-298) · [LMX adapter: math.lm2:27613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27613)

  Source: [noise.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fnoise.h&lang=en#line-290) · [LMX adapter: math.lm2:27613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27613) · [noise.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fnoise.h&lang=en#line-298) · [LMX adapter: math.lm2:27613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27613)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_35a2e3dae8c83f74).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\plane_normalize`](../../docs/core_catalog/bindings/math.lm2#L27609)

  normalizes a plane

  **Call shape [`glm_plane_normalize`](../../docs/core_catalog/bindings/math.lm2#L27609):**

  ```lm2
  math\linear\cglm\plane_normalize(input_plane)
  ```

  **Implementation in header:** [plane.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fplane.h&lang=en#line-33) · [LMX adapter: math.lm2:27599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27599)

  Source: [plane.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fplane.h&lang=en#line-26) · [LMX adapter: math.lm2:27599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27599) · [plane.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fplane.h&lang=en#line-33) · [LMX adapter: math.lm2:27599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27599)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a110e2a5ddab22ef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4`](../../docs/core_catalog/bindings/math.lm2#L20680)

  init vec4 using vec3

  **Call shape [`glm_vec4`](../../docs/core_catalog/bindings/math.lm2#L20680):**

  ```lm2
  math\linear\cglm\vec4(input_v3 input_last input_dest)
  ```

  **Implementation in header:** [vec4.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-121) · [LMX adapter: math.lm2:20663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20663)

  Source: [vec4.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-112) · [LMX adapter: math.lm2:20663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20663) · [vec4.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-121) · [LMX adapter: math.lm2:20663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20663)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fd4614473f9ea3bf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_abs`](../../docs/core_catalog/bindings/math.lm2#L27744)

  absolute value of each vector item

  **Call shape [`glm_vec4_abs`](../../docs/core_catalog/bindings/math.lm2#L27744):**

  ```lm2
  math\linear\cglm\vec4_abs(input_v input_dest)
  ```

  **Implementation in header:** [vec4-ext.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-267) · [LMX adapter: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27684)

  Source: [vec4-ext.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-259) · [LMX adapter: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27684) · [vec4-ext.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-267) · [LMX adapter: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27684)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c7de10622b378050).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_add`](../../docs/core_catalog/bindings/math.lm2#L27323)

  add b vector to a vector store result in dest

  **Call shape [`glm_vec4_add`](../../docs/core_catalog/bindings/math.lm2#L27323):**

  ```lm2
  math\linear\cglm\vec4_add(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec4.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-344) · [LMX adapter: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27211)

  Source: [vec4.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-335) · [LMX adapter: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27211) · [vec4.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-344) · [LMX adapter: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27211)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e63f1be771b0ec4e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L27331)

  add two vectors and add result to sum

  **Call shape [`glm_vec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L27331):**

  ```lm2
  math\linear\cglm\vec4_addadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [vec4.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-548) · [LMX adapter: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27211)

  Source: [vec4.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-537) · [LMX adapter: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27211) · [vec4.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-548) · [LMX adapter: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27211)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2134a2ec2f54d3dd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_adds`](../../docs/core_catalog/bindings/math.lm2#L22744)

  add scalar to v vector store result in dest (d = v + vec(s))

  **Call shape [`glm_vec4_adds`](../../docs/core_catalog/bindings/math.lm2#L22744):**

  ```lm2
  math\linear\cglm\vec4_adds(input_v input_s input_dest)
  ```

  **Implementation in header:** [vec4.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-368) · [LMX adapter: math.lm2:22693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22693)

  Source: [vec4.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-359) · [LMX adapter: math.lm2:22693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22693) · [vec4.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-368) · [LMX adapter: math.lm2:22693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22693)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f0b484d190e028af).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L27339)

  add two vectors and sub result to dest

  **Call shape [`glm_vec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L27339):**

  ```lm2
  math\linear\cglm\vec4_addsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it applies -= operator so dest must be initialized

  </details>

  **Implementation in header:** [vec4.h:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-746) · [LMX adapter: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27211)

  Source: [vec4.h:735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-735) · [LMX adapter: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27211) · [vec4.h:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-746) · [LMX adapter: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27211)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ac014b551fa2443c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_applesimd`](../../docs/core_catalog/bindings/math.lm2#L27970)

  converts vec4 to Apple's simd type simd_float4

  **Result:** simd_float4

  **Call shape [`glm_vec4_applesimd`](../../docs/core_catalog/bindings/math.lm2#L27970):**

  ```lm2
  math\linear\cglm\vec4_applesimd(input_v)
  ```

  **Implementation in header:** [applesimd.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=en#line-81) · [LMX adapter: math.lm2:27963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27963)

  Source: [applesimd.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=en#line-75) · [LMX adapter: math.lm2:27963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27963) · [applesimd.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=en#line-81) · [LMX adapter: math.lm2:27963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27963)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3bf2007f369c34b6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_broadcast`](../../docs/core_catalog/bindings/math.lm2#L14081)

  fill a vector with specified value

  **Call shape [`glm_vec4_broadcast`](../../docs/core_catalog/bindings/math.lm2#L14081):**

  ```lm2
  math\linear\cglm\vec4_broadcast(input_val input_d)
  ```

  **Implementation in header:** [vec4-ext.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-51) · [LMX adapter: math.lm2:14068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14068)

  Source: [vec4-ext.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-43) · [LMX adapter: math.lm2:14068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14068) · [vec4-ext.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-51) · [LMX adapter: math.lm2:14068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14068)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3eae280491b202bd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L22633)

  clamp vector's individual members between min and max values

  **Call shape [`glm_vec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L22633):**

  ```lm2
  math\linear\cglm\vec4_clamp(input_v input_minVal input_maxVal)
  ```

  **Implementation in header:** [vec4.h:1063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1063) · [LMX adapter: math.lm2:22618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22618)

  Source: [vec4.h:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1054) · [LMX adapter: math.lm2:22618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22618) · [vec4.h:1063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1063) · [LMX adapter: math.lm2:22618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22618)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_96adc36d7ec682cf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_copy`](../../docs/core_catalog/bindings/math.lm2#L27751)

  copy all members of [a] to [dest]

  **Call shape [`glm_vec4_copy`](../../docs/core_catalog/bindings/math.lm2#L27751):**

  ```lm2
  math\linear\cglm\vec4_copy(input_v input_dest)
  ```

  **Implementation in header:** [vec4.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-150) · [LMX adapter: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27684)

  Source: [vec4.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-142) · [LMX adapter: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27684) · [vec4.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-150) · [LMX adapter: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27684)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_56a52b99364ea380).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_copy3`](../../docs/core_catalog/bindings/math.lm2#L22860)

  copy first 3 members of [a] to [dest]

  **Call shape [`glm_vec4_copy3`](../../docs/core_catalog/bindings/math.lm2#L22860):**

  ```lm2
  math\linear\cglm\vec4_copy3(input_a input_dest)
  ```

  **Implementation in header:** [vec4.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-136) · [LMX adapter: math.lm2:22853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22853)

  Source: [vec4.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-128) · [LMX adapter: math.lm2:22853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22853) · [vec4.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-136) · [LMX adapter: math.lm2:22853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22853)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9fe0a43dd3e8811d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_cubic`](../../docs/core_catalog/bindings/math.lm2#L14064)

  helper to fill vec4 as [S^3, S^2, S, 1]

  **Call shape [`glm_vec4_cubic`](../../docs/core_catalog/bindings/math.lm2#L14064):**

  ```lm2
  math\linear\cglm\vec4_cubic(input_s input_dest)
  ```

  **Implementation in header:** [vec4.h:1247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1247) · [LMX adapter: math.lm2:14051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14051)

  Source: [vec4.h:1239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1239) · [LMX adapter: math.lm2:14051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14051) · [vec4.h:1247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1247) · [LMX adapter: math.lm2:14051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14051)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8c25a7133f1ced3a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_distance`](../../docs/core_catalog/bindings/math.lm2#L27491)

  distance between two vectors

  **Result:** returns distance

  **Call shape [`glm_vec4_distance`](../../docs/core_catalog/bindings/math.lm2#L27491):**

  ```lm2
  math\linear\cglm\vec4_distance(input_a input_b)
  ```

  **Implementation in header:** [vec4.h:975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-975) · [LMX adapter: math.lm2:27465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27465)

  Source: [vec4.h:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-966) · [LMX adapter: math.lm2:27465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27465) · [vec4.h:975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-975) · [LMX adapter: math.lm2:27465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27465)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4530d5534c8eb129).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L27499)

  squared distance between two vectors

  **Result:** returns squared distance

  **Call shape [`glm_vec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L27499):**

  ```lm2
  math\linear\cglm\vec4_distance2(input_a input_b)
  ```

  **Implementation in header:** [vec4.h:999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-999) · [LMX adapter: math.lm2:27465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27465)

  Source: [vec4.h:990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-990) · [LMX adapter: math.lm2:27465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27465) · [vec4.h:999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-999) · [LMX adapter: math.lm2:27465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27465)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c4fb5bbd0e993cb9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_div`](../../docs/core_catalog/bindings/math.lm2#L27347)

  div vector with another component-wise division: d = a / b

  **Call shape [`glm_vec4_div`](../../docs/core_catalog/bindings/math.lm2#L27347):**

  ```lm2
  math\linear\cglm\vec4_div(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec4.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-509) · [LMX adapter: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27211)

  Source: [vec4.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-500) · [LMX adapter: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27211) · [vec4.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-509) · [LMX adapter: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27211)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dd8f8c6ec3070dfa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_divs`](../../docs/core_catalog/bindings/math.lm2#L22752)

  div vec4 vector with scalar: d = v / s

  **Call shape [`glm_vec4_divs`](../../docs/core_catalog/bindings/math.lm2#L22752):**

  ```lm2
  math\linear\cglm\vec4_divs(input_v input_s input_dest)
  ```

  **Implementation in header:** [vec4.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-529) · [LMX adapter: math.lm2:22693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22693)

  Source: [vec4.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-520) · [LMX adapter: math.lm2:22693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22693) · [vec4.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-529) · [LMX adapter: math.lm2:22693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22693)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_eb66fdfff0f0ced5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_dot`](../../docs/core_catalog/bindings/math.lm2#L27507)

  vec4 dot product

  **Result:** dot product

  **Call shape [`glm_vec4_dot`](../../docs/core_catalog/bindings/math.lm2#L27507):**

  ```lm2
  math\linear\cglm\vec4_dot(input_a input_b)
  ```

  **Implementation in header:** [vec4.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-241) · [LMX adapter: math.lm2:27465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27465)

  Source: [vec4.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-231) · [LMX adapter: math.lm2:27465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27465) · [vec4.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-241) · [LMX adapter: math.lm2:27465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27465)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d5458f2d7d028932).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Dot product](https://en.wikipedia.org/wiki/Dot_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_eq`](../../docs/core_catalog/bindings/math.lm2#L22572)

  check if vector is equal to value (without epsilon)

  **Call shape [`glm_vec4_eq`](../../docs/core_catalog/bindings/math.lm2#L22572):**

  ```lm2
  math\linear\cglm\vec4_eq(input_v input_val)
  ```

  **Implementation in header:** [vec4-ext.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-87) · [LMX adapter: math.lm2:22564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22564)

  Source: [vec4-ext.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-79) · [LMX adapter: math.lm2:22564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22564) · [vec4-ext.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-87) · [LMX adapter: math.lm2:22564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22564)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bbbe7bc59ef669c7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_eq_all`](../../docs/core_catalog/bindings/math.lm2#L27828)

  check if vector members are equal (without epsilon)

  **Call shape [`glm_vec4_eq_all`](../../docs/core_catalog/bindings/math.lm2#L27828):**

  ```lm2
  math\linear\cglm\vec4_eq_all(input_v)
  ```

  **Implementation in header:** [vec4-ext.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-116) · [LMX adapter: math.lm2:27822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27822)

  Source: [vec4-ext.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-109) · [LMX adapter: math.lm2:27822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27822) · [vec4-ext.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-116) · [LMX adapter: math.lm2:27822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27822)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ff8d2226f3c05116).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L22579)

  check if vector is equal to value (with epsilon)

  **Call shape [`glm_vec4_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L22579):**

  ```lm2
  math\linear\cglm\vec4_eq_eps(input_v input_val)
  ```

  **Implementation in header:** [vec4-ext.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-102) · [LMX adapter: math.lm2:22564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22564)

  Source: [vec4-ext.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-94) · [LMX adapter: math.lm2:22564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22564) · [vec4-ext.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-102) · [LMX adapter: math.lm2:22564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22564)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f9ce1be3260c3ad9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
