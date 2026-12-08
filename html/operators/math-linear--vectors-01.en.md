# Vectors — 1

Vectors — the cglm library.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\linear`.

Vector operations are grouped by component count. `dot` returns a scalar; three-dimensional `cross` returns a cross product, while its two-dimensional form returns `a₀b₁ − a₁b₀`. The `glm_`, `glmc_` and `glms_` variants provide different forms of the same interface families.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lm2) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8980) | Vectors, matrices, quaternions and graphics transforms. |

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

- [`math\linear\cross`](../../docs/core_catalog/bindings/math.lm2#L27078)

  vec3 cross product

  **Call shape [`glm_cross`](../../docs/core_catalog/bindings/math.lm2#L27078):**

  ```lm2
  math\linear\cglm\cross(input_a input_b input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1134)

  Source: [vec3.h:1123](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1123) · [vec3.h:1134](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1134)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0f4e0195964cdd9f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cross product](https://en.wikipedia.org/wiki/Cross_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_cross](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1134)

- [`math\linear\dot`](../../docs/core_catalog/bindings/math.lm2#L26975)

  vec3 dot product

  **Result:** dot product

  **Call shape [`glm_dot`](../../docs/core_catalog/bindings/math.lm2#L26975):**

  ```lm2
  math\linear\cglm\dot(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1150)

  Source: [vec3.h:1138](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1138) · [vec3.h:1150](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1150)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8434446e96c9cf94).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Dot product](https://en.wikipedia.org/wiki/Dot_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_dot](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1150)

- [`math\linear\normalize`](../../docs/core_catalog/bindings/math.lm2#L27501)

  normalize vec3 and store result in same vec

  **Call shape [`glm_normalize`](../../docs/core_catalog/bindings/math.lm2#L27501):**

  ```lm2
  math\linear\cglm\normalize(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:1163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1163)

  Source: [vec3.h:1154](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1154) · [vec3.h:1163](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1163)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9e2191d835b5e686).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_normalize](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1163)

- [`math\linear\normalize_to`](../../docs/core_catalog/bindings/math.lm2#L27244)

  normalize vec3 to dest

  **Call shape [`glm_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L27244):**

  ```lm2
  math\linear\cglm\normalize_to(input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:1177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1177)

  Source: [vec3.h:1167](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1167) · [vec3.h:1177](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1177)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_de69953bc6c30be9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_normalize_to](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1177)

- [`math\linear\perlin_vec3`](../../docs/core_catalog/bindings/math.lm2#L27175)

  Classic perlin noise

  **Result:** perlin noise value

  **Call shape [`glm_perlin_vec3`](../../docs/core_catalog/bindings/math.lm2#L27175):**

  ```lm2
  math\linear\cglm\perlin_vec3(input_point)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [noise.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fnoise.h&lang=en#line-508)

  Source: [noise.h:500](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/noise.h#L500) · [noise.h:508](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/noise.h#L508)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_18a61c702d50bb2f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3`](../../docs/core_catalog/bindings/math.lm2#L23932)

  init vec3 using vec4

  **Call shape [`glm_vec3`](../../docs/core_catalog/bindings/math.lm2#L23932):**

  ```lm2
  math\linear\cglm\vec3(input_v4 input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-144)

  Source: [vec3.h:136](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L136) · [vec3.h:144](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L144)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a67e8e8e2a036190).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L144)

- [`math\linear\vec3_abs`](../../docs/core_catalog/bindings/math.lm2#L27251)

  absolute value of each vector item

  **Call shape [`glm_vec3_abs`](../../docs/core_catalog/bindings/math.lm2#L27251):**

  ```lm2
  math\linear\cglm\vec3_abs(input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3-ext.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-239)

  Source: [vec3-ext.h:231](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3-ext.h#L231) · [vec3-ext.h:239](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3-ext.h#L239)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8904a08b735f2191).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3_add`](../../docs/core_catalog/bindings/math.lm2#L26774)

  add a vector to b vector store result in dest

  **Call shape [`glm_vec3_add`](../../docs/core_catalog/bindings/math.lm2#L26774):**

  ```lm2
  math\linear\cglm\vec3_add(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-283)

  Source: [vec3.h:274](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L274) · [vec3.h:283](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L283)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b7f20c36cf4ec81b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_add](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L283)

- [`math\linear\vec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L26782)

  add two vectors and add result to sum

  **Call shape [`glm_vec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L26782):**

  ```lm2
  math\linear\cglm\vec3_addadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-426)

  Source: [vec3.h:415](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L415) · [vec3.h:426](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L426)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ad919c47cfd36f13).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_addadd](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L426)

- [`math\linear\vec3_adds`](../../docs/core_catalog/bindings/math.lm2#L21614)

  add scalar to v vector store result in dest (d = v + s)

  **Call shape [`glm_vec3_adds`](../../docs/core_catalog/bindings/math.lm2#L21614):**

  ```lm2
  math\linear\cglm\vec3_adds(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-298)

  Source: [vec3.h:289](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L289) · [vec3.h:298](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L298)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_740cee93aa29787d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_adds](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L298)

- [`math\linear\vec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L26790)

  add two vectors and sub result to dest

  **Call shape [`glm_vec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L26790):**

  ```lm2
  math\linear\cglm\vec3_addsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-545)

  Source: [vec3.h:534](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L534) · [vec3.h:545](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L545)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f43e9741372c2e76).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_addsub](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L545)

- [`math\linear\vec3_angle`](../../docs/core_catalog/bindings/math.lm2#L27007)

  angle between two vector

  **Result:** angle as radians

  **Call shape [`glm_vec3_angle`](../../docs/core_catalog/bindings/math.lm2#L27007):**

  ```lm2
  math\linear\cglm\vec3_angle(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-727)

  Source: [vec3.h:717](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L717) · [vec3.h:727](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L727)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5ac615dd1cf689f6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_angle](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L727)

- [`math\linear\vec3_applesimd`](../../docs/core_catalog/bindings/math.lm2#L27472)

  converts vec3 to Apple's simd type simd_float3

  **Result:** simd_float3

  **Call shape [`glm_vec3_applesimd`](../../docs/core_catalog/bindings/math.lm2#L27472):**

  ```lm2
  math\linear\cglm\vec3_applesimd(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [applesimd.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=en#line-91)

  Source: [applesimd.h:85](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/applesimd.h#L85) · [applesimd.h:91](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/applesimd.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0b31d317012316c7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3_broadcast`](../../docs/core_catalog/bindings/math.lm2#L14933)

  fill a vector with specified value

  **Call shape [`glm_vec3_broadcast`](../../docs/core_catalog/bindings/math.lm2#L14933):**

  ```lm2
  math\linear\cglm\vec3_broadcast(input_val input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3-ext.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-51)

  Source: [vec3-ext.h:43](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3-ext.h#L43) · [vec3-ext.h:51](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3-ext.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_046863e1c4168f6c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3_center`](../../docs/core_catalog/bindings/math.lm2#L26798)

  find center point of two vector

  **Call shape [`glm_vec3_center`](../../docs/core_catalog/bindings/math.lm2#L26798):**

  ```lm2
  math\linear\cglm\vec3_center(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-854)

  Source: [vec3.h:845](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L845) · [vec3.h:854](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L854)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_26b0363e28aeab06).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_center](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L854)

- [`math\linear\vec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L21483)

  clamp vector's individual members between min and max values

  **Call shape [`glm_vec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L21483):**

  ```lm2
  math\linear\cglm\vec3_clamp(input_v input_minVal input_maxVal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-941)

  Source: [vec3.h:932](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L932) · [vec3.h:941](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L941)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_60fad97bb09e1311).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_clamp](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L941)

- [`math\linear\vec3_copy`](../../docs/core_catalog/bindings/math.lm2#L26943)

  copy all members of [a] to [dest]

  **Call shape [`glm_vec3_copy`](../../docs/core_catalog/bindings/math.lm2#L26943):**

  ```lm2
  math\linear\cglm\vec3_copy(input_a input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-158)

  Source: [vec3.h:150](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L150) · [vec3.h:158](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L158)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_23397551da1bf5bb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_copy](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L158)

- [`math\linear\vec3_cross`](../../docs/core_catalog/bindings/math.lm2#L26806)

  cross product of two vector (RH)

  **Call shape [`glm_vec3_cross`](../../docs/core_catalog/bindings/math.lm2#L26806):**

  ```lm2
  math\linear\cglm\vec3_cross(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-694)

  Source: [vec3.h:685](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L685) · [vec3.h:694](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L694)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5985de1a3cb85e46).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cross product](https://en.wikipedia.org/wiki/Cross_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_cross](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L694)

- [`math\linear\vec3_crossn`](../../docs/core_catalog/bindings/math.lm2#L26814)

  cross product of two vector (RH) and normalize the result

  **Call shape [`glm_vec3_crossn`](../../docs/core_catalog/bindings/math.lm2#L26814):**

  ```lm2
  math\linear\cglm\vec3_crossn(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-712)

  Source: [vec3.h:703](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L703) · [vec3.h:712](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L712)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e02c7beccbdd593b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cross product](https://en.wikipedia.org/wiki/Cross_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_crossn](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L712)

- [`math\linear\vec3_distance`](../../docs/core_catalog/bindings/math.lm2#L27015)

  distance between two vectors

  **Result:** returns distance

  **Call shape [`glm_vec3_distance`](../../docs/core_catalog/bindings/math.lm2#L27015):**

  ```lm2
  math\linear\cglm\vec3_distance(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-883)

  Source: [vec3.h:874](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L874) · [vec3.h:883](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L883)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c67a8de2589fa0a0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_distance](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L883)

- [`math\linear\vec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L27023)

  squared distance between two vectors

  **Result:** returns squared distance (distance * distance)

  **Call shape [`glm_vec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L27023):**

  ```lm2
  math\linear\cglm\vec3_distance2(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-868)

  Source: [vec3.h:859](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L859) · [vec3.h:868](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L868)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c064b1b590ea545d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_distance2](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L868)

- [`math\linear\vec3_div`](../../docs/core_catalog/bindings/math.lm2#L26822)

  div vector with another component-wise division: d = a / b

  **Call shape [`glm_vec3_div`](../../docs/core_catalog/bindings/math.lm2#L26822):**

  ```lm2
  math\linear\cglm\vec3_div(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-394)

  Source: [vec3.h:385](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L385) · [vec3.h:394](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L394)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b51dbd9c87aabbf1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_div](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L394)

- [`math\linear\vec3_divs`](../../docs/core_catalog/bindings/math.lm2#L21622)

  div vector with scalar: d = v / s

  **Call shape [`glm_vec3_divs`](../../docs/core_catalog/bindings/math.lm2#L21622):**

  ```lm2
  math\linear\cglm\vec3_divs(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-409)

  Source: [vec3.h:400](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L400) · [vec3.h:409](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L409)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_205546adc3801bb1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_divs](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L409)

- [`math\linear\vec3_dot`](../../docs/core_catalog/bindings/math.lm2#L27031)

  vec3 dot product

  **Result:** dot product

  **Call shape [`glm_vec3_dot`](../../docs/core_catalog/bindings/math.lm2#L27031):**

  ```lm2
  math\linear\cglm\vec3_dot(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-196)

  Source: [vec3.h:186](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L186) · [vec3.h:196](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L196)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5556b3ac3b0eead1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Dot product](https://en.wikipedia.org/wiki/Dot_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_dot](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L196)

- [`math\linear\vec3_eq`](../../docs/core_catalog/bindings/math.lm2#L21421)

  check if vector is equal to value (without epsilon)

  **Call shape [`glm_vec3_eq`](../../docs/core_catalog/bindings/math.lm2#L21421):**

  ```lm2
  math\linear\cglm\vec3_eq(input_v input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3-ext.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-75)

  Source: [vec3-ext.h:67](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3-ext.h#L67) · [vec3-ext.h:75](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3-ext.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d0a82037cbbaf9f6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3_eq_all`](../../docs/core_catalog/bindings/math.lm2#L27330)

  check if vector members are equal (without epsilon)

  **Call shape [`glm_vec3_eq_all`](../../docs/core_catalog/bindings/math.lm2#L27330):**

  ```lm2
  math\linear\cglm\vec3_eq_all(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3-ext.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-100)

  Source: [vec3-ext.h:93](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3-ext.h#L93) · [vec3-ext.h:100](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3-ext.h#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ec13178c215d2893).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L21428)

  check if vector is equal to value (with epsilon)

  **Call shape [`glm_vec3_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L21428):**

  ```lm2
  math\linear\cglm\vec3_eq_eps(input_v input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3-ext.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-87)

  Source: [vec3-ext.h:79](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3-ext.h#L79) · [vec3-ext.h:87](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3-ext.h#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c5608425758860b6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L26955)

  check if vector is equal to another (without epsilon)

  **Call shape [`glm_vec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L26955):**

  ```lm2
  math\linear\cglm\vec3_eqv(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3-ext.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-112)

  Source: [vec3-ext.h:104](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3-ext.h#L104) · [vec3-ext.h:112](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3-ext.h#L112)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e436724437abefb8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L26962)

  check if vector is equal to another (with epsilon)

  **Call shape [`glm_vec3_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L26962):**

  ```lm2
  math\linear\cglm\vec3_eqv_eps(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3-ext.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-126)

  Source: [vec3-ext.h:118](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3-ext.h#L118) · [vec3-ext.h:126](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3-ext.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6009df783d955fa5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3_faceforward`](../../docs/core_catalog/bindings/math.lm2#L27159)

  a vector pointing in the same direction as another

  **Call shape [`glm_vec3_faceforward`](../../docs/core_catalog/bindings/math.lm2#L27159):**

  ```lm2
  math\linear\cglm\vec3_faceforward(input_n input_v input_nref input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:1207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1207)

  Source: [vec3.h:1195](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1195) · [vec3.h:1207](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1207)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fb063a7291c0b218).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_faceforward](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1207)

- [`math\linear\vec3_fill`](../../docs/core_catalog/bindings/math.lm2#L21462)

  fill a vector with specified value

  **Call shape [`glm_vec3_fill`](../../docs/core_catalog/bindings/math.lm2#L21462):**

  ```lm2
  math\linear\cglm\vec3_fill(input_v input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3-ext.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-63)

  Source: [vec3-ext.h:55](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3-ext.h#L55) · [vec3-ext.h:63](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3-ext.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b251256da5296e51).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3_floor`](../../docs/core_catalog/bindings/math.lm2#L27258)

  floor of each vector item

  **Call shape [`glm_vec3_floor`](../../docs/core_catalog/bindings/math.lm2#L27258):**

  ```lm2
  math\linear\cglm\vec3_floor(input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3-ext.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-267)

  Source: [vec3-ext.h:259](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3-ext.h#L259) · [vec3-ext.h:267](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3-ext.h#L267)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ec7e5a000dba1d72).

  **Further reading:** [DevDocs: floor (related C operation)](https://devdocs.io/c/numeric/math/floor) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3_fract`](../../docs/core_catalog/bindings/math.lm2#L27265)

  fractional part of each vector item

  **Call shape [`glm_vec3_fract`](../../docs/core_catalog/bindings/math.lm2#L27265):**

  ```lm2
  math\linear\cglm\vec3_fract(input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3-ext.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-253)

  Source: [vec3-ext.h:245](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3-ext.h#L245) · [vec3-ext.h:253](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3-ext.h#L253)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fb7789bb101153ef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3_hadd`](../../docs/core_catalog/bindings/math.lm2#L27394)

  vector reduction by summation

  **Result:** sum of all vector's elements

  **Call shape [`glm_vec3_hadd`](../../docs/core_catalog/bindings/math.lm2#L27394):**

  ```lm2
  math\linear\cglm\vec3_hadd(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3-ext.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-329)

  Source: [vec3-ext.h:320](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3-ext.h#L320) · [vec3-ext.h:329](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3-ext.h#L329)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c7d59a88860f5568).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3_isinf`](../../docs/core_catalog/bindings/math.lm2#L27336)

  check if one of items is INFINITY you should only use this in DEBUG mode or very critical asserts

  **Call shape [`glm_vec3_isinf`](../../docs/core_catalog/bindings/math.lm2#L27336):**

  ```lm2
  math\linear\cglm\vec3_isinf(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3-ext.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-195)

  Source: [vec3-ext.h:187](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3-ext.h#L187) · [vec3-ext.h:195](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3-ext.h#L195)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b3dfecbb23ba014b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3_isnan`](../../docs/core_catalog/bindings/math.lm2#L27342)

  check if one of items is NaN (not a number) you should only use this in DEBUG mode or very critical asserts

  **Call shape [`glm_vec3_isnan`](../../docs/core_catalog/bindings/math.lm2#L27342):**

  ```lm2
  math\linear\cglm\vec3_isnan(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3-ext.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-178)

  Source: [vec3-ext.h:170](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3-ext.h#L170) · [vec3-ext.h:178](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3-ext.h#L178)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ae830a1173954ce2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3_isvalid`](../../docs/core_catalog/bindings/math.lm2#L27348)

  check if all items are valid number you should only use this in DEBUG mode or very critical asserts

  **Call shape [`glm_vec3_isvalid`](../../docs/core_catalog/bindings/math.lm2#L27348):**

  ```lm2
  math\linear\cglm\vec3_isvalid(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3-ext.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-212)

  Source: [vec3-ext.h:204](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3-ext.h#L204) · [vec3-ext.h:212](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3-ext.h#L212)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b56c23bbbac53880).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3_lerp`](../../docs/core_catalog/bindings/math.lm2#L22090)

  linear interpolation between two vectors

  **Call shape [`glm_vec3_lerp`](../../docs/core_catalog/bindings/math.lm2#L22090):**

  ```lm2
  math\linear\cglm\vec3_lerp(input_from input_to input_t input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-959)

  Source: [vec3.h:947](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L947) · [vec3.h:959](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L959)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c029e58fa25ea05b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_lerp](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L959)

- [`math\linear\vec3_lerpc`](../../docs/core_catalog/bindings/math.lm2#L22099)

  linear interpolation between two vectors (clamped)

  **Call shape [`glm_vec3_lerpc`](../../docs/core_catalog/bindings/math.lm2#L22099):**

  ```lm2
  math\linear\cglm\vec3_lerpc(input_from input_to input_t input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-981)

  Source: [vec3.h:969](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L969) · [vec3.h:981](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L981)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_36732bb8037a85cb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_lerpc](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L981)

- [`math\linear\vec3_make`](../../docs/core_catalog/bindings/math.lm2#L13916)

  Create three dimensional vector from pointer

  **Call shape [`glm_vec3_make`](../../docs/core_catalog/bindings/math.lm2#L13916):**

  ```lm2
  math\linear\cglm\vec3_make(input_src input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1189)

  Source: [vec3.h:1181](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1181) · [vec3.h:1189](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1189)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5ca1f5037a3b5ea3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_make](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1189)

- [`math\linear\vec3_max`](../../docs/core_catalog/bindings/math.lm2#L27400)

  max value of vector

  **Call shape [`glm_vec3_max`](../../docs/core_catalog/bindings/math.lm2#L27400):**

  ```lm2
  math\linear\cglm\vec3_max(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3-ext.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-139)

  Source: [vec3-ext.h:132](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3-ext.h#L132) · [vec3-ext.h:139](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3-ext.h#L139)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2aeda8b71dd3be6d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L26830)

  add max of two vectors to result/dest

  **Call shape [`glm_vec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L26830):**

  ```lm2
  math\linear\cglm\vec3_maxadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-494)

  Source: [vec3.h:483](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L483) · [vec3.h:494](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L494)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ae89655f9cedbeca).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_maxadd](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L494)

- [`math\linear\vec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L26838)

  sub max of two vectors to result/dest

  **Call shape [`glm_vec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L26838):**

  ```lm2
  math\linear\cglm\vec3_maxsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-596)

  Source: [vec3.h:585](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L585) · [vec3.h:596](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L596)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4bf1f2a7716b98f3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_maxsub](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L596)

- [`math\linear\vec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L26846)

  max values of vectors

  **Call shape [`glm_vec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L26846):**

  ```lm2
  math\linear\cglm\vec3_maxv(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-896)

  Source: [vec3.h:887](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L887) · [vec3.h:896](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L896)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4920bb0f377ad3d0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_maxv](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L896)

- [`math\linear\vec3_min`](../../docs/core_catalog/bindings/math.lm2#L27406)

  min value of vector

  **Call shape [`glm_vec3_min`](../../docs/core_catalog/bindings/math.lm2#L27406):**

  ```lm2
  math\linear\cglm\vec3_min(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3-ext.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-158)

  Source: [vec3-ext.h:151](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3-ext.h#L151) · [vec3-ext.h:158](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3-ext.h#L158)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3b9e6ff7bccba406).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L26854)

  add min of two vectors to result/dest

  **Call shape [`glm_vec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L26854):**

  ```lm2
  math\linear\cglm\vec3_minadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-511)

  Source: [vec3.h:500](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L500) · [vec3.h:511](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L511)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ba022b5bf57e9709).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_minadd](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L511)

- [`math\linear\vec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L26862)

  sub min of two vectors to result/dest

  **Call shape [`glm_vec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L26862):**

  ```lm2
  math\linear\cglm\vec3_minsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-613)

  Source: [vec3.h:602](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L602) · [vec3.h:613](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L613)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_61662b11829601e5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_minsub](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L613)

- [`math\linear\vec3_minv`](../../docs/core_catalog/bindings/math.lm2#L26870)

  min values of vectors

  **Call shape [`glm_vec3_minv`](../../docs/core_catalog/bindings/math.lm2#L26870):**

  ```lm2
  math\linear\cglm\vec3_minv(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-911)

  Source: [vec3.h:902](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L902) · [vec3.h:911](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L911)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_044481e0ded78687).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_minv](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L911)

- [`math\linear\vec3_mix`](../../docs/core_catalog/bindings/math.lm2#L22108)

  linear interpolation between two vectors

  **Call shape [`glm_vec3_mix`](../../docs/core_catalog/bindings/math.lm2#L22108):**

  ```lm2
  math\linear\cglm\vec3_mix(input_from input_to input_t input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-997)

  Source: [vec3.h:985](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L985) · [vec3.h:997](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L997)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bb174a703748a722).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_mix](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L997)

- [`math\linear\vec3_mixc`](../../docs/core_catalog/bindings/math.lm2#L22117)

  linear interpolation between two vectors (clamped)

  **Call shape [`glm_vec3_mixc`](../../docs/core_catalog/bindings/math.lm2#L22117):**

  ```lm2
  math\linear\cglm\vec3_mixc(input_from input_to input_t input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1013)

  Source: [vec3.h:1001](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1001) · [vec3.h:1013](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1013)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3af55615c0c16659).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_mixc](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1013)

- [`math\linear\vec3_mods`](../../docs/core_catalog/bindings/math.lm2#L21630)

  mod of each vector item, result is written to dest (dest = v % s)

  **Call shape [`glm_vec3_mods`](../../docs/core_catalog/bindings/math.lm2#L21630):**

  ```lm2
  math\linear\cglm\vec3_mods(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3-ext.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-282)

  Source: [vec3-ext.h:273](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3-ext.h#L273) · [vec3-ext.h:282](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3-ext.h#L282)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_eae2402cdb32b6df).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3_mul`](../../docs/core_catalog/bindings/math.lm2#L26878)

  multiply two vectors (component-wise multiplication)

  **Call shape [`glm_vec3_mul`](../../docs/core_catalog/bindings/math.lm2#L26878):**

  ```lm2
  math\linear\cglm\vec3_mul(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-343)

  Source: [vec3.h:334](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L334) · [vec3.h:343](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L343)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8eb0932934ac6356).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_mul](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L343)

- [`math\linear\vec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L26886)

  mul two vectors and add result to dest

  **Call shape [`glm_vec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L26886):**

  ```lm2
  math\linear\cglm\vec3_muladd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-460)

  Source: [vec3.h:449](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L449) · [vec3.h:460](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L460)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_579248bb9f1729b4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_muladd](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L460)

- [`math\linear\vec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L21518)

  mul vector with scalar and add result to sum

  **Call shape [`glm_vec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L21518):**

  ```lm2
  math\linear\cglm\vec3_muladds(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-477)

  Source: [vec3.h:466](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L466) · [vec3.h:477](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L477)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a4b18dc124658d3a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_muladds](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L477)

- [`math\linear\vec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L26894)

  mul two vectors and sub result to dest

  **Call shape [`glm_vec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L26894):**

  ```lm2
  math\linear\cglm\vec3_mulsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-562)

  Source: [vec3.h:551](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L551) · [vec3.h:562](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L562)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_725dd3440d3989b6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_mulsub](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L562)

- [`math\linear\vec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L21526)

  mul vector with scalar and sub result to dest

  **Call shape [`glm_vec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L21526):**

  ```lm2
  math\linear\cglm\vec3_mulsubs(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-579)

  Source: [vec3.h:568](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L568) · [vec3.h:579](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L579)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5a3dca2dd6b6dfb7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_mulsubs](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L579)

- [`math\linear\vec3_negate`](../../docs/core_catalog/bindings/math.lm2#L27507)

  negate vector components

  **Call shape [`glm_vec3_negate`](../../docs/core_catalog/bindings/math.lm2#L27507):**

  ```lm2
  math\linear\cglm\vec3_negate(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-640)

  Source: [vec3.h:633](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L633) · [vec3.h:640](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L640)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8b992572c9b0bb1b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_negate](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L640)

- [`math\linear\vec3_negate_to`](../../docs/core_catalog/bindings/math.lm2#L27272)

  negate vector components and store result in dest

  **Call shape [`glm_vec3_negate_to`](../../docs/core_catalog/bindings/math.lm2#L27272):**

  ```lm2
  math\linear\cglm\vec3_negate_to(input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-627)

  Source: [vec3.h:619](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L619) · [vec3.h:627](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L627)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b48333a733a576f3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_negate_to](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L627)

- [`math\linear\vec3_norm`](../../docs/core_catalog/bindings/math.lm2#L27413)

  euclidean norm (magnitude), also called L2 norm this will give magnitude of vector in euclidean space

  **Result:** norm

  **Call shape [`glm_vec3_norm`](../../docs/core_catalog/bindings/math.lm2#L27413):**

  ```lm2
  math\linear\cglm\vec3_norm(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-227)

  Source: [vec3.h:217](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L217) · [vec3.h:227](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L227)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b876ce0b9907a0ae).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_norm](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L227)

- [`math\linear\vec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L27420)

  norm * norm (magnitude) of vec

  **Result:** norm * norm

  **Call shape [`glm_vec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L27420):**

  ```lm2
  math\linear\cglm\vec3_norm2(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-213)

  Source: [vec3.h:200](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L200) · [vec3.h:213](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L213)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b923e3ac2a9afff7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_norm2](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L213)

- [`math\linear\vec3_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L27428)

  infinity norm of vec3 Also known as Maximum norm. Infinity Norm is the largest magnitude among each element of a vector. It is calculated as the maximum of the absolute values of the vector components.

  **Result:** infinity norm

  **Call shape [`glm_vec3_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L27428):**

  ```lm2
  math\linear\cglm\vec3_norm_inf(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-268)

  Source: [vec3.h:253](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L253) · [vec3.h:268](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L268)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_63f92a185085b8ca).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_norm_inf](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L268)

- [`math\linear\vec3_norm_one`](../../docs/core_catalog/bindings/math.lm2#L27437)

  L1 norm of vec3 Also known as Manhattan Distance or Taxicab norm. L1 Norm is the sum of the magnitudes of the vectors in a space. It is calculated as the sum of the absolute values of the vector components. In this norm, all the components of the vector are weighted equally.

  **Result:** L1 norm

  **Call shape [`glm_vec3_norm_one`](../../docs/core_catalog/bindings/math.lm2#L27437):**

  ```lm2
  math\linear\cglm\vec3_norm_one(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-247)

  Source: [vec3.h:231](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L231) · [vec3.h:247](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L247)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_90f093f1568a00e9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_norm_one](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L247)

- [`math\linear\vec3_normalize`](../../docs/core_catalog/bindings/math.lm2#L27513)

  normalize vec3 and store result in same vec

  **Call shape [`glm_vec3_normalize`](../../docs/core_catalog/bindings/math.lm2#L27513):**

  ```lm2
  math\linear\cglm\vec3_normalize(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-651)

  Source: [vec3.h:644](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L644) · [vec3.h:651](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L651)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9a9bb78acc7adb32).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_normalize](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L651)

- [`math\linear\vec3_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L27279)

  normalize vec3 to dest

  **Call shape [`glm_vec3_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L27279):**

  ```lm2
  math\linear\cglm\vec3_normalize_to(input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-672)

  Source: [vec3.h:664](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L664) · [vec3.h:672](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L672)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9c668b3a072004c8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_normalize_to](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L672)

- [`math\linear\vec3_one`](../../docs/core_catalog/bindings/math.lm2#L27519)

  make vector one

  **Call shape [`glm_vec3_one`](../../docs/core_catalog/bindings/math.lm2#L27519):**

  ```lm2
  math\linear\cglm\vec3_one(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-182)

  Source: [vec3.h:175](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L175) · [vec3.h:182](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L182)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a3b4c0a2f84e11bb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_one](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L182)

- [`math\linear\vec3_ortho`](../../docs/core_catalog/bindings/math.lm2#L27286)

  possible orthogonal/perpendicular vector

  **Call shape [`glm_vec3_ortho`](../../docs/core_catalog/bindings/math.lm2#L27286):**

  ```lm2
  math\linear\cglm\vec3_ortho(input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-925)

  Source: [vec3.h:917](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L917) · [vec3.h:925](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L925)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3885261e5d4a4557).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm: glm_vec3_ortho](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L925)

- [`math\linear\vec3_print`](../../docs/core_catalog/bindings/math.lm2#L21408)

  **Call shape [`glm_vec3_print`](../../docs/core_catalog/bindings/math.lm2#L21408):**

  ```lm2
  math\linear\cglm\vec3_print(input_vec input_ostream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [io.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-287)

  Source: [io.h:287](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/io.h#L287) · [io.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/io.h#L287)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_075c27239ea6f3be).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3_proj`](../../docs/core_catalog/bindings/math.lm2#L26902)

  project a vector onto b vector

  **Call shape [`glm_vec3_proj`](../../docs/core_catalog/bindings/math.lm2#L26902):**

  ```lm2
  math\linear\cglm\vec3_proj(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-839)

  Source: [vec3.h:830](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L830) · [vec3.h:839](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L839)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_465eea2101facc4c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_proj](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L839)

- [`math\linear\vec3_reflect`](../../docs/core_catalog/bindings/math.lm2#L27320)

  reflection vector using an incident ray and a surface normal

  **Call shape [`glm_vec3_reflect`](../../docs/core_catalog/bindings/math.lm2#L27320):**

  ```lm2
  math\linear\cglm\vec3_reflect(input_v input_n input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1226)

  Source: [vec3.h:1217](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1217) · [vec3.h:1226](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1226)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_abc6058923b99acc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_reflect](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1226)

- [`math\linear\vec3_refract`](../../docs/core_catalog/bindings/math.lm2#L22175)

  computes refraction vector for an incident vector and a surface normal.

  **Result:** true if refraction occurs; false if total internal reflection occurs.

  **Call shape [`glm_vec3_refract`](../../docs/core_catalog/bindings/math.lm2#L22175):**

  ```lm2
  math\linear\cglm\vec3_refract(input_v input_n input_eta input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:1248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1248)

  Source: [vec3.h:1232](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1232) · [vec3.h:1248](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1248)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_17d5a06bb5fac1a2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_refract](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1248)

- [`math\linear\vec3_rotate`](../../docs/core_catalog/bindings/math.lm2#L21566)

  rotate vec3 around axis by angle using Rodrigues' rotation formula

  **Call shape [`glm_vec3_rotate`](../../docs/core_catalog/bindings/math.lm2#L21566):**

  ```lm2
  math\linear\cglm\vec3_rotate(input_v input_angle input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-751)

  Source: [vec3.h:742](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L742) · [vec3.h:751](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L751)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_102920dc93621ae7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_rotate](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L751)

- [`math\linear\vec3_rotate_m3`](../../docs/core_catalog/bindings/math.lm2#L17057)

  apply rotation matrix to vector

  **Call shape [`glm_vec3_rotate_m3`](../../docs/core_catalog/bindings/math.lm2#L17057):**

  ```lm2
  math\linear\cglm\vec3_rotate_m3(input_m input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-812)

  Source: [vec3.h:803](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L803) · [vec3.h:812](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L812)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b666ed1bcfad00f1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_rotate_m3](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L812)

- [`math\linear\vec3_rotate_m4`](../../docs/core_catalog/bindings/math.lm2#L18969)

  apply rotation matrix to vector

  **Call shape [`glm_vec3_rotate_m4`](../../docs/core_catalog/bindings/math.lm2#L18969):**

  ```lm2
  math\linear\cglm\vec3_rotate_m4(input_m input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-789)

  Source: [vec3.h:774](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L774) · [vec3.h:789](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L789)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b158750a9c5a513e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_rotate_m4](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L789)

- [`math\linear\vec3_scale`](../../docs/core_catalog/bindings/math.lm2#L21638)

  multiply/scale vec3 vector with scalar: result = v * s

  **Call shape [`glm_vec3_scale`](../../docs/core_catalog/bindings/math.lm2#L21638):**

  ```lm2
  math\linear\cglm\vec3_scale(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-358)

  Source: [vec3.h:349](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L349) · [vec3.h:358](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L358)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dbb776f86d1a4db8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_scale](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L358)

- [`math\linear\vec3_scale_as`](../../docs/core_catalog/bindings/math.lm2#L21646)

  make vec3 vector scale as specified: result = unit(v) * s

  **Call shape [`glm_vec3_scale_as`](../../docs/core_catalog/bindings/math.lm2#L21646):**

  ```lm2
  math\linear\cglm\vec3_scale_as(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-373)

  Source: [vec3.h:364](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L364) · [vec3.h:373](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L373)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4ddb6f54dd68cbd4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_scale_as](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L373)

- [`math\linear\vec3_sign`](../../docs/core_catalog/bindings/math.lm2#L27293)

  get sign of 32 bit float as +1, -1, 0

  **Call shape [`glm_vec3_sign`](../../docs/core_catalog/bindings/math.lm2#L27293):**

  ```lm2
  math\linear\cglm\vec3_sign(input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3-ext.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-225)

  Source: [vec3-ext.h:216](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3-ext.h#L216) · [vec3-ext.h:225](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3-ext.h#L225)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_50549ce0840bbd17).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L22126)

  smooth Hermite interpolation between two vectors

  **Call shape [`glm_vec3_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L22126):**

  ```lm2
  math\linear\cglm\vec3_smoothinterp(input_from input_to input_t input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1076)

  Source: [vec3.h:1064](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1064) · [vec3.h:1076](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1076)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e80a03a244dee8ac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_smoothinterp](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1076)

- [`math\linear\vec3_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L22135)

  smooth Hermite interpolation between two vectors (clamped)

  **Call shape [`glm_vec3_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L22135):**

  ```lm2
  math\linear\cglm\vec3_smoothinterpc(input_from input_to input_t input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1098)

  Source: [vec3.h:1086](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1086) · [vec3.h:1098](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1098)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1a90baa609697a98).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_smoothinterpc](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1098)

- [`math\linear\vec3_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L27116)

  threshold function with a smooth transition

  **Call shape [`glm_vec3_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L27116):**

  ```lm2
  math\linear\cglm\vec3_smoothstep(input_edge0 input_edge1 input_x input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1058)

  Source: [vec3.h:1048](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1048) · [vec3.h:1058](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1058)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_72ead695e142c490).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_smoothstep](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1058)

- [`math\linear\vec3_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L14531)

  threshold function with a smooth transition (unidimensional)

  **Call shape [`glm_vec3_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L14531):**

  ```lm2
  math\linear\cglm\vec3_smoothstep_uni(input_edge0 input_edge1 input_x input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1042)

  Source: [vec3.h:1032](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1032) · [vec3.h:1042](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1042)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f1e434cd9bca6222).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_smoothstep_uni](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1042)

- [`math\linear\vec3_sqrt`](../../docs/core_catalog/bindings/math.lm2#L27300)

  square root of each vector item

  **Call shape [`glm_vec3_sqrt`](../../docs/core_catalog/bindings/math.lm2#L27300):**

  ```lm2
  math\linear\cglm\vec3_sqrt(input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3-ext.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-341)

  Source: [vec3-ext.h:333](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3-ext.h#L333) · [vec3-ext.h:341](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3-ext.h#L341)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_885a7d6960637883).

  **Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3_step`](../../docs/core_catalog/bindings/math.lm2#L27136)

  threshold function

  **Call shape [`glm_vec3_step`](../../docs/core_catalog/bindings/math.lm2#L27136):**

  ```lm2
  math\linear\cglm\vec3_step(input_edge input_x input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1026)

  Source: [vec3.h:1017](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1017) · [vec3.h:1026](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_96f41faf3dde2f89).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_step](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1026)

- [`math\linear\vec3_stepr`](../../docs/core_catalog/bindings/math.lm2#L21546)

  threshold a value with *vector* as the threshold condition is: (x < edge[i]) ? 0.0 : 1.0

  **Call shape [`glm_vec3_stepr`](../../docs/core_catalog/bindings/math.lm2#L21546):**

  ```lm2
  math\linear\cglm\vec3_stepr(input_edge input_x input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3-ext.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-314)

  Source: [vec3-ext.h:304](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3-ext.h#L304) · [vec3-ext.h:314](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3-ext.h#L314)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_522f202e56072cc3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3_steps`](../../docs/core_catalog/bindings/math.lm2#L14954)

  threshold each vector item with scalar condition is: (x[i] < edge) ? 0.0 : 1.0

  **Call shape [`glm_vec3_steps`](../../docs/core_catalog/bindings/math.lm2#L14954):**

  ```lm2
  math\linear\cglm\vec3_steps(input_edge input_x input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3-ext.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=en#line-298)

  Source: [vec3-ext.h:288](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3-ext.h#L288) · [vec3-ext.h:298](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3-ext.h#L298)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d1f8411a9ae92dc2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec3_sub`](../../docs/core_catalog/bindings/math.lm2#L26910)

  subtract b vector from a vector store result in dest

  **Call shape [`glm_vec3_sub`](../../docs/core_catalog/bindings/math.lm2#L26910):**

  ```lm2
  math\linear\cglm\vec3_sub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-313)

  Source: [vec3.h:304](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L304) · [vec3.h:313](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L313)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_788401d6d0fab3e0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_sub](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L313)

- [`math\linear\vec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L26918)

  sub two vectors and add result to dest

  **Call shape [`glm_vec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L26918):**

  ```lm2
  math\linear\cglm\vec3_subadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-443)

  Source: [vec3.h:432](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L432) · [vec3.h:443](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L443)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c8766349b6ed76c6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_subadd](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L443)

- [`math\linear\vec3_subs`](../../docs/core_catalog/bindings/math.lm2#L21654)

  subtract scalar from v vector store result in dest (d = v - s)

  **Call shape [`glm_vec3_subs`](../../docs/core_catalog/bindings/math.lm2#L21654):**

  ```lm2
  math\linear\cglm\vec3_subs(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-328)

  Source: [vec3.h:319](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L319) · [vec3.h:328](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L328)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2af3ed9b5d7ff9ab).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_subs](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L328)

- [`math\linear\vec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L26926)

  sub two vectors and sub result to dest

  **Call shape [`glm_vec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L26926):**

  ```lm2
  math\linear\cglm\vec3_subsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-528)

  Source: [vec3.h:517](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L517) · [vec3.h:528](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L528)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4f54ba71568cacfe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_subsub](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L528)

- [`math\linear\vec3_swap`](../../docs/core_catalog/bindings/math.lm2#L27065)

  swap two vectors

  **Call shape [`glm_vec3_swap`](../../docs/core_catalog/bindings/math.lm2#L27065):**

  ```lm2
  math\linear\cglm\vec3_swap(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:1270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1270)

  Source: [vec3.h:1265](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1265) · [vec3.h:1270](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1270)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2be73a02bd30beae).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_swap](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1270)

- [`math\linear\vec3_swizzle`](../../docs/core_catalog/bindings/math.lm2#L21723)

  swizzle vector components

  **Call shape [`glm_vec3_swizzle`](../../docs/core_catalog/bindings/math.lm2#L21723):**

  ```lm2
  math\linear\cglm\vec3_swizzle(input_v input_mask input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-1113)

  Source: [vec3.h:1102](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1102) · [vec3.h:1113](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1113)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ac50ac16bd66dc10).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_swizzle](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L1113)

- [`math\linear\vec3_zero`](../../docs/core_catalog/bindings/math.lm2#L27525)

  make vector zero

  **Call shape [`glm_vec3_zero`](../../docs/core_catalog/bindings/math.lm2#L27525):**

  ```lm2
  math\linear\cglm\vec3_zero(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=en#line-171)

  Source: [vec3.h:164](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L164) · [vec3.h:171](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L171)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a3446c797f417e76).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glm_vec3_zero](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec3.h#L171)

<a id="family-iv2"></a>
### Two-component integer vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v` | Input vectors of 2 integer components (`ivec2`); array `clamp` modifies it in place, while `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |

- [`math\linear\ivec2`](../../docs/core_catalog/bindings/math.lm2#L15082)

  init ivec2 using vec3 or vec4

  **Call shape [`glm_ivec2`](../../docs/core_catalog/bindings/math.lm2#L15082):**

  ```lm2
  math\linear\cglm\ivec2(input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec2.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-78)

  Source: [ivec2.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L70) · [ivec2.h:78](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ac82061cb7b1de07).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_abs`](../../docs/core_catalog/bindings/math.lm2#L10759)

  absolute value of v

  **Call shape [`glm_ivec2_abs`](../../docs/core_catalog/bindings/math.lm2#L10759):**

  ```lm2
  math\linear\cglm\ivec2_abs(input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec2.h:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-654)

  Source: [ivec2.h:646](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L646) · [ivec2.h:654](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L654)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_89838cdba260378e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_add`](../../docs/core_catalog/bindings/math.lm2#L10508)

  add vector [a] to vector [b] and store result in [dest]

  **Call shape [`glm_ivec2_add`](../../docs/core_catalog/bindings/math.lm2#L10508):**

  ```lm2
  math\linear\cglm\ivec2_add(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec2.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-157)

  Source: [ivec2.h:148](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L148) · [ivec2.h:157](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L157)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5164138d0063881d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L10516)

  add vector [a] with vector [b] and add result to vector [dest]

  **Call shape [`glm_ivec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L10516):**

  ```lm2
  math\linear\cglm\ivec2_addadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec2.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-285)

  Source: [ivec2.h:274](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L274) · [ivec2.h:285](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L285)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3c56971d7329bed5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_addadds`](../../docs/core_catalog/bindings/math.lm2#L15227)

  add scalar [s] onto vector [a] and add result to vector [dest]

  **Call shape [`glm_ivec2_addadds`](../../docs/core_catalog/bindings/math.lm2#L15227):**

  ```lm2
  math\linear\cglm\ivec2_addadds(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec2.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-301)

  Source: [ivec2.h:290](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L290) · [ivec2.h:301](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L301)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a7f8252426f006df).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_adds`](../../docs/core_catalog/bindings/math.lm2#L15308)

  add scalar s to vector [v] and store result in [dest]

  **Call shape [`glm_ivec2_adds`](../../docs/core_catalog/bindings/math.lm2#L15308):**

  ```lm2
  math\linear\cglm\ivec2_adds(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec2.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-171)

  Source: [ivec2.h:162](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L162) · [ivec2.h:171](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L171)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_aea946a7e096521e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L10524)

  add vector [a] to vector [b] and subtract the result from [dest]

  **Call shape [`glm_ivec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L10524):**

  ```lm2
  math\linear\cglm\ivec2_addsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec2.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-445)

  Source: [ivec2.h:434](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L434) · [ivec2.h:445](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L445)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1bba2f0366482984).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_addsubs`](../../docs/core_catalog/bindings/math.lm2#L15235)

  add scalar [s] to vector [a] and subtract the result from [dest]

  **Call shape [`glm_ivec2_addsubs`](../../docs/core_catalog/bindings/math.lm2#L15235):**

  ```lm2
  math\linear\cglm\ivec2_addsubs(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec2.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-461)

  Source: [ivec2.h:450](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L450) · [ivec2.h:461](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L461)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_36bb0e966056cc47).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L15171)

  clamp each member of [v] between minVal and maxVal (inclusive)

  **Call shape [`glm_ivec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L15171):**

  ```lm2
  math\linear\cglm\ivec2_clamp(input_v input_minVal input_maxVal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec2.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-634)

  Source: [ivec2.h:625](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L625) · [ivec2.h:634](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L634)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b55b5a06b04b095d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_copy`](../../docs/core_catalog/bindings/math.lm2#L10653)

  copy all members of [a] to [dest]

  **Call shape [`glm_ivec2_copy`](../../docs/core_catalog/bindings/math.lm2#L10653):**

  ```lm2
  math\linear\cglm\ivec2_copy(input_a input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec2.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-91)

  Source: [ivec2.h:83](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L83) · [ivec2.h:91](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_46fd903055b3620e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_cross`](../../docs/core_catalog/bindings/math.lm2#L10715)

  ivec2 cross product

  **Result:** Z component of cross product

  **Call shape [`glm_ivec2_cross`](../../docs/core_catalog/bindings/math.lm2#L10715):**

  ```lm2
  math\linear\cglm\ivec2_cross(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec2.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-144)

  Source: [ivec2.h:132](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L132) · [ivec2.h:144](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L144)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_db0ce1231c40ee20).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cross product](https://en.wikipedia.org/wiki/Cross_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_distance`](../../docs/core_catalog/bindings/math.lm2#L10684)

  distance between two vectors

  **Result:** returns distance

  **Call shape [`glm_ivec2_distance`](../../docs/core_catalog/bindings/math.lm2#L10684):**

  ```lm2
  math\linear\cglm\ivec2_distance(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec2.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-555)

  Source: [ivec2.h:546](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L546) · [ivec2.h:555](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L555)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0713727b1eba3e48).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L10723)

  squared distance between two vectors

  **Result:** returns squared distance (distance * distance)

  **Call shape [`glm_ivec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L10723):**

  ```lm2
  math\linear\cglm\ivec2_distance2(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec2.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-539)

  Source: [ivec2.h:530](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L530) · [ivec2.h:539](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L539)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c52d0a5f7fc939de).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_div`](../../docs/core_catalog/bindings/math.lm2#L10532)

  div vector with another component-wise division: d = a / b

  **Call shape [`glm_ivec2_div`](../../docs/core_catalog/bindings/math.lm2#L10532):**

  ```lm2
  math\linear\cglm\ivec2_div(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec2.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-241)

  Source: [ivec2.h:232](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L232) · [ivec2.h:241](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L241)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e7556832d441832a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_divs`](../../docs/core_catalog/bindings/math.lm2#L15316)

  div vector with scalar: d = v / s

  **Call shape [`glm_ivec2_divs`](../../docs/core_catalog/bindings/math.lm2#L15316):**

  ```lm2
  math\linear\cglm\ivec2_divs(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec2.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-255)

  Source: [ivec2.h:246](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L246) · [ivec2.h:255](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L255)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7cbc7ae29bee6e01).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_dot`](../../docs/core_catalog/bindings/math.lm2#L10731)

  ivec2 dot product

  **Result:** dot product

  **Call shape [`glm_ivec2_dot`](../../docs/core_catalog/bindings/math.lm2#L10731):**

  ```lm2
  math\linear\cglm\ivec2_dot(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec2.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-128)

  Source: [ivec2.h:118](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L118) · [ivec2.h:128](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L128)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bbd7383ce32b8f69).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Dot product](https://en.wikipedia.org/wiki/Dot_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_eq`](../../docs/core_catalog/bindings/math.lm2#L15122)

  check if vector is equal to value

  **Call shape [`glm_ivec2_eq`](../../docs/core_catalog/bindings/math.lm2#L15122):**

  ```lm2
  math\linear\cglm\ivec2_eq(input_v input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec2.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-580)

  Source: [ivec2.h:572](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L572) · [ivec2.h:580](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L580)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c204324e3cc14bcf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L10665)

  check if vector is equal to another

  **Call shape [`glm_ivec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L10665):**

  ```lm2
  math\linear\cglm\ivec2_eqv(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec2.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-592)

  Source: [ivec2.h:584](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L584) · [ivec2.h:592](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L592)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cbfcd71271582377).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_fill`](../../docs/core_catalog/bindings/math.lm2#L15150)

  fill a vector with specified value

  **Call shape [`glm_ivec2_fill`](../../docs/core_catalog/bindings/math.lm2#L15150):**

  ```lm2
  math\linear\cglm\ivec2_fill(input_v input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec2.h:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-568)

  Source: [ivec2.h:560](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L560) · [ivec2.h:568](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L568)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1256b484423f7f99).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L10540)

  add maximum of vector [a] and vector [b] to vector [dest]

  **Call shape [`glm_ivec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L10540):**

  ```lm2
  math\linear\cglm\ivec2_maxadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec2.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-381)

  Source: [ivec2.h:370](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L370) · [ivec2.h:381](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6066dae70e6b4b93).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L10548)

  subtract maximum of vector [a] and vector [b] from vector [dest]

  **Call shape [`glm_ivec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L10548):**

  ```lm2
  math\linear\cglm\ivec2_maxsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec2.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-509)

  Source: [ivec2.h:498](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L498) · [ivec2.h:509](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L509)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1f5c1809f98e3fa4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L10556)

  set each member of dest to greater of vector a and b

  **Call shape [`glm_ivec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L10556):**

  ```lm2
  math\linear\cglm\ivec2_maxv(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec2.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-606)

  Source: [ivec2.h:597](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L597) · [ivec2.h:606](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L606)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4c2c73d28ae29fac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L10564)

  add minimum of vector [a] and vector [b] to vector [dest]

  **Call shape [`glm_ivec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L10564):**

  ```lm2
  math\linear\cglm\ivec2_minadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec2.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-397)

  Source: [ivec2.h:386](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L386) · [ivec2.h:397](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L397)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_41eaeff61065f25f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L10572)

  subtract minimum of vector [a] and vector [b] from vector [dest]

  **Call shape [`glm_ivec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L10572):**

  ```lm2
  math\linear\cglm\ivec2_minsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec2.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-525)

  Source: [ivec2.h:514](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L514) · [ivec2.h:525](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L525)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d28f5bb319fa2d6e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_minv`](../../docs/core_catalog/bindings/math.lm2#L10580)

  set each member of dest to lesser of vector a and b

  **Call shape [`glm_ivec2_minv`](../../docs/core_catalog/bindings/math.lm2#L10580):**

  ```lm2
  math\linear\cglm\ivec2_minv(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec2.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-620)

  Source: [ivec2.h:611](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L611) · [ivec2.h:620](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L620)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_11a99095528e59ab).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_mod`](../../docs/core_catalog/bindings/math.lm2#L10588)

  mod vector with another component-wise modulo: d = a % b

  **Call shape [`glm_ivec2_mod`](../../docs/core_catalog/bindings/math.lm2#L10588):**

  ```lm2
  math\linear\cglm\ivec2_mod(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec2.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-269)

  Source: [ivec2.h:260](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L260) · [ivec2.h:269](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L269)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1fa03c15516340f3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_mul`](../../docs/core_catalog/bindings/math.lm2#L10596)

  multiply vector [a] with vector [b] and store result in [dest]

  **Call shape [`glm_ivec2_mul`](../../docs/core_catalog/bindings/math.lm2#L10596):**

  ```lm2
  math\linear\cglm\ivec2_mul(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec2.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-213)

  Source: [ivec2.h:204](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L204) · [ivec2.h:213](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L213)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9adc18c63aaed0a0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L10604)

  multiply vector [a] with vector [b] and add result to [dest]

  **Call shape [`glm_ivec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L10604):**

  ```lm2
  math\linear\cglm\ivec2_muladd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec2.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-349)

  Source: [ivec2.h:338](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L338) · [ivec2.h:349](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L349)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6ad72fadc9cfe2df).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L15243)

  multiply vector [a] with scalar [s] and add result to [dest]

  **Call shape [`glm_ivec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L15243):**

  ```lm2
  math\linear\cglm\ivec2_muladds(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec2.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-365)

  Source: [ivec2.h:354](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L354) · [ivec2.h:365](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L365)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3bb266e3ba71c902).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L10612)

  multiply vector [a] and vector [b] and subtract the result from [dest]

  **Call shape [`glm_ivec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L10612):**

  ```lm2
  math\linear\cglm\ivec2_mulsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec2.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-477)

  Source: [ivec2.h:466](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L466) · [ivec2.h:477](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L477)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_923b897375134df5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L15251)

  multiply vector [a] with scalar [s] and subtract the result from [dest]

  **Call shape [`glm_ivec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L15251):**

  ```lm2
  math\linear\cglm\ivec2_mulsubs(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec2.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-493)

  Source: [ivec2.h:482](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L482) · [ivec2.h:493](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L493)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_35a10e0c239c45fb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_one`](../../docs/core_catalog/bindings/math.lm2#L10778)

  set all members of [v] to one

  **Call shape [`glm_ivec2_one`](../../docs/core_catalog/bindings/math.lm2#L10778):**

  ```lm2
  math\linear\cglm\ivec2_one(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec2.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-114)

  Source: [ivec2.h:107](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L107) · [ivec2.h:114](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_326ff72bd56f6008).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_print`](../../docs/core_catalog/bindings/math.lm2#L15109)

  **Call shape [`glm_ivec2_print`](../../docs/core_catalog/bindings/math.lm2#L15109):**

  ```lm2
  math\linear\cglm\ivec2_print(input_vec input_ostream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [io.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-349)

  Source: [io.h:349](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/io.h#L349) · [io.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/io.h#L349)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3651fe38bc869034).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_scale`](../../docs/core_catalog/bindings/math.lm2#L15324)

  multiply vector [a] with scalar s and store result in [dest]

  **Call shape [`glm_ivec2_scale`](../../docs/core_catalog/bindings/math.lm2#L15324):**

  ```lm2
  math\linear\cglm\ivec2_scale(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec2.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-227)

  Source: [ivec2.h:218](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L218) · [ivec2.h:227](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L227)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2372f2257055a54d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_sub`](../../docs/core_catalog/bindings/math.lm2#L10620)

  subtract vector [b] from vector [a] and store result in [dest]

  **Call shape [`glm_ivec2_sub`](../../docs/core_catalog/bindings/math.lm2#L10620):**

  ```lm2
  math\linear\cglm\ivec2_sub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec2.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-185)

  Source: [ivec2.h:176](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L176) · [ivec2.h:185](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L185)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_31f3cb8016c420b8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L10628)

  subtract vector [a] from vector [b] and add result to [dest]

  **Call shape [`glm_ivec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L10628):**

  ```lm2
  math\linear\cglm\ivec2_subadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec2.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-317)

  Source: [ivec2.h:306](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L306) · [ivec2.h:317](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L317)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b7ae2ae386191809).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_subadds`](../../docs/core_catalog/bindings/math.lm2#L15259)

  subtract scalar [s] from vector [a] and add result to [dest]

  **Call shape [`glm_ivec2_subadds`](../../docs/core_catalog/bindings/math.lm2#L15259):**

  ```lm2
  math\linear\cglm\ivec2_subadds(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec2.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-333)

  Source: [ivec2.h:322](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L322) · [ivec2.h:333](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L333)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_097a0a523bfe7c58).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_subs`](../../docs/core_catalog/bindings/math.lm2#L15332)

  subtract scalar s from vector [v] and store result in [dest]

  **Call shape [`glm_ivec2_subs`](../../docs/core_catalog/bindings/math.lm2#L15332):**

  ```lm2
  math\linear\cglm\ivec2_subs(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec2.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-199)

  Source: [ivec2.h:190](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L190) · [ivec2.h:199](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L199)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_eee87348465f8b1b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L10636)

  subtract vector [a] from vector [b] and subtract result from [dest]

  **Call shape [`glm_ivec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L10636):**

  ```lm2
  math\linear\cglm\ivec2_subsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec2.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-413)

  Source: [ivec2.h:402](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L402) · [ivec2.h:413](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L413)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_18e2112b4c12470c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_subsubs`](../../docs/core_catalog/bindings/math.lm2#L15267)

  subtract scalar [s] from vector [a] and subtract result from [dest]

  **Call shape [`glm_ivec2_subsubs`](../../docs/core_catalog/bindings/math.lm2#L15267):**

  ```lm2
  math\linear\cglm\ivec2_subsubs(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec2.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-429)

  Source: [ivec2.h:418](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L418) · [ivec2.h:429](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L429)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2068944cfe82280b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec2_zero`](../../docs/core_catalog/bindings/math.lm2#L10784)

  set all members of [v] to zero

  **Call shape [`glm_ivec2_zero`](../../docs/core_catalog/bindings/math.lm2#L10784):**

  ```lm2
  math\linear\cglm\ivec2_zero(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec2.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=en#line-103)

  Source: [ivec2.h:96](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L96) · [ivec2.h:103](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec2.h#L103)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_32d9ca6681b1d81f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

<a id="family-iv3"></a>
### Three-component integer vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v` | Input vectors of 3 integer components (`ivec3`); array `clamp` modifies it in place, while `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |

- [`math\linear\ivec3`](../../docs/core_catalog/bindings/math.lm2#L16130)

  init ivec3 using ivec4

  **Call shape [`glm_ivec3`](../../docs/core_catalog/bindings/math.lm2#L16130):**

  ```lm2
  math\linear\cglm\ivec3(input_v4 input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec3.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-79)

  Source: [ivec3.h:71](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L71) · [ivec3.h:79](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L79)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0ea4629b008bbd46).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_abs`](../../docs/core_catalog/bindings/math.lm2#L11396)

  absolute value of v

  **Call shape [`glm_ivec3_abs`](../../docs/core_catalog/bindings/math.lm2#L11396):**

  ```lm2
  math\linear\cglm\ivec3_abs(input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec3.h:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-707)

  Source: [ivec3.h:699](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L699) · [ivec3.h:707](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L707)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e76fdd31feb5a723).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_add`](../../docs/core_catalog/bindings/math.lm2#L11159)

  add vector [a] to vector [b] and store result in [dest]

  **Call shape [`glm_ivec3_add`](../../docs/core_catalog/bindings/math.lm2#L11159):**

  ```lm2
  math\linear\cglm\ivec3_add(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec3.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-175)

  Source: [ivec3.h:166](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L166) · [ivec3.h:175](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6333e127491c9d2b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L11167)

  add vector [a] with vector [b] and add result to vector [dest]

  **Call shape [`glm_ivec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L11167):**

  ```lm2
  math\linear\cglm\ivec3_addadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec3.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-314)

  Source: [ivec3.h:303](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L303) · [ivec3.h:314](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L314)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6b1971be0e2c05c7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_addadds`](../../docs/core_catalog/bindings/math.lm2#L15628)

  add scalar [s] onto vector [a] and add result to vector [dest]

  **Call shape [`glm_ivec3_addadds`](../../docs/core_catalog/bindings/math.lm2#L15628):**

  ```lm2
  math\linear\cglm\ivec3_addadds(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec3.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-331)

  Source: [ivec3.h:320](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L320) · [ivec3.h:331](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L331)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_eba3cd3391e0eb6e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_adds`](../../docs/core_catalog/bindings/math.lm2#L15709)

  add scalar s to vector [v] and store result in [dest]

  **Call shape [`glm_ivec3_adds`](../../docs/core_catalog/bindings/math.lm2#L15709):**

  ```lm2
  math\linear\cglm\ivec3_adds(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec3.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-190)

  Source: [ivec3.h:181](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L181) · [ivec3.h:190](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L190)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7171d61dd77e5fbb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L11175)

  add vector [a] to vector [b] and subtract the result from [dest]

  **Call shape [`glm_ivec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L11175):**

  ```lm2
  math\linear\cglm\ivec3_addsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec3.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-484)

  Source: [ivec3.h:473](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L473) · [ivec3.h:484](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L484)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7060b285e2a81845).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_addsubs`](../../docs/core_catalog/bindings/math.lm2#L15636)

  add scalar [s] to vector [a] and subtract the result from [dest]

  **Call shape [`glm_ivec3_addsubs`](../../docs/core_catalog/bindings/math.lm2#L15636):**

  ```lm2
  math\linear\cglm\ivec3_addsubs(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec3.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-501)

  Source: [ivec3.h:490](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L490) · [ivec3.h:501](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L501)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_20d94f16b57064a2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L15572)

  clamp each member of [v] between minVal and maxVal (inclusive)

  **Call shape [`glm_ivec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L15572):**

  ```lm2
  math\linear\cglm\ivec3_clamp(input_v input_minVal input_maxVal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec3.h:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-682)

  Source: [ivec3.h:673](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L673) · [ivec3.h:682](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L682)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_716f2f9136df255e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_copy`](../../docs/core_catalog/bindings/math.lm2#L11304)

  copy all members of [a] to [dest]

  **Call shape [`glm_ivec3_copy`](../../docs/core_catalog/bindings/math.lm2#L11304):**

  ```lm2
  math\linear\cglm\ivec3_copy(input_a input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec3.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-93)

  Source: [ivec3.h:85](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L85) · [ivec3.h:93](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L93)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b31a6244c3d16522).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_distance`](../../docs/core_catalog/bindings/math.lm2#L11335)

  distance between two vectors

  **Result:** returns distance

  **Call shape [`glm_ivec3_distance`](../../docs/core_catalog/bindings/math.lm2#L11335):**

  ```lm2
  math\linear\cglm\ivec3_distance(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec3.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-601)

  Source: [ivec3.h:592](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L592) · [ivec3.h:601](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L601)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7eb37bb20dba91d6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L11360)

  squared distance between two vectors

  **Result:** returns squared distance (distance * distance)

  **Call shape [`glm_ivec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L11360):**

  ```lm2
  math\linear\cglm\ivec3_distance2(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec3.h:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-584)

  Source: [ivec3.h:575](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L575) · [ivec3.h:584](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L584)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bac5aaa0065f568f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_div`](../../docs/core_catalog/bindings/math.lm2#L11183)

  div vector with another component-wise division: d = a / b

  **Call shape [`glm_ivec3_div`](../../docs/core_catalog/bindings/math.lm2#L11183):**

  ```lm2
  math\linear\cglm\ivec3_div(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec3.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-265)

  Source: [ivec3.h:256](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L256) · [ivec3.h:265](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L265)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f73f04d06ab6ecd4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_divs`](../../docs/core_catalog/bindings/math.lm2#L15717)

  div vector with scalar: d = v / s

  **Call shape [`glm_ivec3_divs`](../../docs/core_catalog/bindings/math.lm2#L15717):**

  ```lm2
  math\linear\cglm\ivec3_divs(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec3.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-280)

  Source: [ivec3.h:271](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L271) · [ivec3.h:280](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L280)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c529f2855e42b39f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_dot`](../../docs/core_catalog/bindings/math.lm2#L11368)

  ivec3 dot product

  **Result:** dot product

  **Call shape [`glm_ivec3_dot`](../../docs/core_catalog/bindings/math.lm2#L11368):**

  ```lm2
  math\linear\cglm\ivec3_dot(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec3.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-131)

  Source: [ivec3.h:121](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L121) · [ivec3.h:131](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9aee21e673a1bc4b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Dot product](https://en.wikipedia.org/wiki/Dot_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_eq`](../../docs/core_catalog/bindings/math.lm2#L15523)

  check if vector is equal to value

  **Call shape [`glm_ivec3_eq`](../../docs/core_catalog/bindings/math.lm2#L15523):**

  ```lm2
  math\linear\cglm\ivec3_eq(input_v input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec3.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-625)

  Source: [ivec3.h:617](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L617) · [ivec3.h:625](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L625)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d40785b278c850fe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L11316)

  check if vector is equal to another

  **Call shape [`glm_ivec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L11316):**

  ```lm2
  math\linear\cglm\ivec3_eqv(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec3.h:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-637)

  Source: [ivec3.h:629](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L629) · [ivec3.h:637](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L637)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5c502d34ce941ebe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_fill`](../../docs/core_catalog/bindings/math.lm2#L15551)

  fill a vector with specified value

  **Call shape [`glm_ivec3_fill`](../../docs/core_catalog/bindings/math.lm2#L15551):**

  ```lm2
  math\linear\cglm\ivec3_fill(input_v input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec3.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-613)

  Source: [ivec3.h:605](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L605) · [ivec3.h:613](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L613)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9eb187898786cb59).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L11191)

  add maximum of vector [a] and vector [b] to vector [dest]

  **Call shape [`glm_ivec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L11191):**

  ```lm2
  math\linear\cglm\ivec3_maxadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec3.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-416)

  Source: [ivec3.h:405](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L405) · [ivec3.h:416](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L416)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_860eb00e06469abf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L11199)

  subtract maximum of vector [a] and vector [b] from vector [dest]

  **Call shape [`glm_ivec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L11199):**

  ```lm2
  math\linear\cglm\ivec3_maxsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec3.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-552)

  Source: [ivec3.h:541](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L541) · [ivec3.h:552](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L552)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d211c917c0edf1a6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L11207)

  set each member of dest to greater of vector a and b

  **Call shape [`glm_ivec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L11207):**

  ```lm2
  math\linear\cglm\ivec3_maxv(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec3.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-652)

  Source: [ivec3.h:643](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L643) · [ivec3.h:652](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L652)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f246f51f20e7d322).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L11215)

  add minimum of vector [a] and vector [b] to vector [dest]

  **Call shape [`glm_ivec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L11215):**

  ```lm2
  math\linear\cglm\ivec3_minadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec3.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-433)

  Source: [ivec3.h:422](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L422) · [ivec3.h:433](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L433)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_332ed961106cfbf3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L11223)

  subtract minimum of vector [a] and vector [b] from vector [dest]

  **Call shape [`glm_ivec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L11223):**

  ```lm2
  math\linear\cglm\ivec3_minsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec3.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-569)

  Source: [ivec3.h:558](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L558) · [ivec3.h:569](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L569)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7cb1115ae831ccd3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_minv`](../../docs/core_catalog/bindings/math.lm2#L11231)

  set each member of dest to lesser of vector a and b

  **Call shape [`glm_ivec3_minv`](../../docs/core_catalog/bindings/math.lm2#L11231):**

  ```lm2
  math\linear\cglm\ivec3_minv(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec3.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-667)

  Source: [ivec3.h:658](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L658) · [ivec3.h:667](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L667)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f0a081dd80f6fa85).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_mod`](../../docs/core_catalog/bindings/math.lm2#L11239)

  Element-wise modulo operation on ivec3 vectors: dest = a % b

  **Call shape [`glm_ivec3_mod`](../../docs/core_catalog/bindings/math.lm2#L11239):**

  ```lm2
  math\linear\cglm\ivec3_mod(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec3.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-297)

  Source: [ivec3.h:286](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L286) · [ivec3.h:297](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L297)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_00c347d3c173b10d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_mul`](../../docs/core_catalog/bindings/math.lm2#L11247)

  multiply vector [a] with vector [b] and store result in [dest]

  **Call shape [`glm_ivec3_mul`](../../docs/core_catalog/bindings/math.lm2#L11247):**

  ```lm2
  math\linear\cglm\ivec3_mul(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec3.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-235)

  Source: [ivec3.h:226](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L226) · [ivec3.h:235](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L235)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d20cff28cc384a9f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L11255)

  multiply vector [a] with vector [b] and add result to [dest]

  **Call shape [`glm_ivec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L11255):**

  ```lm2
  math\linear\cglm\ivec3_muladd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec3.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-382)

  Source: [ivec3.h:371](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L371) · [ivec3.h:382](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L382)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fbef0625e02af51b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L15644)

  multiply vector [a] with scalar [s] and add result to [dest]

  **Call shape [`glm_ivec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L15644):**

  ```lm2
  math\linear\cglm\ivec3_muladds(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec3.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-399)

  Source: [ivec3.h:388](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L388) · [ivec3.h:399](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L399)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6aa7c2d128f861e0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L11263)

  multiply vector [a] and vector [b] and subtract the result from [dest]

  **Call shape [`glm_ivec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L11263):**

  ```lm2
  math\linear\cglm\ivec3_mulsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec3.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-518)

  Source: [ivec3.h:507](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L507) · [ivec3.h:518](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L518)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_66075354957bb1b3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L15652)

  multiply vector [a] with scalar [s] and subtract the result from [dest]

  **Call shape [`glm_ivec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L15652):**

  ```lm2
  math\linear\cglm\ivec3_mulsubs(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec3.h:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-535)

  Source: [ivec3.h:524](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L524) · [ivec3.h:535](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L535)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7eee04e2fcd7ba14).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_norm`](../../docs/core_catalog/bindings/math.lm2#L11417)

  euclidean norm (magnitude), also called L2 norm this will give magnitude of vector in euclidean space

  **Result:** norm

  **Call shape [`glm_ivec3_norm`](../../docs/core_catalog/bindings/math.lm2#L11417):**

  ```lm2
  math\linear\cglm\ivec3_norm(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec3.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-162)

  Source: [ivec3.h:152](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L152) · [ivec3.h:162](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L162)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7b8a3b71460854ec).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L11424)

  norm * norm (magnitude) of vec

  **Result:** norm * norm

  **Call shape [`glm_ivec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L11424):**

  ```lm2
  math\linear\cglm\ivec3_norm2(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec3.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-148)

  Source: [ivec3.h:135](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L135) · [ivec3.h:148](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L148)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f745c705d963c51f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_one`](../../docs/core_catalog/bindings/math.lm2#L11443)

  set all members of [v] to one

  **Call shape [`glm_ivec3_one`](../../docs/core_catalog/bindings/math.lm2#L11443):**

  ```lm2
  math\linear\cglm\ivec3_one(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec3.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-117)

  Source: [ivec3.h:110](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L110) · [ivec3.h:117](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L117)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8fe8a99a78a9d81b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_print`](../../docs/core_catalog/bindings/math.lm2#L15510)

  **Call shape [`glm_ivec3_print`](../../docs/core_catalog/bindings/math.lm2#L15510):**

  ```lm2
  math\linear\cglm\ivec3_print(input_vec input_ostream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [io.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-309)

  Source: [io.h:309](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/io.h#L309) · [io.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/io.h#L309)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ec03bd9128410dbc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_scale`](../../docs/core_catalog/bindings/math.lm2#L15725)

  multiply vector [a] with scalar s and store result in [dest]

  **Call shape [`glm_ivec3_scale`](../../docs/core_catalog/bindings/math.lm2#L15725):**

  ```lm2
  math\linear\cglm\ivec3_scale(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec3.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-250)

  Source: [ivec3.h:241](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L241) · [ivec3.h:250](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L250)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fca18ee1ab7b7ae5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_sub`](../../docs/core_catalog/bindings/math.lm2#L11271)

  subtract vector [b] from vector [a] and store result in [dest]

  **Call shape [`glm_ivec3_sub`](../../docs/core_catalog/bindings/math.lm2#L11271):**

  ```lm2
  math\linear\cglm\ivec3_sub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec3.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-205)

  Source: [ivec3.h:196](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L196) · [ivec3.h:205](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L205)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b7f00bd5431d8a9e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L11279)

  subtract vector [a] from vector [b] and add result to [dest]

  **Call shape [`glm_ivec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L11279):**

  ```lm2
  math\linear\cglm\ivec3_subadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec3.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-348)

  Source: [ivec3.h:337](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L337) · [ivec3.h:348](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L348)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_106465eb7602c8fd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_subadds`](../../docs/core_catalog/bindings/math.lm2#L15660)

  subtract scalar [s] from vector [a] and add result to [dest]

  **Call shape [`glm_ivec3_subadds`](../../docs/core_catalog/bindings/math.lm2#L15660):**

  ```lm2
  math\linear\cglm\ivec3_subadds(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec3.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-365)

  Source: [ivec3.h:354](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L354) · [ivec3.h:365](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L365)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4185b1021f83f22d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_subs`](../../docs/core_catalog/bindings/math.lm2#L15733)

  subtract scalar s from vector [v] and store result in [dest]

  **Call shape [`glm_ivec3_subs`](../../docs/core_catalog/bindings/math.lm2#L15733):**

  ```lm2
  math\linear\cglm\ivec3_subs(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec3.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-220)

  Source: [ivec3.h:211](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L211) · [ivec3.h:220](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L220)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bb9c94bc047110a2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L11287)

  subtract vector [a] from vector [b] and subtract result from [dest]

  **Call shape [`glm_ivec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L11287):**

  ```lm2
  math\linear\cglm\ivec3_subsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec3.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-450)

  Source: [ivec3.h:439](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L439) · [ivec3.h:450](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L450)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_08e5ba41cfac1180).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_subsubs`](../../docs/core_catalog/bindings/math.lm2#L15668)

  subtract scalar [s] from vector [a] and subtract result from [dest]

  **Call shape [`glm_ivec3_subsubs`](../../docs/core_catalog/bindings/math.lm2#L15668):**

  ```lm2
  math\linear\cglm\ivec3_subsubs(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec3.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-467)

  Source: [ivec3.h:456](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L456) · [ivec3.h:467](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L467)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_eac7c2f622ab7845).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec3_zero`](../../docs/core_catalog/bindings/math.lm2#L11449)

  set all members of [v] to zero

  **Call shape [`glm_ivec3_zero`](../../docs/core_catalog/bindings/math.lm2#L11449):**

  ```lm2
  math\linear\cglm\ivec3_zero(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec3.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=en#line-106)

  Source: [ivec3.h:99](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L99) · [ivec3.h:106](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec3.h#L106)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a4d3428cc4044c8d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

<a id="family-iv4"></a>
### Four-component integer vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v` | Input vectors of 4 integer components (`ivec4`); array `clamp` modifies it in place, while `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |

- [`math\linear\ivec4`](../../docs/core_catalog/bindings/math.lm2#L15754)

  init ivec4 using ivec3

  **Call shape [`glm_ivec4`](../../docs/core_catalog/bindings/math.lm2#L15754):**

  ```lm2
  math\linear\cglm\ivec4(input_v3 input_last input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec4.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-71)

  Source: [ivec4.h:62](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L62) · [ivec4.h:71](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_acea7d827a5919b5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_abs`](../../docs/core_catalog/bindings/math.lm2#L12001)

  absolute value of v

  **Call shape [`glm_ivec4_abs`](../../docs/core_catalog/bindings/math.lm2#L12001):**

  ```lm2
  math\linear\cglm\ivec4_abs(input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec4.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-601)

  Source: [ivec4.h:593](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L593) · [ivec4.h:601](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L601)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1843fa4e4c99c36c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_add`](../../docs/core_catalog/bindings/math.lm2#L11817)

  add vector [a] to vector [b] and store result in [dest]

  **Call shape [`glm_ivec4_add`](../../docs/core_catalog/bindings/math.lm2#L11817):**

  ```lm2
  math\linear\cglm\ivec4_add(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec4.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-124)

  Source: [ivec4.h:115](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L115) · [ivec4.h:124](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L124)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e61a104db4653919).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L11825)

  add vector [a] with vector [b] and add result to vector [dest]

  **Call shape [`glm_ivec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L11825):**

  ```lm2
  math\linear\cglm\ivec4_addadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec4.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-222)

  Source: [ivec4.h:211](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L211) · [ivec4.h:222](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L222)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_204d733b80ed920b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_addadds`](../../docs/core_catalog/bindings/math.lm2#L16022)

  add scalar [s] onto vector [a] and add result to vector [dest]

  **Call shape [`glm_ivec4_addadds`](../../docs/core_catalog/bindings/math.lm2#L16022):**

  ```lm2
  math\linear\cglm\ivec4_addadds(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec4.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-240)

  Source: [ivec4.h:229](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L229) · [ivec4.h:240](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L240)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f54b61fb1f3cc85c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_adds`](../../docs/core_catalog/bindings/math.lm2#L16096)

  add scalar s to vector [v] and store result in [dest]

  **Call shape [`glm_ivec4_adds`](../../docs/core_catalog/bindings/math.lm2#L16096):**

  ```lm2
  math\linear\cglm\ivec4_adds(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec4.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-140)

  Source: [ivec4.h:131](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L131) · [ivec4.h:140](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7a6fd84797a4533f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L11833)

  add vector [a] to vector [b] and subtract the result from [dest]

  **Call shape [`glm_ivec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L11833):**

  ```lm2
  math\linear\cglm\ivec4_addsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec4.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-402)

  Source: [ivec4.h:391](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L391) · [ivec4.h:402](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L402)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a8133f8d9db25652).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_addsubs`](../../docs/core_catalog/bindings/math.lm2#L16030)

  add scalar [s] to vector [a] and subtract the result from [dest]

  **Call shape [`glm_ivec4_addsubs`](../../docs/core_catalog/bindings/math.lm2#L16030):**

  ```lm2
  math\linear\cglm\ivec4_addsubs(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec4.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-420)

  Source: [ivec4.h:409](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L409) · [ivec4.h:420](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L420)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_00c35b36a9b49c3c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L15966)

  clamp each member of [v] between minVal and maxVal (inclusive)

  **Call shape [`glm_ivec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L15966):**

  ```lm2
  math\linear\cglm\ivec4_clamp(input_v input_minVal input_maxVal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec4.h:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-571)

  Source: [ivec4.h:562](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L562) · [ivec4.h:571](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L571)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ebc145abeb5fe912).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_copy`](../../docs/core_catalog/bindings/math.lm2#L11946)

  copy all members of [a] to [dest]

  **Call shape [`glm_ivec4_copy`](../../docs/core_catalog/bindings/math.lm2#L11946):**

  ```lm2
  math\linear\cglm\ivec4_copy(input_a input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec4.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-86)

  Source: [ivec4.h:78](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L78) · [ivec4.h:86](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7eaea3117288b2f5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_distance`](../../docs/core_catalog/bindings/math.lm2#L11965)

  distance between two vectors

  **Result:** returns distance

  **Call shape [`glm_ivec4_distance`](../../docs/core_catalog/bindings/math.lm2#L11965):**

  ```lm2
  math\linear\cglm\ivec4_distance(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec4.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-526)

  Source: [ivec4.h:517](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L517) · [ivec4.h:526](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L526)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f9eb8dcdc35706b4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L11984)

  squared distance between two vectors

  **Result:** returns squared distance (distance * distance)

  **Call shape [`glm_ivec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L11984):**

  ```lm2
  math\linear\cglm\ivec4_distance2(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec4.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-508)

  Source: [ivec4.h:499](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L499) · [ivec4.h:508](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L508)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c1aa4ddfee64e75d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L11841)

  add maximum of vector [a] and vector [b] to vector [dest]

  **Call shape [`glm_ivec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L11841):**

  ```lm2
  math\linear\cglm\ivec4_maxadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec4.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-330)

  Source: [ivec4.h:319](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L319) · [ivec4.h:330](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L330)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a8a561c1e0ba023a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L11849)

  subtract maximum of vector [a] and vector [b] from vector [dest]

  **Call shape [`glm_ivec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L11849):**

  ```lm2
  math\linear\cglm\ivec4_maxsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec4.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-474)

  Source: [ivec4.h:463](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L463) · [ivec4.h:474](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L474)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_26b1855cece213b5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L11857)

  set each member of dest to greater of vector a and b

  **Call shape [`glm_ivec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L11857):**

  ```lm2
  math\linear\cglm\ivec4_maxv(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec4.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-539)

  Source: [ivec4.h:530](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L530) · [ivec4.h:539](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L539)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9f180399108fcb79).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L11865)

  add minimum of vector [a] and vector [b] to vector [dest]

  **Call shape [`glm_ivec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L11865):**

  ```lm2
  math\linear\cglm\ivec4_minadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec4.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-348)

  Source: [ivec4.h:337](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L337) · [ivec4.h:348](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L348)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fb36bdee07c4d64d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L11873)

  subtract minimum of vector [a] and vector [b] from vector [dest]

  **Call shape [`glm_ivec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L11873):**

  ```lm2
  math\linear\cglm\ivec4_minsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec4.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-492)

  Source: [ivec4.h:481](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L481) · [ivec4.h:492](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L492)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_04bd76197bea806a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_minv`](../../docs/core_catalog/bindings/math.lm2#L11881)

  set each member of dest to lesser of vector a and b

  **Call shape [`glm_ivec4_minv`](../../docs/core_catalog/bindings/math.lm2#L11881):**

  ```lm2
  math\linear\cglm\ivec4_minv(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec4.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-555)

  Source: [ivec4.h:546](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L546) · [ivec4.h:555](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L555)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ef1835e47bef66ff).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_mul`](../../docs/core_catalog/bindings/math.lm2#L11889)

  multiply vector [a] with vector [b] and store result in [dest]

  **Call shape [`glm_ivec4_mul`](../../docs/core_catalog/bindings/math.lm2#L11889):**

  ```lm2
  math\linear\cglm\ivec4_mul(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec4.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-188)

  Source: [ivec4.h:179](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L179) · [ivec4.h:188](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L188)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_162d608a37e454f5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L11897)

  multiply vector [a] with vector [b] and add result to [dest]

  **Call shape [`glm_ivec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L11897):**

  ```lm2
  math\linear\cglm\ivec4_muladd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec4.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-294)

  Source: [ivec4.h:283](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L283) · [ivec4.h:294](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L294)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c8ebc65d21e1f5fd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L16038)

  multiply vector [a] with scalar [s] and add result to [dest]

  **Call shape [`glm_ivec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L16038):**

  ```lm2
  math\linear\cglm\ivec4_muladds(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec4.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-312)

  Source: [ivec4.h:301](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L301) · [ivec4.h:312](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L312)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d5d61f0b0a391dfe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L11905)

  multiply vector [a] and vector [b] and subtract the result from [dest]

  **Call shape [`glm_ivec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L11905):**

  ```lm2
  math\linear\cglm\ivec4_mulsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec4.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-438)

  Source: [ivec4.h:427](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L427) · [ivec4.h:438](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L438)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c8e0688d1ee8dfa1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L16046)

  multiply vector [a] with scalar [s] and subtract the result from [dest]

  **Call shape [`glm_ivec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L16046):**

  ```lm2
  math\linear\cglm\ivec4_mulsubs(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec4.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-456)

  Source: [ivec4.h:445](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L445) · [ivec4.h:456](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L456)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f5155b973083b486).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_one`](../../docs/core_catalog/bindings/math.lm2#L12020)

  set all members of [v] to one

  **Call shape [`glm_ivec4_one`](../../docs/core_catalog/bindings/math.lm2#L12020):**

  ```lm2
  math\linear\cglm\ivec4_one(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec4.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-111)

  Source: [ivec4.h:104](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L104) · [ivec4.h:111](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L111)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_466cd8b3ee34ba2e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_print`](../../docs/core_catalog/bindings/math.lm2#L15945)

  **Call shape [`glm_ivec4_print`](../../docs/core_catalog/bindings/math.lm2#L15945):**

  ```lm2
  math\linear\cglm\ivec4_print(input_vec input_ostream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [io.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-269)

  Source: [io.h:269](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/io.h#L269) · [io.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/io.h#L269)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4a96c8a9760d93d8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_scale`](../../docs/core_catalog/bindings/math.lm2#L16104)

  multiply vector [a] with scalar s and store result in [dest]

  **Call shape [`glm_ivec4_scale`](../../docs/core_catalog/bindings/math.lm2#L16104):**

  ```lm2
  math\linear\cglm\ivec4_scale(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec4.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-204)

  Source: [ivec4.h:195](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L195) · [ivec4.h:204](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L204)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_95befbe790832486).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_sub`](../../docs/core_catalog/bindings/math.lm2#L11913)

  subtract vector [b] from vector [a] and store result in [dest]

  **Call shape [`glm_ivec4_sub`](../../docs/core_catalog/bindings/math.lm2#L11913):**

  ```lm2
  math\linear\cglm\ivec4_sub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec4.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-156)

  Source: [ivec4.h:147](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L147) · [ivec4.h:156](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L156)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_785299f87000ce49).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L11921)

  subtract vector [a] from vector [b] and add result to [dest]

  **Call shape [`glm_ivec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L11921):**

  ```lm2
  math\linear\cglm\ivec4_subadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec4.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-258)

  Source: [ivec4.h:247](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L247) · [ivec4.h:258](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L258)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3f5e88a88975a92b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_subadds`](../../docs/core_catalog/bindings/math.lm2#L16054)

  subtract scalar [s] from vector [a] and add result to [dest]

  **Call shape [`glm_ivec4_subadds`](../../docs/core_catalog/bindings/math.lm2#L16054):**

  ```lm2
  math\linear\cglm\ivec4_subadds(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec4.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-276)

  Source: [ivec4.h:265](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L265) · [ivec4.h:276](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L276)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a78eb4016c1ed281).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_subs`](../../docs/core_catalog/bindings/math.lm2#L16112)

  subtract scalar s from vector [v] and store result in [dest]

  **Call shape [`glm_ivec4_subs`](../../docs/core_catalog/bindings/math.lm2#L16112):**

  ```lm2
  math\linear\cglm\ivec4_subs(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec4.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-172)

  Source: [ivec4.h:163](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L163) · [ivec4.h:172](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L172)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ac4ac7194066c5c6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L11929)

  subtract vector [a] from vector [b] and subtract result from [dest]

  **Call shape [`glm_ivec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L11929):**

  ```lm2
  math\linear\cglm\ivec4_subsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec4.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-366)

  Source: [ivec4.h:355](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L355) · [ivec4.h:366](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L366)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e5b37a2cceaa4fd3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_subsubs`](../../docs/core_catalog/bindings/math.lm2#L16062)

  subtract scalar [s] from vector [a] and subtract result from [dest]

  **Call shape [`glm_ivec4_subsubs`](../../docs/core_catalog/bindings/math.lm2#L16062):**

  ```lm2
  math\linear\cglm\ivec4_subsubs(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec4.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-384)

  Source: [ivec4.h:373](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L373) · [ivec4.h:384](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L384)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4f81d0fea0116127).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ivec4_zero`](../../docs/core_catalog/bindings/math.lm2#L12026)

  set all members of [v] to zero

  **Call shape [`glm_ivec4_zero`](../../docs/core_catalog/bindings/math.lm2#L12026):**

  ```lm2
  math\linear\cglm\ivec4_zero(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ivec4.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=en#line-100)

  Source: [ivec4.h:93](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L93) · [ivec4.h:100](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ivec4.h#L100)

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

- [`math\linear\perlin_vec2`](../../docs/core_catalog/bindings/math.lm2#L25824)

  Classic perlin noise

  **Result:** perlin noise value

  **Call shape [`glm_perlin_vec2`](../../docs/core_catalog/bindings/math.lm2#L25824):**

  ```lm2
  math\linear\cglm\perlin_vec2(input_point)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [noise.h:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fnoise.h&lang=en#line-635)

  Source: [noise.h:627](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/noise.h#L627) · [noise.h:635](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/noise.h#L635)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7ff83dca358632db).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2`](../../docs/core_catalog/bindings/math.lm2#L14880)

  init vec2 using another vector

  **Call shape [`glm_vec2`](../../docs/core_catalog/bindings/math.lm2#L14880):**

  ```lm2
  math\linear\cglm\vec2(input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-86)

  Source: [vec2.h:78](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L78) · [vec2.h:86](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2b0d827d90cb424d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_abs`](../../docs/core_catalog/bindings/math.lm2#L25865)

  absolute value of v

  **Call shape [`glm_vec2_abs`](../../docs/core_catalog/bindings/math.lm2#L25865):**

  ```lm2
  math\linear\cglm\vec2_abs(input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2-ext.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-203)

  Source: [vec2-ext.h:195](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2-ext.h#L195) · [vec2-ext.h:203](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2-ext.h#L203)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4ea4abd893f7b841).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_add`](../../docs/core_catalog/bindings/math.lm2#L25506)

  add a vector to b vector store result in dest

  **Call shape [`glm_vec2_add`](../../docs/core_catalog/bindings/math.lm2#L25506):**

  ```lm2
  math\linear\cglm\vec2_add(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-196)

  Source: [vec2.h:187](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L187) · [vec2.h:196](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L196)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_796cab86fbac86c2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L25514)

  add two vectors and add result to sum

  **Call shape [`glm_vec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L25514):**

  ```lm2
  math\linear\cglm\vec2_addadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-331)

  Source: [vec2.h:320](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L320) · [vec2.h:331](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L331)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_21e3e73f734f7c1f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_adds`](../../docs/core_catalog/bindings/math.lm2#L20618)

  add scalar to v vector store result in dest (d = v + s)

  **Call shape [`glm_vec2_adds`](../../docs/core_catalog/bindings/math.lm2#L20618):**

  ```lm2
  math\linear\cglm\vec2_adds(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-210)

  Source: [vec2.h:201](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L201) · [vec2.h:210](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L210)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1fff91b822e3e2ba).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L25522)

  add two vectors and sub result to dest

  **Call shape [`glm_vec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L25522):**

  ```lm2
  math\linear\cglm\vec2_addsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-443)

  Source: [vec2.h:432](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L432) · [vec2.h:443](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L443)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_685945d35b2db017).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_center`](../../docs/core_catalog/bindings/math.lm2#L25530)

  find center point of two vector

  **Call shape [`glm_vec2_center`](../../docs/core_catalog/bindings/math.lm2#L25530):**

  ```lm2
  math\linear\cglm\vec2_center(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-612)

  Source: [vec2.h:603](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L603) · [vec2.h:612](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L612)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0950b036650b417a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L20487)

  clamp vector's individual members between min and max values

  **Call shape [`glm_vec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L20487):**

  ```lm2
  math\linear\cglm\vec2_clamp(input_v input_minval input_maxval)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-680)

  Source: [vec2.h:671](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L671) · [vec2.h:680](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L680)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7758e515a6a6037d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_complex_conjugate`](../../docs/core_catalog/bindings/math.lm2#L25673)

  treat the vector as a complex number and conjugate it as such.

  **Call shape [`glm_vec2_complex_conjugate`](../../docs/core_catalog/bindings/math.lm2#L25673):**

  ```lm2
  math\linear\cglm\vec2_complex_conjugate(input_a input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2-ext.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-334)

  Source: [vec2-ext.h:326](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2-ext.h#L326) · [vec2-ext.h:334](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2-ext.h#L334)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_12853873f2170d65).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_complex_div`](../../docs/core_catalog/bindings/math.lm2#L25538)

  treat vectors as complex numbers and divide them as such.

  **Call shape [`glm_vec2_complex_div`](../../docs/core_catalog/bindings/math.lm2#L25538):**

  ```lm2
  math\linear\cglm\vec2_complex_div(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2-ext.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-317)

  Source: [vec2-ext.h:308](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2-ext.h#L308) · [vec2-ext.h:317](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2-ext.h#L317)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d5255d73b5d73275).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_complex_mul`](../../docs/core_catalog/bindings/math.lm2#L25546)

  treat vectors as complex numbers and multiply them as such.

  **Call shape [`glm_vec2_complex_mul`](../../docs/core_catalog/bindings/math.lm2#L25546):**

  ```lm2
  math\linear\cglm\vec2_complex_mul(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2-ext.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-270)

  Source: [vec2-ext.h:261](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2-ext.h#L261) · [vec2-ext.h:270](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2-ext.h#L270)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f53a728f7cefdad9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_copy`](../../docs/core_catalog/bindings/math.lm2#L25680)

  copy all members of [a] to [dest]

  **Call shape [`glm_vec2_copy`](../../docs/core_catalog/bindings/math.lm2#L25680):**

  ```lm2
  math\linear\cglm\vec2_copy(input_a input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-99)

  Source: [vec2.h:91](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L91) · [vec2.h:99](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8671ddb867a3ec15).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_cross`](../../docs/core_catalog/bindings/math.lm2#L25736)

  vec2 cross product

  **Result:** Z component of cross product

  **Call shape [`glm_vec2_cross`](../../docs/core_catalog/bindings/math.lm2#L25736):**

  ```lm2
  math\linear\cglm\vec2_cross(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-152)

  Source: [vec2.h:140](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L140) · [vec2.h:152](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L152)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fc6d5709c28170d6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cross product](https://en.wikipedia.org/wiki/Cross_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_distance`](../../docs/core_catalog/bindings/math.lm2#L25744)

  distance between two vectors

  **Result:** returns distance

  **Call shape [`glm_vec2_distance`](../../docs/core_catalog/bindings/math.lm2#L25744):**

  ```lm2
  math\linear\cglm\vec2_distance(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-639)

  Source: [vec2.h:630](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L630) · [vec2.h:639](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L639)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f1604a7f1ca46639).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L25752)

  squared distance between two vectors

  **Result:** returns squared distance (distance * distance)

  **Call shape [`glm_vec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L25752):**

  ```lm2
  math\linear\cglm\vec2_distance2(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-626)

  Source: [vec2.h:617](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L617) · [vec2.h:626](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L626)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_53016d5fc778222b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_div`](../../docs/core_catalog/bindings/math.lm2#L25554)

  div vector with another component-wise division: d = a / b

  **Call shape [`glm_vec2_div`](../../docs/core_catalog/bindings/math.lm2#L25554):**

  ```lm2
  math\linear\cglm\vec2_div(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-301)

  Source: [vec2.h:292](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L292) · [vec2.h:301](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L301)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_15a14a82ac437470).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_divs`](../../docs/core_catalog/bindings/math.lm2#L20626)

  div vector with scalar: d = v / s

  **Call shape [`glm_vec2_divs`](../../docs/core_catalog/bindings/math.lm2#L20626):**

  ```lm2
  math\linear\cglm\vec2_divs(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-315)

  Source: [vec2.h:306](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L306) · [vec2.h:315](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L315)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d5c61563e829bccc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_dot`](../../docs/core_catalog/bindings/math.lm2#L25760)

  vec2 dot product

  **Result:** dot product

  **Call shape [`glm_vec2_dot`](../../docs/core_catalog/bindings/math.lm2#L25760):**

  ```lm2
  math\linear\cglm\vec2_dot(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-136)

  Source: [vec2.h:126](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L126) · [vec2.h:136](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L136)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a032ce975e6f5efc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Dot product](https://en.wikipedia.org/wiki/Dot_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_eq`](../../docs/core_catalog/bindings/math.lm2#L20431)

  check if vector is equal to value (without epsilon)

  **Call shape [`glm_vec2_eq`](../../docs/core_catalog/bindings/math.lm2#L20431):**

  ```lm2
  math\linear\cglm\vec2_eq(input_v input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2-ext.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-60)

  Source: [vec2-ext.h:52](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2-ext.h#L52) · [vec2-ext.h:60](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2-ext.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d0b5eb473aae4e54).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_eq_all`](../../docs/core_catalog/bindings/math.lm2#L25937)

  check if vector members are equal (without epsilon)

  **Call shape [`glm_vec2_eq_all`](../../docs/core_catalog/bindings/math.lm2#L25937):**

  ```lm2
  math\linear\cglm\vec2_eq_all(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2-ext.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-84)

  Source: [vec2-ext.h:77](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2-ext.h#L77) · [vec2-ext.h:84](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2-ext.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4a8b644b757722fd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L20438)

  check if vector is equal to value (with epsilon)

  **Call shape [`glm_vec2_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L20438):**

  ```lm2
  math\linear\cglm\vec2_eq_eps(input_v input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2-ext.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-72)

  Source: [vec2-ext.h:64](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2-ext.h#L64) · [vec2-ext.h:72](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2-ext.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ebde96948e034196).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L25692)

  check if vector is equal to another (without epsilon)

  **Call shape [`glm_vec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L25692):**

  ```lm2
  math\linear\cglm\vec2_eqv(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2-ext.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-96)

  Source: [vec2-ext.h:88](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2-ext.h#L88) · [vec2-ext.h:96](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2-ext.h#L96)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8cb20ee498a54e33).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L25699)

  check if vector is equal to another (with epsilon)

  **Call shape [`glm_vec2_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L25699):**

  ```lm2
  math\linear\cglm\vec2_eqv_eps(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2-ext.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-108)

  Source: [vec2-ext.h:100](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2-ext.h#L100) · [vec2-ext.h:108](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2-ext.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_54df2cc3030fc1ed).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_fill`](../../docs/core_catalog/bindings/math.lm2#L20466)

  fill a vector with specified value

  **Call shape [`glm_vec2_fill`](../../docs/core_catalog/bindings/math.lm2#L20466):**

  ```lm2
  math\linear\cglm\vec2_fill(input_v input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2-ext.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-48)

  Source: [vec2-ext.h:40](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2-ext.h#L40) · [vec2-ext.h:48](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2-ext.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cc7a1b06c74b6230).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_floor`](../../docs/core_catalog/bindings/math.lm2#L25872)

  floor of each vector item

  **Call shape [`glm_vec2_floor`](../../docs/core_catalog/bindings/math.lm2#L25872):**

  ```lm2
  math\linear\cglm\vec2_floor(input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2-ext.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-229)

  Source: [vec2-ext.h:221](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2-ext.h#L221) · [vec2-ext.h:229](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2-ext.h#L229)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7e77f12a9bac9634).

  **Further reading:** [DevDocs: floor (related C operation)](https://devdocs.io/c/numeric/math/floor) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_fract`](../../docs/core_catalog/bindings/math.lm2#L25879)

  fractional part of each vector item

  **Call shape [`glm_vec2_fract`](../../docs/core_catalog/bindings/math.lm2#L25879):**

  ```lm2
  math\linear\cglm\vec2_fract(input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2-ext.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-216)

  Source: [vec2-ext.h:208](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2-ext.h#L208) · [vec2-ext.h:216](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2-ext.h#L216)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b346081db6c84ab9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_isinf`](../../docs/core_catalog/bindings/math.lm2#L25943)

  check if one of items is INFINITY you should only use this in DEBUG mode or very critical asserts

  **Call shape [`glm_vec2_isinf`](../../docs/core_catalog/bindings/math.lm2#L25943):**

  ```lm2
  math\linear\cglm\vec2_isinf(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2-ext.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-160)

  Source: [vec2-ext.h:152](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2-ext.h#L152) · [vec2-ext.h:160](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2-ext.h#L160)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a512f00c6e19c426).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_isnan`](../../docs/core_catalog/bindings/math.lm2#L25949)

  check if one of items is NaN (not a number) you should only use this in DEBUG mode or very critical asserts

  **Call shape [`glm_vec2_isnan`](../../docs/core_catalog/bindings/math.lm2#L25949):**

  ```lm2
  math\linear\cglm\vec2_isnan(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2-ext.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-143)

  Source: [vec2-ext.h:135](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2-ext.h#L135) · [vec2-ext.h:143](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2-ext.h#L143)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5a258933b957af22).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_isvalid`](../../docs/core_catalog/bindings/math.lm2#L25955)

  check if all items are valid number you should only use this in DEBUG mode or very critical asserts

  **Call shape [`glm_vec2_isvalid`](../../docs/core_catalog/bindings/math.lm2#L25955):**

  ```lm2
  math\linear\cglm\vec2_isvalid(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2-ext.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-177)

  Source: [vec2-ext.h:169](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2-ext.h#L169) · [vec2-ext.h:177](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2-ext.h#L177)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e16742566e886bee).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_lerp`](../../docs/core_catalog/bindings/math.lm2#L20726)

  linear interpolation between two vector

  **Call shape [`glm_vec2_lerp`](../../docs/core_catalog/bindings/math.lm2#L20726):**

  ```lm2
  math\linear\cglm\vec2_lerp(input_from input_to input_t input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-715)

  Source: [vec2.h:703](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L703) · [vec2.h:715](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L715)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f9111b7408eb4e42).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_make`](../../docs/core_catalog/bindings/math.lm2#L13898)

  Create two dimensional vector from pointer

  **Call shape [`glm_vec2_make`](../../docs/core_catalog/bindings/math.lm2#L13898):**

  ```lm2
  math\linear\cglm\vec2_make(input_src input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-747)

  Source: [vec2.h:739](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L739) · [vec2.h:747](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L747)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2ac70cd84b82a384).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_max`](../../docs/core_catalog/bindings/math.lm2#L25975)

  max value of vector

  **Call shape [`glm_vec2_max`](../../docs/core_catalog/bindings/math.lm2#L25975):**

  ```lm2
  math\linear\cglm\vec2_max(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2-ext.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-120)

  Source: [vec2-ext.h:113](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2-ext.h#L113) · [vec2-ext.h:120](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2-ext.h#L120)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1053f417003b7c70).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L25562)

  add max of two vectors to result/dest

  **Call shape [`glm_vec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L25562):**

  ```lm2
  math\linear\cglm\vec2_maxadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-395)

  Source: [vec2.h:384](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L384) · [vec2.h:395](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L395)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a2fce02890a8bce3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L25570)

  sub max of two vectors to result/dest

  **Call shape [`glm_vec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L25570):**

  ```lm2
  math\linear\cglm\vec2_maxsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-491)

  Source: [vec2.h:480](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L480) · [vec2.h:491](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L491)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d2134ceebba6259d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L25578)

  max values of vectors

  **Call shape [`glm_vec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L25578):**

  ```lm2
  math\linear\cglm\vec2_maxv(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-652)

  Source: [vec2.h:643](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L643) · [vec2.h:652](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L652)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_add03bebdb976aa0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_min`](../../docs/core_catalog/bindings/math.lm2#L25981)

  min value of vector

  **Call shape [`glm_vec2_min`](../../docs/core_catalog/bindings/math.lm2#L25981):**

  ```lm2
  math\linear\cglm\vec2_min(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2-ext.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-131)

  Source: [vec2-ext.h:124](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2-ext.h#L124) · [vec2-ext.h:131](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2-ext.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3ac602afb9d666d7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L25586)

  add min of two vectors to result/dest

  **Call shape [`glm_vec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L25586):**

  ```lm2
  math\linear\cglm\vec2_minadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-411)

  Source: [vec2.h:400](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L400) · [vec2.h:411](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L411)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9040ea1d7aa73c91).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L25594)

  sub min of two vectors to result/dest

  **Call shape [`glm_vec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L25594):**

  ```lm2
  math\linear\cglm\vec2_minsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-507)

  Source: [vec2.h:496](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L496) · [vec2.h:507](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L507)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7c465dc7a59cfce0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_minv`](../../docs/core_catalog/bindings/math.lm2#L25602)

  min values of vectors

  **Call shape [`glm_vec2_minv`](../../docs/core_catalog/bindings/math.lm2#L25602):**

  ```lm2
  math\linear\cglm\vec2_minv(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-666)

  Source: [vec2.h:657](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L657) · [vec2.h:666](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L666)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_99f4c6bd87597cb4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_mods`](../../docs/core_catalog/bindings/math.lm2#L20634)

  mod of each vector item, result is written to dest (dest = v % s)

  **Call shape [`glm_vec2_mods`](../../docs/core_catalog/bindings/math.lm2#L20634):**

  ```lm2
  math\linear\cglm\vec2_mods(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2-ext.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-243)

  Source: [vec2-ext.h:234](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2-ext.h#L234) · [vec2-ext.h:243](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2-ext.h#L243)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_95614fda92aa5278).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_mul`](../../docs/core_catalog/bindings/math.lm2#L25610)

  multiply two vectors (component-wise multiplication)

  **Call shape [`glm_vec2_mul`](../../docs/core_catalog/bindings/math.lm2#L25610):**

  ```lm2
  math\linear\cglm\vec2_mul(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-252)

  Source: [vec2.h:243](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L243) · [vec2.h:252](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L252)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c12bd6c988061c7d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L25618)

  mul two vectors and add result to dest

  **Call shape [`glm_vec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L25618):**

  ```lm2
  math\linear\cglm\vec2_muladd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-363)

  Source: [vec2.h:352](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L352) · [vec2.h:363](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L363)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3b5e772d5612d3e7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L20515)

  mul vector with scalar and add result to sum

  **Call shape [`glm_vec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L20515):**

  ```lm2
  math\linear\cglm\vec2_muladds(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-379)

  Source: [vec2.h:368](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L368) · [vec2.h:379](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L379)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5b5277784cb3ca0b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L25626)

  mul two vectors and sub result to dest

  **Call shape [`glm_vec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L25626):**

  ```lm2
  math\linear\cglm\vec2_mulsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-459)

  Source: [vec2.h:448](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L448) · [vec2.h:459](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L459)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e5a9d58cf157aa5c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L20523)

  mul vector with scalar and sub result to sum

  **Call shape [`glm_vec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L20523):**

  ```lm2
  math\linear\cglm\vec2_mulsubs(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-475)

  Source: [vec2.h:464](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L464) · [vec2.h:475](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L475)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5394961ad4412744).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_negate`](../../docs/core_catalog/bindings/math.lm2#L26017)

  negate vector components

  **Call shape [`glm_vec2_negate`](../../docs/core_catalog/bindings/math.lm2#L26017):**

  ```lm2
  math\linear\cglm\vec2_negate(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-532)

  Source: [vec2.h:525](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L525) · [vec2.h:532](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L532)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0c6361825e2afd6d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_negate_to`](../../docs/core_catalog/bindings/math.lm2#L25886)

  negate vector components and store result in dest

  **Call shape [`glm_vec2_negate_to`](../../docs/core_catalog/bindings/math.lm2#L25886):**

  ```lm2
  math\linear\cglm\vec2_negate_to(input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-520)

  Source: [vec2.h:512](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L512) · [vec2.h:520](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L520)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9c53acdb17501659).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L26046)

  norm (magnitude) of vec2

  **Result:** norm

  **Call shape [`glm_vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L26046):**

  ```lm2
  math\linear\cglm\vec2_norm(input_vec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-183)

  Source: [vec2.h:174](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L174) · [vec2.h:183](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L183)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a028f3301369c1d8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_norm2`](../../docs/core_catalog/bindings/math.lm2#L25988)

  norm * norm (magnitude) of vec

  **Result:** norm * norm

  **Call shape [`glm_vec2_norm2`](../../docs/core_catalog/bindings/math.lm2#L25988):**

  ```lm2
  math\linear\cglm\vec2_norm2(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-170)

  Source: [vec2.h:157](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L157) · [vec2.h:170](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L170)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4cfeb91638383d19).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_normalize`](../../docs/core_catalog/bindings/math.lm2#L26023)

  normalize vector and store result in same vec

  **Call shape [`glm_vec2_normalize`](../../docs/core_catalog/bindings/math.lm2#L26023):**

  ```lm2
  math\linear\cglm\vec2_normalize(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-543)

  Source: [vec2.h:536](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L536) · [vec2.h:543](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L543)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_06629f3df06bda1d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L25893)

  normalize vector to dest

  **Call shape [`glm_vec2_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L25893):**

  ```lm2
  math\linear\cglm\vec2_normalize_to(input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-564)

  Source: [vec2.h:556](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L556) · [vec2.h:564](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L564)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_57dfbf894ffabc64).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_one`](../../docs/core_catalog/bindings/math.lm2#L26029)

  make vector one

  **Call shape [`glm_vec2_one`](../../docs/core_catalog/bindings/math.lm2#L26029):**

  ```lm2
  math\linear\cglm\vec2_one(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-122)

  Source: [vec2.h:115](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L115) · [vec2.h:122](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fe8eae2de0eacdb6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_print`](../../docs/core_catalog/bindings/math.lm2#L20418)

  **Call shape [`glm_vec2_print`](../../docs/core_catalog/bindings/math.lm2#L20418):**

  ```lm2
  math\linear\cglm\vec2_print(input_vec input_ostream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [io.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-327)

  Source: [io.h:327](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/io.h#L327) · [io.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/io.h#L327)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1a4e29a09707a731).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_reflect`](../../docs/core_catalog/bindings/math.lm2#L25927)

  reflection vector using an incident ray and a surface normal

  **Call shape [`glm_vec2_reflect`](../../docs/core_catalog/bindings/math.lm2#L25927):**

  ```lm2
  math\linear\cglm\vec2_reflect(input_v input_n input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-760)

  Source: [vec2.h:751](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L751) · [vec2.h:760](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L760)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_13df33954609e8ea).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_refract`](../../docs/core_catalog/bindings/math.lm2#L20743)

  computes refraction vector for an incident vector and a surface normal.

  **Result:** true if refraction occurs; false if total internal reflection occurs.

  **Call shape [`glm_vec2_refract`](../../docs/core_catalog/bindings/math.lm2#L20743):**

  ```lm2
  math\linear\cglm\vec2_refract(input_v input_n input_eta input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-782)

  Source: [vec2.h:766](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L766) · [vec2.h:782](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L782)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_31b8780b5a5b79e9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_rotate`](../../docs/core_catalog/bindings/math.lm2#L20563)

  rotate vec2 around origin by angle (CCW: counterclockwise)

  **Call shape [`glm_vec2_rotate`](../../docs/core_catalog/bindings/math.lm2#L20563):**

  ```lm2
  math\linear\cglm\vec2_rotate(input_v input_angle input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-590)

  Source: [vec2.h:577](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L577) · [vec2.h:590](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L590)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_236d1e18a7f77ceb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L20642)

  multiply/scale vector with scalar: result = v * s

  **Call shape [`glm_vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L20642):**

  ```lm2
  math\linear\cglm\vec2_scale(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-266)

  Source: [vec2.h:257](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L257) · [vec2.h:266](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L266)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_995b7a6f2281016a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_scale_as`](../../docs/core_catalog/bindings/math.lm2#L20650)

  scale as vector specified: result = unit(v) * s

  **Call shape [`glm_vec2_scale_as`](../../docs/core_catalog/bindings/math.lm2#L20650):**

  ```lm2
  math\linear\cglm\vec2_scale_as(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-280)

  Source: [vec2.h:271](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L271) · [vec2.h:280](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L280)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_184533f317a1eb58).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_sign`](../../docs/core_catalog/bindings/math.lm2#L25900)

  get sign of 32 bit float as +1, -1, 0

  **Call shape [`glm_vec2_sign`](../../docs/core_catalog/bindings/math.lm2#L25900):**

  ```lm2
  math\linear\cglm\vec2_sign(input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2-ext.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-190)

  Source: [vec2-ext.h:181](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2-ext.h#L181) · [vec2-ext.h:190](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2-ext.h#L190)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_845abc0de66baa34).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_sqrt`](../../docs/core_catalog/bindings/math.lm2#L25907)

  square root of each vector item

  **Call shape [`glm_vec2_sqrt`](../../docs/core_catalog/bindings/math.lm2#L25907):**

  ```lm2
  math\linear\cglm\vec2_sqrt(input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2-ext.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-256)

  Source: [vec2-ext.h:248](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2-ext.h#L248) · [vec2-ext.h:256](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2-ext.h#L256)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cef6056245112e08).

  **Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_step`](../../docs/core_catalog/bindings/math.lm2#L25808)

  threshold function

  **Call shape [`glm_vec2_step`](../../docs/core_catalog/bindings/math.lm2#L25808):**

  ```lm2
  math\linear\cglm\vec2_step(input_edge input_x input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-734)

  Source: [vec2.h:725](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L725) · [vec2.h:734](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L734)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_348a30150cb08272).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_stepr`](../../docs/core_catalog/bindings/math.lm2#L20543)

  threshold a value with *vector* as the threshold condition is: (x < edge[i]) ? 0.0 : 1.0

  **Call shape [`glm_vec2_stepr`](../../docs/core_catalog/bindings/math.lm2#L20543):**

  ```lm2
  math\linear\cglm\vec2_stepr(input_edge input_x input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2-ext.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-303)

  Source: [vec2-ext.h:293](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2-ext.h#L293) · [vec2-ext.h:303](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2-ext.h#L303)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_70744632611b697d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_steps`](../../docs/core_catalog/bindings/math.lm2#L14901)

  threshold each vector item with scalar condition is: (x[i] < edge) ? 0.0 : 1.0

  **Call shape [`glm_vec2_steps`](../../docs/core_catalog/bindings/math.lm2#L14901):**

  ```lm2
  math\linear\cglm\vec2_steps(input_edge input_x input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2-ext.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=en#line-288)

  Source: [vec2-ext.h:278](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2-ext.h#L278) · [vec2-ext.h:288](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2-ext.h#L288)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_acd1dce4430408e1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L25634)

  subtract b vector from a vector store result in dest

  **Call shape [`glm_vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L25634):**

  ```lm2
  math\linear\cglm\vec2_sub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-224)

  Source: [vec2.h:215](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L215) · [vec2.h:224](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L224)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2be91ccd5dc673dd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L25642)

  sub two vectors and add result to dest

  **Call shape [`glm_vec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L25642):**

  ```lm2
  math\linear\cglm\vec2_subadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-347)

  Source: [vec2.h:336](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L336) · [vec2.h:347](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L347)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7213a5235147e653).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_subs`](../../docs/core_catalog/bindings/math.lm2#L20658)

  subtract scalar from v vector store result in dest (d = v - s)

  **Call shape [`glm_vec2_subs`](../../docs/core_catalog/bindings/math.lm2#L20658):**

  ```lm2
  math\linear\cglm\vec2_subs(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-238)

  Source: [vec2.h:229](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L229) · [vec2.h:238](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L238)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_22df6b0e29aee6f7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L25650)

  sub two vectors and sub result to dest

  **Call shape [`glm_vec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L25650):**

  ```lm2
  math\linear\cglm\vec2_subsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-427)

  Source: [vec2.h:416](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L416) · [vec2.h:427](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L427)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bd578dee95e3a8e2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_swap`](../../docs/core_catalog/bindings/math.lm2#L25788)

  swap two vectors

  **Call shape [`glm_vec2_swap`](../../docs/core_catalog/bindings/math.lm2#L25788):**

  ```lm2
  math\linear\cglm\vec2_swap(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-804)

  Source: [vec2.h:799](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L799) · [vec2.h:804](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L804)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c103b6e88a79d26f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_swizzle`](../../docs/core_catalog/bindings/math.lm2#L20679)

  swizzle vector components

  **Call shape [`glm_vec2_swizzle`](../../docs/core_catalog/bindings/math.lm2#L20679):**

  ```lm2
  math\linear\cglm\vec2_swizzle(input_v input_mask input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-694)

  Source: [vec2.h:685](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L685) · [vec2.h:694](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L694)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5331241c5cc408e2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec2_zero`](../../docs/core_catalog/bindings/math.lm2#L26035)

  make vector zero

  **Call shape [`glm_vec2_zero`](../../docs/core_catalog/bindings/math.lm2#L26035):**

  ```lm2
  math\linear\cglm\vec2_zero(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec2.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=en#line-111)

  Source: [vec2.h:104](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L104) · [vec2.h:111](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec2.h#L111)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9a85a56675983cf6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

<a id="family-v4"></a>
### Four-component vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v` | Input 4-component vectors (`vec4`). Array forms of `normalize` and `clamp` modify the vector in place; `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |

- [`math\linear\perlin_vec4`](../../docs/core_catalog/bindings/math.lm2#L28993)

  Classic perlin noise

  **Result:** perlin noise value

  **Call shape [`glm_perlin_vec4`](../../docs/core_catalog/bindings/math.lm2#L28993):**

  ```lm2
  math\linear\cglm\perlin_vec4(input_point)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [noise.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fnoise.h&lang=en#line-298)

  Source: [noise.h:290](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/noise.h#L290) · [noise.h:298](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/noise.h#L298)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_35a2e3dae8c83f74).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\plane_normalize`](../../docs/core_catalog/bindings/math.lm2#L28977)

  normalizes a plane

  **Call shape [`glm_plane_normalize`](../../docs/core_catalog/bindings/math.lm2#L28977):**

  ```lm2
  math\linear\cglm\plane_normalize(input_plane)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [plane.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fplane.h&lang=en#line-33)

  Source: [plane.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/plane.h#L26) · [plane.h:33](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/plane.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a110e2a5ddab22ef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4`](../../docs/core_catalog/bindings/math.lm2#L21676)

  init vec4 using vec3

  **Call shape [`glm_vec4`](../../docs/core_catalog/bindings/math.lm2#L21676):**

  ```lm2
  math\linear\cglm\vec4(input_v3 input_last input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-121)

  Source: [vec4.h:112](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L112) · [vec4.h:121](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fd4614473f9ea3bf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_abs`](../../docs/core_catalog/bindings/math.lm2#L29117)

  absolute value of each vector item

  **Call shape [`glm_vec4_abs`](../../docs/core_catalog/bindings/math.lm2#L29117):**

  ```lm2
  math\linear\cglm\vec4_abs(input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4-ext.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-267)

  Source: [vec4-ext.h:259](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L259) · [vec4-ext.h:267](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L267)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c7de10622b378050).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_add`](../../docs/core_catalog/bindings/math.lm2#L28680)

  add b vector to a vector store result in dest

  **Call shape [`glm_vec4_add`](../../docs/core_catalog/bindings/math.lm2#L28680):**

  ```lm2
  math\linear\cglm\vec4_add(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-344)

  Source: [vec4.h:335](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L335) · [vec4.h:344](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L344)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e63f1be771b0ec4e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L28688)

  add two vectors and add result to sum

  **Call shape [`glm_vec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L28688):**

  ```lm2
  math\linear\cglm\vec4_addadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-548)

  Source: [vec4.h:537](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L537) · [vec4.h:548](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L548)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2134a2ec2f54d3dd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_adds`](../../docs/core_catalog/bindings/math.lm2#L23775)

  add scalar to v vector store result in dest (d = v + vec(s))

  **Call shape [`glm_vec4_adds`](../../docs/core_catalog/bindings/math.lm2#L23775):**

  ```lm2
  math\linear\cglm\vec4_adds(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-368)

  Source: [vec4.h:359](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L359) · [vec4.h:368](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L368)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f0b484d190e028af).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L28696)

  add two vectors and sub result to dest

  **Call shape [`glm_vec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L28696):**

  ```lm2
  math\linear\cglm\vec4_addsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-746)

  Source: [vec4.h:735](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L735) · [vec4.h:746](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L746)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ac014b551fa2443c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_applesimd`](../../docs/core_catalog/bindings/math.lm2#L29345)

  converts vec4 to Apple's simd type simd_float4

  **Result:** simd_float4

  **Call shape [`glm_vec4_applesimd`](../../docs/core_catalog/bindings/math.lm2#L29345):**

  ```lm2
  math\linear\cglm\vec4_applesimd(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [applesimd.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=en#line-81)

  Source: [applesimd.h:75](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/applesimd.h#L75) · [applesimd.h:81](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/applesimd.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3bf2007f369c34b6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_broadcast`](../../docs/core_catalog/bindings/math.lm2#L15029)

  fill a vector with specified value

  **Call shape [`glm_vec4_broadcast`](../../docs/core_catalog/bindings/math.lm2#L15029):**

  ```lm2
  math\linear\cglm\vec4_broadcast(input_val input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4-ext.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-51)

  Source: [vec4-ext.h:43](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L43) · [vec4-ext.h:51](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3eae280491b202bd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L23664)

  clamp vector's individual members between min and max values

  **Call shape [`glm_vec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L23664):**

  ```lm2
  math\linear\cglm\vec4_clamp(input_v input_minVal input_maxVal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:1063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1063)

  Source: [vec4.h:1054](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1054) · [vec4.h:1063](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1063)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_96adc36d7ec682cf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_copy`](../../docs/core_catalog/bindings/math.lm2#L29124)

  copy all members of [a] to [dest]

  **Call shape [`glm_vec4_copy`](../../docs/core_catalog/bindings/math.lm2#L29124):**

  ```lm2
  math\linear\cglm\vec4_copy(input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-150)

  Source: [vec4.h:142](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L142) · [vec4.h:150](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L150)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_56a52b99364ea380).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_copy3`](../../docs/core_catalog/bindings/math.lm2#L23891)

  copy first 3 members of [a] to [dest]

  **Call shape [`glm_vec4_copy3`](../../docs/core_catalog/bindings/math.lm2#L23891):**

  ```lm2
  math\linear\cglm\vec4_copy3(input_a input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-136)

  Source: [vec4.h:128](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L128) · [vec4.h:136](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L136)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9fe0a43dd3e8811d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_cubic`](../../docs/core_catalog/bindings/math.lm2#L15012)

  helper to fill vec4 as [S^3, S^2, S, 1]

  **Call shape [`glm_vec4_cubic`](../../docs/core_catalog/bindings/math.lm2#L15012):**

  ```lm2
  math\linear\cglm\vec4_cubic(input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:1247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1247)

  Source: [vec4.h:1239](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1239) · [vec4.h:1247](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1247)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8c25a7133f1ced3a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_distance`](../../docs/core_catalog/bindings/math.lm2#L28850)

  distance between two vectors

  **Result:** returns distance

  **Call shape [`glm_vec4_distance`](../../docs/core_catalog/bindings/math.lm2#L28850):**

  ```lm2
  math\linear\cglm\vec4_distance(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-975)

  Source: [vec4.h:966](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L966) · [vec4.h:975](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L975)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4530d5534c8eb129).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L28858)

  squared distance between two vectors

  **Result:** returns squared distance

  **Call shape [`glm_vec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L28858):**

  ```lm2
  math\linear\cglm\vec4_distance2(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-999)

  Source: [vec4.h:990](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L990) · [vec4.h:999](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L999)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c4fb5bbd0e993cb9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_div`](../../docs/core_catalog/bindings/math.lm2#L28704)

  div vector with another component-wise division: d = a / b

  **Call shape [`glm_vec4_div`](../../docs/core_catalog/bindings/math.lm2#L28704):**

  ```lm2
  math\linear\cglm\vec4_div(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-509)

  Source: [vec4.h:500](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L500) · [vec4.h:509](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L509)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dd8f8c6ec3070dfa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_divs`](../../docs/core_catalog/bindings/math.lm2#L23783)

  div vec4 vector with scalar: d = v / s

  **Call shape [`glm_vec4_divs`](../../docs/core_catalog/bindings/math.lm2#L23783):**

  ```lm2
  math\linear\cglm\vec4_divs(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-529)

  Source: [vec4.h:520](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L520) · [vec4.h:529](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L529)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_eb66fdfff0f0ced5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_dot`](../../docs/core_catalog/bindings/math.lm2#L28866)

  vec4 dot product

  **Result:** dot product

  **Call shape [`glm_vec4_dot`](../../docs/core_catalog/bindings/math.lm2#L28866):**

  ```lm2
  math\linear\cglm\vec4_dot(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-241)

  Source: [vec4.h:231](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L231) · [vec4.h:241](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L241)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d5458f2d7d028932).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Dot product](https://en.wikipedia.org/wiki/Dot_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_eq`](../../docs/core_catalog/bindings/math.lm2#L23602)

  check if vector is equal to value (without epsilon)

  **Call shape [`glm_vec4_eq`](../../docs/core_catalog/bindings/math.lm2#L23602):**

  ```lm2
  math\linear\cglm\vec4_eq(input_v input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4-ext.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-87)

  Source: [vec4-ext.h:79](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L79) · [vec4-ext.h:87](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bbbe7bc59ef669c7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_eq_all`](../../docs/core_catalog/bindings/math.lm2#L29203)

  check if vector members are equal (without epsilon)

  **Call shape [`glm_vec4_eq_all`](../../docs/core_catalog/bindings/math.lm2#L29203):**

  ```lm2
  math\linear\cglm\vec4_eq_all(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4-ext.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-116)

  Source: [vec4-ext.h:109](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L109) · [vec4-ext.h:116](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L116)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ff8d2226f3c05116).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L23609)

  check if vector is equal to value (with epsilon)

  **Call shape [`glm_vec4_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L23609):**

  ```lm2
  math\linear\cglm\vec4_eq_eps(input_v input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4-ext.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-102)

  Source: [vec4-ext.h:94](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L94) · [vec4-ext.h:102](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f9ce1be3260c3ad9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
