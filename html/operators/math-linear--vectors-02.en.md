# Vectors — 2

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


<a id="family-v4"></a>
### Four-component vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v`, `src` | Input 4-component vectors (`vec4`). Array forms of `normalize` and `clamp` modify the vector in place; `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |
| `from`, `to`, `t`, `edge`, `edge0`, `edge1` | Interpolation endpoints and parameter `t`; `edge`, `edge0`, `edge1` specify `step`/`smoothstep` thresholds. |
| `n`, `eta` | For reflection, `n` is the normal; for refraction, `eta` is the refractive-index ratio. `angle` is in radians and `axis` specifies the rotation axis. |
| `mask` | `pack`/`unpack` converts `len` vectors between array and structure representations into `dst`; `mask` selects components for `swizzle`. |

- [`math\linear\vec4_eqv`](../../docs/core_catalog/bindings/math.lm2#L28812)

  check if vector is equal to another (without epsilon)

  **Call shape [`glm_vec4_eqv`](../../docs/core_catalog/bindings/math.lm2#L28812):**

  ```lm2
  math\linear\cglm\vec4_eqv(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4-ext.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-128)

  Source: [vec4-ext.h:120](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L120) · [vec4-ext.h:128](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L128)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e85e45c274ddafde).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L28819)

  check if vector is equal to another (with epsilon)

  **Call shape [`glm_vec4_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L28819):**

  ```lm2
  math\linear\cglm\vec4_eqv_eps(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4-ext.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-143)

  Source: [vec4-ext.h:135](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L135) · [vec4-ext.h:143](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L143)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_121239f273ddf13f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_fill`](../../docs/core_catalog/bindings/math.lm2#L23643)

  fill a vector with specified value

  **Call shape [`glm_vec4_fill`](../../docs/core_catalog/bindings/math.lm2#L23643):**

  ```lm2
  math\linear\cglm\vec4_fill(input_v input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4-ext.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-69)

  Source: [vec4-ext.h:61](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L61) · [vec4-ext.h:69](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_454b935604582d28).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_floor`](../../docs/core_catalog/bindings/math.lm2#L29131)

  floor of each vector item

  **Call shape [`glm_vec4_floor`](../../docs/core_catalog/bindings/math.lm2#L29131):**

  ```lm2
  math\linear\cglm\vec4_floor(input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4-ext.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-305)

  Source: [vec4-ext.h:297](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L297) · [vec4-ext.h:305](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L305)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9401df4e2d3f8f9d).

  **Further reading:** [DevDocs: floor (related C operation)](https://devdocs.io/c/numeric/math/floor) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_fract`](../../docs/core_catalog/bindings/math.lm2#L29138)

  fractional part of each vector item

  **Call shape [`glm_vec4_fract`](../../docs/core_catalog/bindings/math.lm2#L29138):**

  ```lm2
  math\linear\cglm\vec4_fract(input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4-ext.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-290)

  Source: [vec4-ext.h:282](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L282) · [vec4-ext.h:290](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L290)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cd718f10daa520ff).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_hadd`](../../docs/core_catalog/bindings/math.lm2#L29267)

  vector reduction by summation

  **Result:** sum of all vector's elements

  **Call shape [`glm_vec4_hadd`](../../docs/core_catalog/bindings/math.lm2#L29267):**

  ```lm2
  math\linear\cglm\vec4_hadd(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4-ext.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-371)

  Source: [vec4-ext.h:362](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L362) · [vec4-ext.h:371](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L371)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_af6d08ea0335af7a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_isinf`](../../docs/core_catalog/bindings/math.lm2#L29209)

  check if one of items is INFINITY you should only use this in DEBUG mode or very critical asserts

  **Call shape [`glm_vec4_isinf`](../../docs/core_catalog/bindings/math.lm2#L29209):**

  ```lm2
  math\linear\cglm\vec4_isinf(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4-ext.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-209)

  Source: [vec4-ext.h:201](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L201) · [vec4-ext.h:209](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L209)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_129e41b448fcdd17).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_isnan`](../../docs/core_catalog/bindings/math.lm2#L29215)

  check if one of items is NaN (not a number) you should only use this in DEBUG mode or very critical asserts

  **Call shape [`glm_vec4_isnan`](../../docs/core_catalog/bindings/math.lm2#L29215):**

  ```lm2
  math\linear\cglm\vec4_isnan(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4-ext.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-192)

  Source: [vec4-ext.h:184](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L184) · [vec4-ext.h:192](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L192)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1045af68755fee5f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_isvalid`](../../docs/core_catalog/bindings/math.lm2#L29221)

  check if all items are valid number you should only use this in DEBUG mode or very critical asserts

  **Call shape [`glm_vec4_isvalid`](../../docs/core_catalog/bindings/math.lm2#L29221):**

  ```lm2
  math\linear\cglm\vec4_isvalid(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4-ext.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-226)

  Source: [vec4-ext.h:218](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L218) · [vec4-ext.h:226](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L226)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3e7d18025546e4c1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_lerp`](../../docs/core_catalog/bindings/math.lm2#L24006)

  linear interpolation between two vectors

  **Call shape [`glm_vec4_lerp`](../../docs/core_catalog/bindings/math.lm2#L24006):**

  ```lm2
  math\linear\cglm\vec4_lerp(input_from input_to input_t input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1093)

  Source: [vec4.h:1081](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1081) · [vec4.h:1093](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1093)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_42e50574366d6300).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_lerpc`](../../docs/core_catalog/bindings/math.lm2#L24015)

  linear interpolation between two vectors (clamped)

  **Call shape [`glm_vec4_lerpc`](../../docs/core_catalog/bindings/math.lm2#L24015):**

  ```lm2
  math\linear\cglm\vec4_lerpc(input_from input_to input_t input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1115)

  Source: [vec4.h:1103](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1103) · [vec4.h:1115](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1115)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_04cd58b65b677ab1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_make`](../../docs/core_catalog/bindings/math.lm2#L13934)

  Create four dimensional vector from pointer

  **Call shape [`glm_vec4_make`](../../docs/core_catalog/bindings/math.lm2#L13934):**

  ```lm2
  math\linear\cglm\vec4_make(input_src input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:1288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1288)

  Source: [vec4.h:1280](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1280) · [vec4.h:1288](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1288)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2d1dd70b8116d0e6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_max`](../../docs/core_catalog/bindings/math.lm2#L29273)

  max value of vector

  **Call shape [`glm_vec4_max`](../../docs/core_catalog/bindings/math.lm2#L29273):**

  ```lm2
  math\linear\cglm\vec4_max(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4-ext.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-157)

  Source: [vec4-ext.h:150](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L150) · [vec4-ext.h:157](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L157)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_09c883d26b87b80d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L28712)

  add max of two vectors to result/dest

  **Call shape [`glm_vec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L28712):**

  ```lm2
  math\linear\cglm\vec4_maxadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-656)

  Source: [vec4.h:645](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L645) · [vec4.h:656](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L656)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ad1a2edbcbc59935).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L28720)

  sub max of two vectors to dest

  **Call shape [`glm_vec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L28720):**

  ```lm2
  math\linear\cglm\vec4_maxsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-822)

  Source: [vec4.h:811](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L811) · [vec4.h:822](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L822)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2a9b674a2bb8d415).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L28728)

  max values of vectors

  **Call shape [`glm_vec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L28728):**

  ```lm2
  math\linear\cglm\vec4_maxv(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:1023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1023)

  Source: [vec4.h:1014](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1014) · [vec4.h:1023](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1023)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6675bbd332a6ff9b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_min`](../../docs/core_catalog/bindings/math.lm2#L29279)

  min value of vector

  **Call shape [`glm_vec4_min`](../../docs/core_catalog/bindings/math.lm2#L29279):**

  ```lm2
  math\linear\cglm\vec4_min(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4-ext.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-174)

  Source: [vec4-ext.h:167](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L167) · [vec4-ext.h:174](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L174)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c0652f940cf62854).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L28736)

  add min of two vectors to result/dest

  **Call shape [`glm_vec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L28736):**

  ```lm2
  math\linear\cglm\vec4_minadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-685)

  Source: [vec4.h:674](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L674) · [vec4.h:685](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L685)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_453253034fb39a2d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L28744)

  sub min of two vectors to dest

  **Call shape [`glm_vec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L28744):**

  ```lm2
  math\linear\cglm\vec4_minsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-851)

  Source: [vec4.h:840](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L840) · [vec4.h:851](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L851)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_95f2dc3a1bd9b3d8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_minv`](../../docs/core_catalog/bindings/math.lm2#L28752)

  min values of vectors

  **Call shape [`glm_vec4_minv`](../../docs/core_catalog/bindings/math.lm2#L28752):**

  ```lm2
  math\linear\cglm\vec4_minv(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1043)

  Source: [vec4.h:1034](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1034) · [vec4.h:1043](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1043)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f642ebf71d0f25fd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_mix`](../../docs/core_catalog/bindings/math.lm2#L24024)

  linear interpolation between two vectors

  **Call shape [`glm_vec4_mix`](../../docs/core_catalog/bindings/math.lm2#L24024):**

  ```lm2
  math\linear\cglm\vec4_mix(input_from input_to input_t input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1131)

  Source: [vec4.h:1119](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1119) · [vec4.h:1131](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1131)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b7d4c6adeb60bfc7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_mixc`](../../docs/core_catalog/bindings/math.lm2#L24033)

  linear interpolation between two vectors (clamped)

  **Call shape [`glm_vec4_mixc`](../../docs/core_catalog/bindings/math.lm2#L24033):**

  ```lm2
  math\linear\cglm\vec4_mixc(input_from input_to input_t input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1147)

  Source: [vec4.h:1135](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1135) · [vec4.h:1147](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1147)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fa5a62de4fe61e7d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_mods`](../../docs/core_catalog/bindings/math.lm2#L23791)

  mod of each vector item, result is written to dest (dest = v % s)

  **Call shape [`glm_vec4_mods`](../../docs/core_catalog/bindings/math.lm2#L23791):**

  ```lm2
  math\linear\cglm\vec4_mods(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4-ext.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-321)

  Source: [vec4-ext.h:312](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L312) · [vec4-ext.h:321](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L321)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3697d63819b2b8e9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_mul`](../../docs/core_catalog/bindings/math.lm2#L28760)

  multiply two vectors (component-wise multiplication)

  **Call shape [`glm_vec4_mul`](../../docs/core_catalog/bindings/math.lm2#L28760):**

  ```lm2
  math\linear\cglm\vec4_mul(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-440)

  Source: [vec4.h:431](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L431) · [vec4.h:440](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L440)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_25ea1786e5a06c0b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L28768)

  mul two vectors and add result to dest

  **Call shape [`glm_vec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L28768):**

  ```lm2
  math\linear\cglm\vec4_muladd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-612)

  Source: [vec4.h:601](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L601) · [vec4.h:612](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L612)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d67f07ba41c9215c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L23692)

  mul vector with scalar and add result to sum

  **Call shape [`glm_vec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L23692):**

  ```lm2
  math\linear\cglm\vec4_muladds(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-634)

  Source: [vec4.h:623](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L623) · [vec4.h:634](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L634)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_158cbbff180ecd8a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L28776)

  mul two vectors and sub result to dest

  **Call shape [`glm_vec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L28776):**

  ```lm2
  math\linear\cglm\vec4_mulsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-778)

  Source: [vec4.h:767](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L767) · [vec4.h:778](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L778)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0829eb392e0886b0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L23700)

  mul vector with scalar and sub result to dest

  **Call shape [`glm_vec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L23700):**

  ```lm2
  math\linear\cglm\vec4_mulsubs(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-800)

  Source: [vec4.h:789](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L789) · [vec4.h:800](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L800)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_92503056ae32de16).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_negate`](../../docs/core_catalog/bindings/math.lm2#L29374)

  flip sign of all vec4 members

  **Call shape [`glm_vec4_negate`](../../docs/core_catalog/bindings/math.lm2#L29374):**

  ```lm2
  math\linear\cglm\vec4_negate(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-899)

  Source: [vec4.h:892](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L892) · [vec4.h:899](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L899)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_27bc2b7b1104c6f1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_negate_to`](../../docs/core_catalog/bindings/math.lm2#L29145)

  negate vector components and store result in dest

  **Call shape [`glm_vec4_negate_to`](../../docs/core_catalog/bindings/math.lm2#L29145):**

  ```lm2
  math\linear\cglm\vec4_negate_to(input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-877)

  Source: [vec4.h:869](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L869) · [vec4.h:877](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L877)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d6589afde10d421a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L29286)

  euclidean norm (magnitude), also called L2 norm this will give magnitude of vector in euclidean space

  **Result:** norm

  **Call shape [`glm_vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L29286):**

  ```lm2
  math\linear\cglm\vec4_norm(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-276)

  Source: [vec4.h:266](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L266) · [vec4.h:276](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L276)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1c7547c4682374f5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_norm2`](../../docs/core_catalog/bindings/math.lm2#L29293)

  norm * norm (magnitude) of vec

  **Result:** norm * norm

  **Call shape [`glm_vec4_norm2`](../../docs/core_catalog/bindings/math.lm2#L29293):**

  ```lm2
  math\linear\cglm\vec4_norm2(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-262)

  Source: [vec4.h:249](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L249) · [vec4.h:262](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L262)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_556d5c255978f221).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L29301)

  infinity norm of vec4 Also known as Maximum norm. Infinity Norm is the largest magnitude among each element of a vector. It is calculated as the maximum of the absolute values of the vector components.

  **Result:** infinity norm

  **Call shape [`glm_vec4_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L29301):**

  ```lm2
  math\linear\cglm\vec4_norm_inf(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-325)

  Source: [vec4.h:310](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L310) · [vec4.h:325](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L325)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cec5369ab4aa4c69).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_norm_one`](../../docs/core_catalog/bindings/math.lm2#L29310)

  L1 norm of vec4 Also known as Manhattan Distance or Taxicab norm. L1 Norm is the sum of the magnitudes of the vectors in a space. It is calculated as the sum of the absolute values of the vector components. In this norm, all the components of the vector are weighted equally.

  **Result:** L1 norm

  **Call shape [`glm_vec4_norm_one`](../../docs/core_catalog/bindings/math.lm2#L29310):**

  ```lm2
  math\linear\cglm\vec4_norm_one(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-300)

  Source: [vec4.h:284](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L284) · [vec4.h:300](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L300)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_507db8d61e288fb0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_normalize`](../../docs/core_catalog/bindings/math.lm2#L29380)

  normalize vec4 and store result in same vec

  **Call shape [`glm_vec4_normalize`](../../docs/core_catalog/bindings/math.lm2#L29380):**

  ```lm2
  math\linear\cglm\vec4_normalize(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-962)

  Source: [vec4.h:955](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L955) · [vec4.h:962](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L962)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8b3c6c186ef6e5cb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L29152)

  normalize vec4 to dest

  **Call shape [`glm_vec4_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L29152):**

  ```lm2
  math\linear\cglm\vec4_normalize_to(input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-911)

  Source: [vec4.h:903](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L903) · [vec4.h:911](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L911)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8f689255c8e66827).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_one`](../../docs/core_catalog/bindings/math.lm2#L29386)

  make vector one

  **Call shape [`glm_vec4_one`](../../docs/core_catalog/bindings/math.lm2#L29386):**

  ```lm2
  math\linear\cglm\vec4_one(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-216)

  Source: [vec4.h:209](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L209) · [vec4.h:216](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L216)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3526bb425a89146b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_print`](../../docs/core_catalog/bindings/math.lm2#L23589)

  **Call shape [`glm_vec4_print`](../../docs/core_catalog/bindings/math.lm2#L23589):**

  ```lm2
  math\linear\cglm\vec4_print(input_vec input_ostream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [io.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-247)

  Source: [io.h:247](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/io.h#L247) · [io.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/io.h#L247)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_213d7970c35d4abd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L29193)

  reflection vector using an incident ray and a surface normal

  **Call shape [`glm_vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L29193):**

  ```lm2
  math\linear\cglm\vec4_reflect(input_v input_n input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1302)

  Source: [vec4.h:1293](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1293) · [vec4.h:1302](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1302)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_03cbc4b6fb0cb31e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_refract`](../../docs/core_catalog/bindings/math.lm2#L24068)

  computes refraction vector for an incident vector and a surface normal.

  **Result:** true if refraction occurs; false if total internal reflection occurs.

  **Call shape [`glm_vec4_refract`](../../docs/core_catalog/bindings/math.lm2#L24068):**

  ```lm2
  math\linear\cglm\vec4_refract(input_v input_n input_eta input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:1332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1332)

  Source: [vec4.h:1312](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1312) · [vec4.h:1332](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1332)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_15432721a9c0564f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L23799)

  multiply/scale vec4 vector with scalar: result = v * s

  **Call shape [`glm_vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L23799):**

  ```lm2
  math\linear\cglm\vec4_scale(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-464)

  Source: [vec4.h:455](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L455) · [vec4.h:464](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L464)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_acad670a8e7e44eb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_scale_as`](../../docs/core_catalog/bindings/math.lm2#L23807)

  make vec4 vector scale as specified: result = unit(v) * s

  **Call shape [`glm_vec4_scale_as`](../../docs/core_catalog/bindings/math.lm2#L23807):**

  ```lm2
  math\linear\cglm\vec4_scale_as(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-488)

  Source: [vec4.h:479](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L479) · [vec4.h:488](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L488)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2815f1e7de448575).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_sign`](../../docs/core_catalog/bindings/math.lm2#L29159)

  get sign of 32 bit float as +1, -1, 0

  **Call shape [`glm_vec4_sign`](../../docs/core_catalog/bindings/math.lm2#L29159):**

  ```lm2
  math\linear\cglm\vec4_sign(input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4-ext.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-239)

  Source: [vec4-ext.h:230](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L230) · [vec4-ext.h:239](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L239)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_26742df5a68de69e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L24042)

  smooth Hermite interpolation between two vectors

  **Call shape [`glm_vec4_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L24042):**

  ```lm2
  math\linear\cglm\vec4_smoothinterp(input_from input_to input_t input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1213)

  Source: [vec4.h:1201](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1201) · [vec4.h:1213](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1213)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8db61fcf4a684edd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L24051)

  smooth Hermite interpolation between two vectors (clamped)

  **Call shape [`glm_vec4_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L24051):**

  ```lm2
  math\linear\cglm\vec4_smoothinterpc(input_from input_to input_t input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:1235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1235)

  Source: [vec4.h:1223](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1223) · [vec4.h:1235](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1235)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f3a97a86906f1235).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L28943)

  threshold function with a smooth transition

  **Call shape [`glm_vec4_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L28943):**

  ```lm2
  math\linear\cglm\vec4_smoothstep(input_edge0 input_edge1 input_x input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:1194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1194)

  Source: [vec4.h:1184](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1184) · [vec4.h:1194](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1194)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d8d8eb8821ea7cc5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L14572)

  threshold function with a smooth transition (unidimensional)

  **Call shape [`glm_vec4_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L14572):**

  ```lm2
  math\linear\cglm\vec4_smoothstep_uni(input_edge0 input_edge1 input_x input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:1177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1177)

  Source: [vec4.h:1167](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1167) · [vec4.h:1177](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1177)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4ae5709fef1f8a99).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_sqrt`](../../docs/core_catalog/bindings/math.lm2#L29166)

  square root of each vector item

  **Call shape [`glm_vec4_sqrt`](../../docs/core_catalog/bindings/math.lm2#L29166):**

  ```lm2
  math\linear\cglm\vec4_sqrt(input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4-ext.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-389)

  Source: [vec4-ext.h:381](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L381) · [vec4-ext.h:389](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L389)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_25fe0f3a8fbcf180).

  **Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_step`](../../docs/core_catalog/bindings/math.lm2#L28963)

  threshold function

  **Call shape [`glm_vec4_step`](../../docs/core_catalog/bindings/math.lm2#L28963):**

  ```lm2
  math\linear\cglm\vec4_step(input_edge input_x input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:1160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1160)

  Source: [vec4.h:1151](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1151) · [vec4.h:1160](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1160)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0aba096689fa1d3f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_stepr`](../../docs/core_catalog/bindings/math.lm2#L23720)

  threshold a value with *vector* as the threshold condition is: (x < edge[i]) ? 0.0 : 1.0

  **Call shape [`glm_vec4_stepr`](../../docs/core_catalog/bindings/math.lm2#L23720):**

  ```lm2
  math\linear\cglm\vec4_stepr(input_edge input_x input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4-ext.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-355)

  Source: [vec4-ext.h:345](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L345) · [vec4-ext.h:355](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L355)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_00086266c34fba62).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_steps`](../../docs/core_catalog/bindings/math.lm2#L15050)

  threshold each vector item with scalar condition is: (x[i] < edge) ? 0.0 : 1.0

  **Call shape [`glm_vec4_steps`](../../docs/core_catalog/bindings/math.lm2#L15050):**

  ```lm2
  math\linear\cglm\vec4_steps(input_edge input_x input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4-ext.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-338)

  Source: [vec4-ext.h:328](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L328) · [vec4-ext.h:338](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L338)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c547d7aae9ca29b0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L28784)

  subtract b vector from a vector store result in dest (d = a - b)

  **Call shape [`glm_vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L28784):**

  ```lm2
  math\linear\cglm\vec4_sub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-392)

  Source: [vec4.h:383](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L383) · [vec4.h:392](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L392)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9f64275acf8cf35d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L28792)

  sub two vectors and add result to dest

  **Call shape [`glm_vec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L28792):**

  ```lm2
  math\linear\cglm\vec4_subadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-580)

  Source: [vec4.h:569](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L569) · [vec4.h:580](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L580)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c7c0bf2998044b3d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_subs`](../../docs/core_catalog/bindings/math.lm2#L23815)

  subtract scalar from v vector store result in dest (d = v - vec(s))

  **Call shape [`glm_vec4_subs`](../../docs/core_catalog/bindings/math.lm2#L23815):**

  ```lm2
  math\linear\cglm\vec4_subs(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-416)

  Source: [vec4.h:407](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L407) · [vec4.h:416](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L416)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a615d1b565231f65).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L28800)

  sub two vectors and sub result to dest

  **Call shape [`glm_vec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L28800):**

  ```lm2
  math\linear\cglm\vec4_subsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-714)

  Source: [vec4.h:703](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L703) · [vec4.h:714](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L714)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bca7479d6fbdce94).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_swap`](../../docs/core_catalog/bindings/math.lm2#L28900)

  swap two vectors

  **Call shape [`glm_vec4_swap`](../../docs/core_catalog/bindings/math.lm2#L28900):**

  ```lm2
  math\linear\cglm\vec4_swap(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:1354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1354)

  Source: [vec4.h:1349](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1349) · [vec4.h:1354](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1354)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6bd45db12f4c5259).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_swizzle`](../../docs/core_catalog/bindings/math.lm2#L23836)

  swizzle vector components

  **Call shape [`glm_vec4_swizzle`](../../docs/core_catalog/bindings/math.lm2#L23836):**

  ```lm2
  math\linear\cglm\vec4_swizzle(input_v input_mask input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:1269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1269)

  Source: [vec4.h:1258](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1258) · [vec4.h:1269](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1269)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b46e50c38b3c0999).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L29173)

  copy all members of [a] to [dest]

  **Call shape [`glm_vec4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L29173):**

  ```lm2
  math\linear\cglm\vec4_ucopy(input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-175)

  Source: [vec4.h:165](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L165) · [vec4.h:175](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d70f2a573a4bef10).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_zero`](../../docs/core_catalog/bindings/math.lm2#L29392)

  make vector zero

  **Call shape [`glm_vec4_zero`](../../docs/core_catalog/bindings/math.lm2#L29392):**

  ```lm2
  math\linear\cglm\vec4_zero(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec4.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-194)

  Source: [vec4.h:187](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L187) · [vec4.h:194](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L194)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ee4c9b60b6f7c059).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_perlin_vec4`](../../docs/core_catalog/bindings/math.lm2#L28986)

  **Call shape [`glmc_perlin_vec4`](../../docs/core_catalog/bindings/math.lm2#L28986):**

  ```lm2
  math\linear\cglm\glmc_perlin_vec4(input_point)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [noise.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fnoise.c&lang=en#line-13)

  Source: [noise.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/noise.h#L18) · [noise.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/noise.c#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e69031dee91cbd60).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_plane_normalize`](../../docs/core_catalog/bindings/math.lm2#L28971)

  **Call shape [`glmc_plane_normalize`](../../docs/core_catalog/bindings/math.lm2#L28971):**

  ```lm2
  math\linear\cglm\glmc_plane_normalize(input_plane)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [plane.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fplane.c&lang=en#line-13)

  Source: [plane.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/plane.h#L18) · [plane.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/plane.c#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_645713e6caca3aec).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

<a id="family-iv2"></a>
### Two-component integer vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v` | Input vectors of 2 integer components (`ivec2`); array `clamp` modifies it in place, while `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |

- [`math\linear\glmc_ivec2`](../../docs/core_catalog/bindings/math.lm2#L15075)

  **Call shape [`glmc_ivec2`](../../docs/core_catalog/bindings/math.lm2#L15075):**

  ```lm2
  math\linear\cglm\glmc_ivec2(input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec2.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-13)

  Source: [ivec2.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L18) · [ivec2.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec2.c#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3576f0132ca2bb9f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_abs`](../../docs/core_catalog/bindings/math.lm2#L10752)

  **Call shape [`glmc_ivec2_abs`](../../docs/core_catalog/bindings/math.lm2#L10752):**

  ```lm2
  math\linear\cglm\glmc_ivec2_abs(input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec2.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-247)

  Source: [ivec2.h:174](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L174) · [ivec2.c:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec2.c#L247)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d55e468118e34cff).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_add`](../../docs/core_catalog/bindings/math.lm2#L10388)

  **Call shape [`glmc_ivec2_add`](../../docs/core_catalog/bindings/math.lm2#L10388):**

  ```lm2
  math\linear\cglm\glmc_ivec2_add(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec2.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-49)

  Source: [ivec2.h:42](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L42) · [ivec2.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec2.c#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1ab54451e7562a4b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L10395)

  **Call shape [`glmc_ivec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L10395):**

  ```lm2
  math\linear\cglm\glmc_ivec2_addadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec2.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-103)

  Source: [ivec2.h:78](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L78) · [ivec2.c:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec2.c#L103)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a528898006187eac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_addadds`](../../docs/core_catalog/bindings/math.lm2#L15184)

  **Call shape [`glmc_ivec2_addadds`](../../docs/core_catalog/bindings/math.lm2#L15184):**

  ```lm2
  math\linear\cglm\glmc_ivec2_addadds(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec2.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-109)

  Source: [ivec2.h:82](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L82) · [ivec2.c:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec2.c#L109)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3a805e16a8dc64e6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_adds`](../../docs/core_catalog/bindings/math.lm2#L15279)

  **Call shape [`glmc_ivec2_adds`](../../docs/core_catalog/bindings/math.lm2#L15279):**

  ```lm2
  math\linear\cglm\glmc_ivec2_adds(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec2.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-55)

  Source: [ivec2.h:46](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L46) · [ivec2.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec2.c#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_babc113dc48b4529).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L10402)

  **Call shape [`glmc_ivec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L10402):**

  ```lm2
  math\linear\cglm\glmc_ivec2_addsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec2.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-163)

  Source: [ivec2.h:118](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L118) · [ivec2.c:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec2.c#L163)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e168ed610d12d603).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_addsubs`](../../docs/core_catalog/bindings/math.lm2#L15191)

  **Call shape [`glmc_ivec2_addsubs`](../../docs/core_catalog/bindings/math.lm2#L15191):**

  ```lm2
  math\linear\cglm\glmc_ivec2_addsubs(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec2.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-169)

  Source: [ivec2.h:122](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L122) · [ivec2.c:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec2.c#L169)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4356fd1aa81b7912).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L15163)

  **Call shape [`glmc_ivec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L15163):**

  ```lm2
  math\linear\cglm\glmc_ivec2_clamp(input_v input_minVal input_maxVal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec2.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-241)

  Source: [ivec2.h:170](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L170) · [ivec2.c:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec2.c#L241)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dfb8bed2a459d16c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_copy`](../../docs/core_catalog/bindings/math.lm2#L10646)

  **Call shape [`glmc_ivec2_copy`](../../docs/core_catalog/bindings/math.lm2#L10646):**

  ```lm2
  math\linear\cglm\glmc_ivec2_copy(input_a input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec2.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-19)

  Source: [ivec2.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L22) · [ivec2.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec2.c#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2b0452525d1e9530).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_cross`](../../docs/core_catalog/bindings/math.lm2#L10695)

  **Call shape [`glmc_ivec2_cross`](../../docs/core_catalog/bindings/math.lm2#L10695):**

  ```lm2
  math\linear\cglm\glmc_ivec2_cross(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec2.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-43)

  Source: [ivec2.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L38) · [ivec2.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec2.c#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fbbb56b82b5ca25a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cross product](https://en.wikipedia.org/wiki/Cross_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_distance`](../../docs/core_catalog/bindings/math.lm2#L10676)

  **Call shape [`glmc_ivec2_distance`](../../docs/core_catalog/bindings/math.lm2#L10676):**

  ```lm2
  math\linear\cglm\glmc_ivec2_distance(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec2.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-205)

  Source: [ivec2.h:146](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L146) · [ivec2.c:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec2.c#L205)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_71ab03db3c8b656a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L10701)

  **Call shape [`glmc_ivec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L10701):**

  ```lm2
  math\linear\cglm\glmc_ivec2_distance2(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec2.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-199)

  Source: [ivec2.h:142](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L142) · [ivec2.c:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec2.c#L199)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6a5095be24a74af4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_div`](../../docs/core_catalog/bindings/math.lm2#L10409)

  **Call shape [`glmc_ivec2_div`](../../docs/core_catalog/bindings/math.lm2#L10409):**

  ```lm2
  math\linear\cglm\glmc_ivec2_div(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec2.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-85)

  Source: [ivec2.h:66](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L66) · [ivec2.c:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec2.c#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a412f23ffb41bec9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_divs`](../../docs/core_catalog/bindings/math.lm2#L15286)

  **Call shape [`glmc_ivec2_divs`](../../docs/core_catalog/bindings/math.lm2#L15286):**

  ```lm2
  math\linear\cglm\glmc_ivec2_divs(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec2.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-91)

  Source: [ivec2.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L70) · [ivec2.c:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec2.c#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_43772c6189d0009e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_dot`](../../docs/core_catalog/bindings/math.lm2#L10707)

  **Call shape [`glmc_ivec2_dot`](../../docs/core_catalog/bindings/math.lm2#L10707):**

  ```lm2
  math\linear\cglm\glmc_ivec2_dot(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec2.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-37)

  Source: [ivec2.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L34) · [ivec2.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec2.c#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0a11f7057f3dfaf7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Dot product](https://en.wikipedia.org/wiki/Dot_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_eq`](../../docs/core_catalog/bindings/math.lm2#L15133)

  **Call shape [`glmc_ivec2_eq`](../../docs/core_catalog/bindings/math.lm2#L15133):**

  ```lm2
  math\linear\cglm\glmc_ivec2_eq(input_v input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec2.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-217)

  Source: [ivec2.h:154](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L154) · [ivec2.c:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec2.c#L217)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_09a70b963da21ddf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L10742)

  **Call shape [`glmc_ivec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L10742):**

  ```lm2
  math\linear\cglm\glmc_ivec2_eqv(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec2.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-223)

  Source: [ivec2.h:158](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L158) · [ivec2.c:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec2.c#L223)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7bbb2fd05117b197).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_fill`](../../docs/core_catalog/bindings/math.lm2#L15143)

  **Call shape [`glmc_ivec2_fill`](../../docs/core_catalog/bindings/math.lm2#L15143):**

  ```lm2
  math\linear\cglm\glmc_ivec2_fill(input_v input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec2.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-211)

  Source: [ivec2.h:150](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L150) · [ivec2.c:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec2.c#L211)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5a36c387655fea4b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L10416)

  **Call shape [`glmc_ivec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L10416):**

  ```lm2
  math\linear\cglm\glmc_ivec2_maxadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec2.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-139)

  Source: [ivec2.h:102](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L102) · [ivec2.c:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec2.c#L139)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ad00ac80fa2464cf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L10423)

  **Call shape [`glmc_ivec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L10423):**

  ```lm2
  math\linear\cglm\glmc_ivec2_maxsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec2.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-187)

  Source: [ivec2.h:134](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L134) · [ivec2.c:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec2.c#L187)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e753552450b7f593).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L10430)

  **Call shape [`glmc_ivec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L10430):**

  ```lm2
  math\linear\cglm\glmc_ivec2_maxv(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec2.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-229)

  Source: [ivec2.h:162](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L162) · [ivec2.c:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec2.c#L229)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9fd49e79cbcee66b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L10437)

  **Call shape [`glmc_ivec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L10437):**

  ```lm2
  math\linear\cglm\glmc_ivec2_minadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec2.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-145)

  Source: [ivec2.h:106](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L106) · [ivec2.c:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec2.c#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_50918c695c74112b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L10444)

  **Call shape [`glmc_ivec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L10444):**

  ```lm2
  math\linear\cglm\glmc_ivec2_minsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec2.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-193)

  Source: [ivec2.h:138](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L138) · [ivec2.c:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec2.c#L193)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d16c6f151bd010fe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_minv`](../../docs/core_catalog/bindings/math.lm2#L10451)

  **Call shape [`glmc_ivec2_minv`](../../docs/core_catalog/bindings/math.lm2#L10451):**

  ```lm2
  math\linear\cglm\glmc_ivec2_minv(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec2.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-235)

  Source: [ivec2.h:166](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L166) · [ivec2.c:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec2.c#L235)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_78d3662cb3e7d1e7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_mod`](../../docs/core_catalog/bindings/math.lm2#L10458)

  **Call shape [`glmc_ivec2_mod`](../../docs/core_catalog/bindings/math.lm2#L10458):**

  ```lm2
  math\linear\cglm\glmc_ivec2_mod(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec2.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-97)

  Source: [ivec2.h:74](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L74) · [ivec2.c:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec2.c#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_687dbca255f7c05c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_mul`](../../docs/core_catalog/bindings/math.lm2#L10465)

  **Call shape [`glmc_ivec2_mul`](../../docs/core_catalog/bindings/math.lm2#L10465):**

  ```lm2
  math\linear\cglm\glmc_ivec2_mul(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec2.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-73)

  Source: [ivec2.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L58) · [ivec2.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec2.c#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8e37b18a27fafa0d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L10472)

  **Call shape [`glmc_ivec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L10472):**

  ```lm2
  math\linear\cglm\glmc_ivec2_muladd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec2.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-127)

  Source: [ivec2.h:94](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L94) · [ivec2.c:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec2.c#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_44243c0fe9a4bf62).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L15198)

  **Call shape [`glmc_ivec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L15198):**

  ```lm2
  math\linear\cglm\glmc_ivec2_muladds(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec2.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-133)

  Source: [ivec2.h:98](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L98) · [ivec2.c:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec2.c#L133)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3a1d81c3e19af272).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L10479)

  **Call shape [`glmc_ivec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L10479):**

  ```lm2
  math\linear\cglm\glmc_ivec2_mulsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec2.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-175)

  Source: [ivec2.h:126](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L126) · [ivec2.c:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec2.c#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c50e93389c9fe350).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L15205)

  **Call shape [`glmc_ivec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L15205):**

  ```lm2
  math\linear\cglm\glmc_ivec2_mulsubs(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec2.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-181)

  Source: [ivec2.h:130](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L130) · [ivec2.c:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec2.c#L181)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_04ec580c81e71b6f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_one`](../../docs/core_catalog/bindings/math.lm2#L10767)

  **Call shape [`glmc_ivec2_one`](../../docs/core_catalog/bindings/math.lm2#L10767):**

  ```lm2
  math\linear\cglm\glmc_ivec2_one(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec2.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-31)

  Source: [ivec2.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L30) · [ivec2.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec2.c#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9df4fda28fc7a112).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_scale`](../../docs/core_catalog/bindings/math.lm2#L15293)

  **Call shape [`glmc_ivec2_scale`](../../docs/core_catalog/bindings/math.lm2#L15293):**

  ```lm2
  math\linear\cglm\glmc_ivec2_scale(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec2.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-79)

  Source: [ivec2.h:62](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L62) · [ivec2.c:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec2.c#L79)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0b31b50be5a24512).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_sub`](../../docs/core_catalog/bindings/math.lm2#L10486)

  **Call shape [`glmc_ivec2_sub`](../../docs/core_catalog/bindings/math.lm2#L10486):**

  ```lm2
  math\linear\cglm\glmc_ivec2_sub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec2.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-61)

  Source: [ivec2.h:50](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L50) · [ivec2.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec2.c#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_42c86441f86433d2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L10493)

  **Call shape [`glmc_ivec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L10493):**

  ```lm2
  math\linear\cglm\glmc_ivec2_subadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec2.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-115)

  Source: [ivec2.h:86](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L86) · [ivec2.c:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec2.c#L115)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b3ef6c71d77fde14).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_subadds`](../../docs/core_catalog/bindings/math.lm2#L15212)

  **Call shape [`glmc_ivec2_subadds`](../../docs/core_catalog/bindings/math.lm2#L15212):**

  ```lm2
  math\linear\cglm\glmc_ivec2_subadds(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec2.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-121)

  Source: [ivec2.h:90](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L90) · [ivec2.c:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec2.c#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cf7a6f32eadc4b6f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_subs`](../../docs/core_catalog/bindings/math.lm2#L15300)

  **Call shape [`glmc_ivec2_subs`](../../docs/core_catalog/bindings/math.lm2#L15300):**

  ```lm2
  math\linear\cglm\glmc_ivec2_subs(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec2.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-67)

  Source: [ivec2.h:54](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L54) · [ivec2.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec2.c#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ce9299716175229c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L10500)

  **Call shape [`glmc_ivec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L10500):**

  ```lm2
  math\linear\cglm\glmc_ivec2_subsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec2.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-151)

  Source: [ivec2.h:110](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L110) · [ivec2.c:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec2.c#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dbe9948c65600d0d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_subsubs`](../../docs/core_catalog/bindings/math.lm2#L15219)

  **Call shape [`glmc_ivec2_subsubs`](../../docs/core_catalog/bindings/math.lm2#L15219):**

  ```lm2
  math\linear\cglm\glmc_ivec2_subsubs(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec2.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-157)

  Source: [ivec2.h:114](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L114) · [ivec2.c:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec2.c#L157)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_42064c2f8f629c6d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_zero`](../../docs/core_catalog/bindings/math.lm2#L10772)

  **Call shape [`glmc_ivec2_zero`](../../docs/core_catalog/bindings/math.lm2#L10772):**

  ```lm2
  math\linear\cglm\glmc_ivec2_zero(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec2.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-25)

  Source: [ivec2.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L26) · [ivec2.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec2.c#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_192575bb476ce63d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

<a id="family-iv3"></a>
### Three-component integer vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v` | Input vectors of 3 integer components (`ivec3`); array `clamp` modifies it in place, while `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |

- [`math\linear\glmc_ivec3`](../../docs/core_catalog/bindings/math.lm2#L16123)

  **Call shape [`glmc_ivec3`](../../docs/core_catalog/bindings/math.lm2#L16123):**

  ```lm2
  math\linear\cglm\glmc_ivec3(input_v4 input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec3.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-13)

  Source: [ivec3.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L18) · [ivec3.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec3.c#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bf30f2aedd91cc91).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_abs`](../../docs/core_catalog/bindings/math.lm2#L11389)

  **Call shape [`glmc_ivec3_abs`](../../docs/core_catalog/bindings/math.lm2#L11389):**

  ```lm2
  math\linear\cglm\glmc_ivec3_abs(input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec3.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-253)

  Source: [ivec3.h:178](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L178) · [ivec3.c:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec3.c#L253)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a19e0878de403715).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_add`](../../docs/core_catalog/bindings/math.lm2#L11039)

  **Call shape [`glmc_ivec3_add`](../../docs/core_catalog/bindings/math.lm2#L11039):**

  ```lm2
  math\linear\cglm\glmc_ivec3_add(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec3.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-55)

  Source: [ivec3.h:46](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L46) · [ivec3.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec3.c#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_975d2b8b0562b89a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L11046)

  **Call shape [`glmc_ivec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L11046):**

  ```lm2
  math\linear\cglm\glmc_ivec3_addadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec3.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-109)

  Source: [ivec3.h:82](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L82) · [ivec3.c:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec3.c#L109)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fc408b31670c778b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_addadds`](../../docs/core_catalog/bindings/math.lm2#L15585)

  **Call shape [`glmc_ivec3_addadds`](../../docs/core_catalog/bindings/math.lm2#L15585):**

  ```lm2
  math\linear\cglm\glmc_ivec3_addadds(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec3.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-115)

  Source: [ivec3.h:86](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L86) · [ivec3.c:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec3.c#L115)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f88c7af71091c735).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_adds`](../../docs/core_catalog/bindings/math.lm2#L15680)

  **Call shape [`glmc_ivec3_adds`](../../docs/core_catalog/bindings/math.lm2#L15680):**

  ```lm2
  math\linear\cglm\glmc_ivec3_adds(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec3.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-61)

  Source: [ivec3.h:50](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L50) · [ivec3.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec3.c#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_89e1308c5787e03d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L11053)

  **Call shape [`glmc_ivec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L11053):**

  ```lm2
  math\linear\cglm\glmc_ivec3_addsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec3.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-169)

  Source: [ivec3.h:122](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L122) · [ivec3.c:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec3.c#L169)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1ff91cd5cbdba079).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_addsubs`](../../docs/core_catalog/bindings/math.lm2#L15592)

  **Call shape [`glmc_ivec3_addsubs`](../../docs/core_catalog/bindings/math.lm2#L15592):**

  ```lm2
  math\linear\cglm\glmc_ivec3_addsubs(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec3.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-175)

  Source: [ivec3.h:126](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L126) · [ivec3.c:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec3.c#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_857c00745ed7905f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L15564)

  **Call shape [`glmc_ivec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L15564):**

  ```lm2
  math\linear\cglm\glmc_ivec3_clamp(input_v input_minVal input_maxVal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec3.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-247)

  Source: [ivec3.h:174](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L174) · [ivec3.c:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec3.c#L247)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b040a82fadc870c9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_copy`](../../docs/core_catalog/bindings/math.lm2#L11297)

  **Call shape [`glmc_ivec3_copy`](../../docs/core_catalog/bindings/math.lm2#L11297):**

  ```lm2
  math\linear\cglm\glmc_ivec3_copy(input_a input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec3.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-19)

  Source: [ivec3.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L22) · [ivec3.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec3.c#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c175f46baf4f098e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_distance`](../../docs/core_catalog/bindings/math.lm2#L11327)

  **Call shape [`glmc_ivec3_distance`](../../docs/core_catalog/bindings/math.lm2#L11327):**

  ```lm2
  math\linear\cglm\glmc_ivec3_distance(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec3.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-211)

  Source: [ivec3.h:150](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L150) · [ivec3.c:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec3.c#L211)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_054b03383c263e24).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L11346)

  **Call shape [`glmc_ivec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L11346):**

  ```lm2
  math\linear\cglm\glmc_ivec3_distance2(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec3.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-205)

  Source: [ivec3.h:146](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L146) · [ivec3.c:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec3.c#L205)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_118ece7ee49763d2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_div`](../../docs/core_catalog/bindings/math.lm2#L11060)

  **Call shape [`glmc_ivec3_div`](../../docs/core_catalog/bindings/math.lm2#L11060):**

  ```lm2
  math\linear\cglm\glmc_ivec3_div(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec3.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-91)

  Source: [ivec3.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L70) · [ivec3.c:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec3.c#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0ba6b32f5ba50d05).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_divs`](../../docs/core_catalog/bindings/math.lm2#L15687)

  **Call shape [`glmc_ivec3_divs`](../../docs/core_catalog/bindings/math.lm2#L15687):**

  ```lm2
  math\linear\cglm\glmc_ivec3_divs(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec3.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-97)

  Source: [ivec3.h:74](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L74) · [ivec3.c:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec3.c#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9cd8ee1332be8fbf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_dot`](../../docs/core_catalog/bindings/math.lm2#L11352)

  **Call shape [`glmc_ivec3_dot`](../../docs/core_catalog/bindings/math.lm2#L11352):**

  ```lm2
  math\linear\cglm\glmc_ivec3_dot(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec3.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-37)

  Source: [ivec3.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L34) · [ivec3.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec3.c#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_40e3466e2606ff50).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Dot product](https://en.wikipedia.org/wiki/Dot_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_eq`](../../docs/core_catalog/bindings/math.lm2#L15534)

  **Call shape [`glmc_ivec3_eq`](../../docs/core_catalog/bindings/math.lm2#L15534):**

  ```lm2
  math\linear\cglm\glmc_ivec3_eq(input_v input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec3.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-223)

  Source: [ivec3.h:158](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L158) · [ivec3.c:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec3.c#L223)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ed783f401765a040).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L11379)

  **Call shape [`glmc_ivec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L11379):**

  ```lm2
  math\linear\cglm\glmc_ivec3_eqv(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec3.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-229)

  Source: [ivec3.h:162](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L162) · [ivec3.c:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec3.c#L229)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_93e9306bf3527819).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_fill`](../../docs/core_catalog/bindings/math.lm2#L15544)

  **Call shape [`glmc_ivec3_fill`](../../docs/core_catalog/bindings/math.lm2#L15544):**

  ```lm2
  math\linear\cglm\glmc_ivec3_fill(input_v input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec3.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-217)

  Source: [ivec3.h:154](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L154) · [ivec3.c:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec3.c#L217)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ae7dceca7dc077a7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L11067)

  **Call shape [`glmc_ivec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L11067):**

  ```lm2
  math\linear\cglm\glmc_ivec3_maxadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec3.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-145)

  Source: [ivec3.h:106](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L106) · [ivec3.c:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec3.c#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_874ce32cc45400ae).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L11074)

  **Call shape [`glmc_ivec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L11074):**

  ```lm2
  math\linear\cglm\glmc_ivec3_maxsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec3.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-193)

  Source: [ivec3.h:138](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L138) · [ivec3.c:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec3.c#L193)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_acf6bc59a1705f02).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L11081)

  **Call shape [`glmc_ivec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L11081):**

  ```lm2
  math\linear\cglm\glmc_ivec3_maxv(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec3.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-235)

  Source: [ivec3.h:166](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L166) · [ivec3.c:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec3.c#L235)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a2fdf2cb61f8d1bb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L11088)

  **Call shape [`glmc_ivec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L11088):**

  ```lm2
  math\linear\cglm\glmc_ivec3_minadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec3.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-151)

  Source: [ivec3.h:110](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L110) · [ivec3.c:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec3.c#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cdbee92e52260a32).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L11095)

  **Call shape [`glmc_ivec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L11095):**

  ```lm2
  math\linear\cglm\glmc_ivec3_minsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec3.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-199)

  Source: [ivec3.h:142](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L142) · [ivec3.c:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec3.c#L199)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_789cce10f3086f6b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_minv`](../../docs/core_catalog/bindings/math.lm2#L11102)

  **Call shape [`glmc_ivec3_minv`](../../docs/core_catalog/bindings/math.lm2#L11102):**

  ```lm2
  math\linear\cglm\glmc_ivec3_minv(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec3.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-241)

  Source: [ivec3.h:170](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L170) · [ivec3.c:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec3.c#L241)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_24281669ad275f8e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_mod`](../../docs/core_catalog/bindings/math.lm2#L11109)

  **Call shape [`glmc_ivec3_mod`](../../docs/core_catalog/bindings/math.lm2#L11109):**

  ```lm2
  math\linear\cglm\glmc_ivec3_mod(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec3.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-103)

  Source: [ivec3.h:78](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L78) · [ivec3.c:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec3.c#L103)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_66794f4ee0835a7b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_mul`](../../docs/core_catalog/bindings/math.lm2#L11116)

  **Call shape [`glmc_ivec3_mul`](../../docs/core_catalog/bindings/math.lm2#L11116):**

  ```lm2
  math\linear\cglm\glmc_ivec3_mul(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec3.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-79)

  Source: [ivec3.h:62](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L62) · [ivec3.c:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec3.c#L79)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a77ef5b1d4d26054).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L11123)

  **Call shape [`glmc_ivec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L11123):**

  ```lm2
  math\linear\cglm\glmc_ivec3_muladd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec3.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-133)

  Source: [ivec3.h:98](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L98) · [ivec3.c:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec3.c#L133)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a083294e67d27342).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L15599)

  **Call shape [`glmc_ivec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L15599):**

  ```lm2
  math\linear\cglm\glmc_ivec3_muladds(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec3.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-139)

  Source: [ivec3.h:102](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L102) · [ivec3.c:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec3.c#L139)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_40f6e24fa7024c12).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L11130)

  **Call shape [`glmc_ivec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L11130):**

  ```lm2
  math\linear\cglm\glmc_ivec3_mulsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec3.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-181)

  Source: [ivec3.h:130](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L130) · [ivec3.c:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec3.c#L181)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_70311950b7bc525b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L15606)

  **Call shape [`glmc_ivec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L15606):**

  ```lm2
  math\linear\cglm\glmc_ivec3_mulsubs(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec3.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-187)

  Source: [ivec3.h:134](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L134) · [ivec3.c:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec3.c#L187)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_45371c57a0ee03e1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_norm`](../../docs/core_catalog/bindings/math.lm2#L11405)

  **Call shape [`glmc_ivec3_norm`](../../docs/core_catalog/bindings/math.lm2#L11405):**

  ```lm2
  math\linear\cglm\glmc_ivec3_norm(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec3.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-49)

  Source: [ivec3.h:42](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L42) · [ivec3.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec3.c#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_01b2d0f907de55a9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L11410)

  **Call shape [`glmc_ivec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L11410):**

  ```lm2
  math\linear\cglm\glmc_ivec3_norm2(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec3.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-43)

  Source: [ivec3.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L38) · [ivec3.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec3.c#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_45dfcf5322541159).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_one`](../../docs/core_catalog/bindings/math.lm2#L11432)

  **Call shape [`glmc_ivec3_one`](../../docs/core_catalog/bindings/math.lm2#L11432):**

  ```lm2
  math\linear\cglm\glmc_ivec3_one(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec3.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-31)

  Source: [ivec3.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L30) · [ivec3.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec3.c#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8ba3350c8dfe2733).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_scale`](../../docs/core_catalog/bindings/math.lm2#L15694)

  **Call shape [`glmc_ivec3_scale`](../../docs/core_catalog/bindings/math.lm2#L15694):**

  ```lm2
  math\linear\cglm\glmc_ivec3_scale(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec3.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-85)

  Source: [ivec3.h:66](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L66) · [ivec3.c:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec3.c#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_020f08b8a04faaa4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_sub`](../../docs/core_catalog/bindings/math.lm2#L11137)

  **Call shape [`glmc_ivec3_sub`](../../docs/core_catalog/bindings/math.lm2#L11137):**

  ```lm2
  math\linear\cglm\glmc_ivec3_sub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec3.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-67)

  Source: [ivec3.h:54](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L54) · [ivec3.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec3.c#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_aba4bd1f70cb5514).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L11144)

  **Call shape [`glmc_ivec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L11144):**

  ```lm2
  math\linear\cglm\glmc_ivec3_subadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec3.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-121)

  Source: [ivec3.h:90](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L90) · [ivec3.c:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec3.c#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_da6a880d0573ae67).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_subadds`](../../docs/core_catalog/bindings/math.lm2#L15613)

  **Call shape [`glmc_ivec3_subadds`](../../docs/core_catalog/bindings/math.lm2#L15613):**

  ```lm2
  math\linear\cglm\glmc_ivec3_subadds(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec3.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-127)

  Source: [ivec3.h:94](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L94) · [ivec3.c:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec3.c#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_735acdab41879243).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_subs`](../../docs/core_catalog/bindings/math.lm2#L15701)

  **Call shape [`glmc_ivec3_subs`](../../docs/core_catalog/bindings/math.lm2#L15701):**

  ```lm2
  math\linear\cglm\glmc_ivec3_subs(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec3.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-73)

  Source: [ivec3.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L58) · [ivec3.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec3.c#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b80592886a17545a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L11151)

  **Call shape [`glmc_ivec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L11151):**

  ```lm2
  math\linear\cglm\glmc_ivec3_subsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec3.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-157)

  Source: [ivec3.h:114](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L114) · [ivec3.c:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec3.c#L157)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6b5579cbc35b197a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_subsubs`](../../docs/core_catalog/bindings/math.lm2#L15620)

  **Call shape [`glmc_ivec3_subsubs`](../../docs/core_catalog/bindings/math.lm2#L15620):**

  ```lm2
  math\linear\cglm\glmc_ivec3_subsubs(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec3.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-163)

  Source: [ivec3.h:118](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L118) · [ivec3.c:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec3.c#L163)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d56d3ba7fa25ae74).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_zero`](../../docs/core_catalog/bindings/math.lm2#L11437)

  **Call shape [`glmc_ivec3_zero`](../../docs/core_catalog/bindings/math.lm2#L11437):**

  ```lm2
  math\linear\cglm\glmc_ivec3_zero(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec3.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-25)

  Source: [ivec3.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L26) · [ivec3.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec3.c#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8c68680b09ca3b93).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

<a id="family-iv4"></a>
### Four-component integer vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v` | Input vectors of 4 integer components (`ivec4`); array `clamp` modifies it in place, while `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |

- [`math\linear\glmc_ivec4`](../../docs/core_catalog/bindings/math.lm2#L15746)

  **Call shape [`glmc_ivec4`](../../docs/core_catalog/bindings/math.lm2#L15746):**

  ```lm2
  math\linear\cglm\glmc_ivec4(input_v3 input_last input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec4.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-13)

  Source: [ivec4.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L18) · [ivec4.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec4.c#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1d34a2ed0bbdc76d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_abs`](../../docs/core_catalog/bindings/math.lm2#L11994)

  **Call shape [`glmc_ivec4_abs`](../../docs/core_catalog/bindings/math.lm2#L11994):**

  ```lm2
  math\linear\cglm\glmc_ivec4_abs(input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec4.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-199)

  Source: [ivec4.h:142](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L142) · [ivec4.c:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec4.c#L199)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_882bf0b660bbc1c2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_add`](../../docs/core_catalog/bindings/math.lm2#L11711)

  **Call shape [`glmc_ivec4_add`](../../docs/core_catalog/bindings/math.lm2#L11711):**

  ```lm2
  math\linear\cglm\glmc_ivec4_add(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec4.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-37)

  Source: [ivec4.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L34) · [ivec4.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec4.c#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2f3b6a62ecedd1ba).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L11718)

  **Call shape [`glmc_ivec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L11718):**

  ```lm2
  math\linear\cglm\glmc_ivec4_addadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec4.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-73)

  Source: [ivec4.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L58) · [ivec4.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec4.c#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_030d7f7913440b89).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_addadds`](../../docs/core_catalog/bindings/math.lm2#L15979)

  **Call shape [`glmc_ivec4_addadds`](../../docs/core_catalog/bindings/math.lm2#L15979):**

  ```lm2
  math\linear\cglm\glmc_ivec4_addadds(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec4.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-79)

  Source: [ivec4.h:62](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L62) · [ivec4.c:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec4.c#L79)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ef295c9b9b84cd7a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_adds`](../../docs/core_catalog/bindings/math.lm2#L16074)

  **Call shape [`glmc_ivec4_adds`](../../docs/core_catalog/bindings/math.lm2#L16074):**

  ```lm2
  math\linear\cglm\glmc_ivec4_adds(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec4.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-43)

  Source: [ivec4.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L38) · [ivec4.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec4.c#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_153c5f6b365a27bd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L11725)

  **Call shape [`glmc_ivec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L11725):**

  ```lm2
  math\linear\cglm\glmc_ivec4_addsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec4.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-133)

  Source: [ivec4.h:98](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L98) · [ivec4.c:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec4.c#L133)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2a9ae7217f3ea68f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_addsubs`](../../docs/core_catalog/bindings/math.lm2#L15986)

  **Call shape [`glmc_ivec4_addsubs`](../../docs/core_catalog/bindings/math.lm2#L15986):**

  ```lm2
  math\linear\cglm\glmc_ivec4_addsubs(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec4.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-139)

  Source: [ivec4.h:102](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L102) · [ivec4.c:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec4.c#L139)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_614f9db691f15b12).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L15958)

  **Call shape [`glmc_ivec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L15958):**

  ```lm2
  math\linear\cglm\glmc_ivec4_clamp(input_v input_minVal input_maxVal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec4.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-193)

  Source: [ivec4.h:138](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L138) · [ivec4.c:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec4.c#L193)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_eb127e570c3cdf3e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_copy`](../../docs/core_catalog/bindings/math.lm2#L11939)

  **Call shape [`glmc_ivec4_copy`](../../docs/core_catalog/bindings/math.lm2#L11939):**

  ```lm2
  math\linear\cglm\glmc_ivec4_copy(input_a input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec4.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-19)

  Source: [ivec4.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L22) · [ivec4.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec4.c#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4c90df8eb8f464b1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_distance`](../../docs/core_catalog/bindings/math.lm2#L11957)

  **Call shape [`glmc_ivec4_distance`](../../docs/core_catalog/bindings/math.lm2#L11957):**

  ```lm2
  math\linear\cglm\glmc_ivec4_distance(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec4.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-175)

  Source: [ivec4.h:126](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L126) · [ivec4.c:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec4.c#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4522a13add486dbb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L11976)

  **Call shape [`glmc_ivec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L11976):**

  ```lm2
  math\linear\cglm\glmc_ivec4_distance2(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec4.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-169)

  Source: [ivec4.h:122](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L122) · [ivec4.c:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec4.c#L169)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fad8944a682d792d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L11732)

  **Call shape [`glmc_ivec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L11732):**

  ```lm2
  math\linear\cglm\glmc_ivec4_maxadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec4.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-109)

  Source: [ivec4.h:82](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L82) · [ivec4.c:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec4.c#L109)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a6e1dd664e13fcd0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L11739)

  **Call shape [`glmc_ivec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L11739):**

  ```lm2
  math\linear\cglm\glmc_ivec4_maxsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec4.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-157)

  Source: [ivec4.h:114](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L114) · [ivec4.c:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec4.c#L157)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f7817c3c703aa7ef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L11746)

  **Call shape [`glmc_ivec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L11746):**

  ```lm2
  math\linear\cglm\glmc_ivec4_maxv(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec4.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-181)

  Source: [ivec4.h:130](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L130) · [ivec4.c:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec4.c#L181)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c49201ae03a05c30).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L11753)

  **Call shape [`glmc_ivec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L11753):**

  ```lm2
  math\linear\cglm\glmc_ivec4_minadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec4.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-115)

  Source: [ivec4.h:86](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L86) · [ivec4.c:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec4.c#L115)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_418497449a5a38d2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L11760)

  **Call shape [`glmc_ivec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L11760):**

  ```lm2
  math\linear\cglm\glmc_ivec4_minsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec4.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-163)

  Source: [ivec4.h:118](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L118) · [ivec4.c:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec4.c#L163)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_864f2d962c6beb8d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_minv`](../../docs/core_catalog/bindings/math.lm2#L11767)

  **Call shape [`glmc_ivec4_minv`](../../docs/core_catalog/bindings/math.lm2#L11767):**

  ```lm2
  math\linear\cglm\glmc_ivec4_minv(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec4.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-187)

  Source: [ivec4.h:134](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L134) · [ivec4.c:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec4.c#L187)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3565a6ad25ad59ff).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_mul`](../../docs/core_catalog/bindings/math.lm2#L11774)

  **Call shape [`glmc_ivec4_mul`](../../docs/core_catalog/bindings/math.lm2#L11774):**

  ```lm2
  math\linear\cglm\glmc_ivec4_mul(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec4.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-61)

  Source: [ivec4.h:50](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L50) · [ivec4.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec4.c#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4cade4ea3c759903).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L11781)

  **Call shape [`glmc_ivec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L11781):**

  ```lm2
  math\linear\cglm\glmc_ivec4_muladd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec4.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-97)

  Source: [ivec4.h:74](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L74) · [ivec4.c:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec4.c#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_88dbfe435a6f20b4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L15993)

  **Call shape [`glmc_ivec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L15993):**

  ```lm2
  math\linear\cglm\glmc_ivec4_muladds(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec4.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-103)

  Source: [ivec4.h:78](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L78) · [ivec4.c:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec4.c#L103)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_87cfb58129fc5239).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L11788)

  **Call shape [`glmc_ivec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L11788):**

  ```lm2
  math\linear\cglm\glmc_ivec4_mulsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec4.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-145)

  Source: [ivec4.h:106](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L106) · [ivec4.c:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec4.c#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b4936d8c663a8328).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L16000)

  **Call shape [`glmc_ivec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L16000):**

  ```lm2
  math\linear\cglm\glmc_ivec4_mulsubs(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec4.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-151)

  Source: [ivec4.h:110](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L110) · [ivec4.c:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec4.c#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3e8a5cdbbd0d1469).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_one`](../../docs/core_catalog/bindings/math.lm2#L12009)

  **Call shape [`glmc_ivec4_one`](../../docs/core_catalog/bindings/math.lm2#L12009):**

  ```lm2
  math\linear\cglm\glmc_ivec4_one(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec4.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-31)

  Source: [ivec4.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L30) · [ivec4.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec4.c#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a16091969862dda3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_scale`](../../docs/core_catalog/bindings/math.lm2#L16081)

  **Call shape [`glmc_ivec4_scale`](../../docs/core_catalog/bindings/math.lm2#L16081):**

  ```lm2
  math\linear\cglm\glmc_ivec4_scale(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec4.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-67)

  Source: [ivec4.h:54](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L54) · [ivec4.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec4.c#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d813951daf31790a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_sub`](../../docs/core_catalog/bindings/math.lm2#L11795)

  **Call shape [`glmc_ivec4_sub`](../../docs/core_catalog/bindings/math.lm2#L11795):**

  ```lm2
  math\linear\cglm\glmc_ivec4_sub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec4.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-49)

  Source: [ivec4.h:42](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L42) · [ivec4.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec4.c#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_81348f32155f6576).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L11802)

  **Call shape [`glmc_ivec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L11802):**

  ```lm2
  math\linear\cglm\glmc_ivec4_subadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec4.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-85)

  Source: [ivec4.h:66](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L66) · [ivec4.c:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec4.c#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f9d3640db81003a9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_subadds`](../../docs/core_catalog/bindings/math.lm2#L16007)

  **Call shape [`glmc_ivec4_subadds`](../../docs/core_catalog/bindings/math.lm2#L16007):**

  ```lm2
  math\linear\cglm\glmc_ivec4_subadds(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec4.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-91)

  Source: [ivec4.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L70) · [ivec4.c:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec4.c#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0a4e60a0e34b8751).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_subs`](../../docs/core_catalog/bindings/math.lm2#L16088)

  **Call shape [`glmc_ivec4_subs`](../../docs/core_catalog/bindings/math.lm2#L16088):**

  ```lm2
  math\linear\cglm\glmc_ivec4_subs(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec4.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-55)

  Source: [ivec4.h:46](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L46) · [ivec4.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec4.c#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b640f0726a4b9a1d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L11809)

  **Call shape [`glmc_ivec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L11809):**

  ```lm2
  math\linear\cglm\glmc_ivec4_subsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec4.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-121)

  Source: [ivec4.h:90](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L90) · [ivec4.c:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec4.c#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a75214a68e984407).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_subsubs`](../../docs/core_catalog/bindings/math.lm2#L16014)

  **Call shape [`glmc_ivec4_subsubs`](../../docs/core_catalog/bindings/math.lm2#L16014):**

  ```lm2
  math\linear\cglm\glmc_ivec4_subsubs(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec4.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-127)

  Source: [ivec4.h:94](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L94) · [ivec4.c:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec4.c#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_344bf07e22e40624).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_zero`](../../docs/core_catalog/bindings/math.lm2#L12014)

  **Call shape [`glmc_ivec4_zero`](../../docs/core_catalog/bindings/math.lm2#L12014):**

  ```lm2
  math\linear\cglm\glmc_ivec4_zero(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ivec4.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-25)

  Source: [ivec4.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L26) · [ivec4.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ivec4.c#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0ec3518ba1f6d458).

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

- [`math\linear\glmc_perlin_vec2`](../../docs/core_catalog/bindings/math.lm2#L25817)

  **Call shape [`glmc_perlin_vec2`](../../docs/core_catalog/bindings/math.lm2#L25817):**

  ```lm2
  math\linear\cglm\glmc_perlin_vec2(input_point)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [noise.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fnoise.c&lang=en#line-25)

  Source: [noise.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/noise.h#L26) · [noise.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/noise.c#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f81ffb214847ae2b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2`](../../docs/core_catalog/bindings/math.lm2#L14873)

  **Call shape [`glmc_vec2`](../../docs/core_catalog/bindings/math.lm2#L14873):**

  ```lm2
  math\linear\cglm\glmc_vec2(input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-13)

  Source: [vec2.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L18) · [vec2.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0c34cc367c21567f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_abs`](../../docs/core_catalog/bindings/math.lm2#L25834)

  **Call shape [`glmc_vec2_abs`](../../docs/core_catalog/bindings/math.lm2#L25834):**

  ```lm2
  math\linear\cglm\glmc_vec2_abs(input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-272)

  Source: [vec2.h:190](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L190) · [vec2.c:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L272)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2a05319e13d68044).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_add`](../../docs/core_catalog/bindings/math.lm2#L25372)

  **Call shape [`glmc_vec2_add`](../../docs/core_catalog/bindings/math.lm2#L25372):**

  ```lm2
  math\linear\cglm\glmc_vec2_add(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-79)

  Source: [vec2.h:62](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L62) · [vec2.c:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L79)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2fd38ae187f5663e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L25379)

  **Call shape [`glmc_vec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L25379):**

  ```lm2
  math\linear\cglm\glmc_vec2_addadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-133)

  Source: [vec2.h:98](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L98) · [vec2.c:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L133)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a5e92c438a92e0d4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_adds`](../../docs/core_catalog/bindings/math.lm2#L20575)

  **Call shape [`glmc_vec2_adds`](../../docs/core_catalog/bindings/math.lm2#L20575):**

  ```lm2
  math\linear\cglm\glmc_vec2_adds(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-85)

  Source: [vec2.h:66](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L66) · [vec2.c:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_74bbd3a26d4a44a1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L25386)

  **Call shape [`glmc_vec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L25386):**

  ```lm2
  math\linear\cglm\glmc_vec2_addsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-175)

  Source: [vec2.h:126](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L126) · [vec2.c:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3913b4c3806e8efa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_center`](../../docs/core_catalog/bindings/math.lm2#L25393)

  **Call shape [`glmc_vec2_center`](../../docs/core_catalog/bindings/math.lm2#L25393):**

  ```lm2
  math\linear\cglm\glmc_vec2_center(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-236)

  Source: [vec2.h:166](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L166) · [vec2.c:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L236)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e211504239fccafd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L20479)

  **Call shape [`glmc_vec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L20479):**

  ```lm2
  math\linear\cglm\glmc_vec2_clamp(input_v input_minval input_maxval)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-266)

  Source: [vec2.h:186](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L186) · [vec2.c:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L266)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2f7cd18e464e63f4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_complex_conjugate`](../../docs/core_catalog/bindings/math.lm2#L25660)

  **Call shape [`glmc_vec2_complex_conjugate`](../../docs/core_catalog/bindings/math.lm2#L25660):**

  ```lm2
  math\linear\cglm\glmc_vec2_complex_conjugate(input_a input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-338)

  Source: [vec2.h:234](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L234) · [vec2.c:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L338)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1a225652db4f68d2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_complex_div`](../../docs/core_catalog/bindings/math.lm2#L25400)

  **Call shape [`glmc_vec2_complex_div`](../../docs/core_catalog/bindings/math.lm2#L25400):**

  ```lm2
  math\linear\cglm\glmc_vec2_complex_div(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-332)

  Source: [vec2.h:230](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L230) · [vec2.c:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L332)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4518f75d83fb3edf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_complex_mul`](../../docs/core_catalog/bindings/math.lm2#L25407)

  **Call shape [`glmc_vec2_complex_mul`](../../docs/core_catalog/bindings/math.lm2#L25407):**

  ```lm2
  math\linear\cglm\glmc_vec2_complex_mul(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-326)

  Source: [vec2.h:226](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L226) · [vec2.c:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L326)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2852f235d3b70fd6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_copy`](../../docs/core_catalog/bindings/math.lm2#L25666)

  **Call shape [`glmc_vec2_copy`](../../docs/core_catalog/bindings/math.lm2#L25666):**

  ```lm2
  math\linear\cglm\glmc_vec2_copy(input_a input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-37)

  Source: [vec2.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L34) · [vec2.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fc16b3e07fc39a9b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_cross`](../../docs/core_catalog/bindings/math.lm2#L25710)

  **Call shape [`glmc_vec2_cross`](../../docs/core_catalog/bindings/math.lm2#L25710):**

  ```lm2
  math\linear\cglm\glmc_vec2_cross(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-61)

  Source: [vec2.h:50](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L50) · [vec2.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_121f0363d438f6f3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cross product](https://en.wikipedia.org/wiki/Cross_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_distance`](../../docs/core_catalog/bindings/math.lm2#L25716)

  **Call shape [`glmc_vec2_distance`](../../docs/core_catalog/bindings/math.lm2#L25716):**

  ```lm2
  math\linear\cglm\glmc_vec2_distance(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-248)

  Source: [vec2.h:174](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L174) · [vec2.c:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L248)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6882403304de91a8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L25722)

  **Call shape [`glmc_vec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L25722):**

  ```lm2
  math\linear\cglm\glmc_vec2_distance2(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-242)

  Source: [vec2.h:170](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L170) · [vec2.c:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L242)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_759c65595ad584f8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_div`](../../docs/core_catalog/bindings/math.lm2#L25414)

  **Call shape [`glmc_vec2_div`](../../docs/core_catalog/bindings/math.lm2#L25414):**

  ```lm2
  math\linear\cglm\glmc_vec2_div(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-121)

  Source: [vec2.h:90](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L90) · [vec2.c:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3c36fcda683ce77f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_divs`](../../docs/core_catalog/bindings/math.lm2#L20582)

  **Call shape [`glmc_vec2_divs`](../../docs/core_catalog/bindings/math.lm2#L20582):**

  ```lm2
  math\linear\cglm\glmc_vec2_divs(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-127)

  Source: [vec2.h:94](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L94) · [vec2.c:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_97b8af3e6854c6c1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_dot`](../../docs/core_catalog/bindings/math.lm2#L25728)

  **Call shape [`glmc_vec2_dot`](../../docs/core_catalog/bindings/math.lm2#L25728):**

  ```lm2
  math\linear\cglm\glmc_vec2_dot(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-55)

  Source: [vec2.h:46](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L46) · [vec2.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4a3acce88a41dbd1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Dot product](https://en.wikipedia.org/wiki/Dot_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_eq`](../../docs/core_catalog/bindings/math.lm2#L20449)

  **Call shape [`glmc_vec2_eq`](../../docs/core_catalog/bindings/math.lm2#L20449):**

  ```lm2
  math\linear\cglm\glmc_vec2_eq(input_v input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-25)

  Source: [vec2.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L26) · [vec2.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7e47bcd0f6d7fcf0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L25771)

  **Call shape [`glmc_vec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L25771):**

  ```lm2
  math\linear\cglm\glmc_vec2_eqv(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-31)

  Source: [vec2.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L30) · [vec2.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8d2c5dedc608d6b0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_fill`](../../docs/core_catalog/bindings/math.lm2#L20459)

  **Call shape [`glmc_vec2_fill`](../../docs/core_catalog/bindings/math.lm2#L20459):**

  ```lm2
  math\linear\cglm\glmc_vec2_fill(input_v input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-19)

  Source: [vec2.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L22) · [vec2.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f8b21a25ccfacd10).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_floor`](../../docs/core_catalog/bindings/math.lm2#L25840)

  **Call shape [`glmc_vec2_floor`](../../docs/core_catalog/bindings/math.lm2#L25840):**

  ```lm2
  math\linear\cglm\glmc_vec2_floor(input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-284)

  Source: [vec2.h:198](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L198) · [vec2.c:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L284)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_02490a3f4aaa6185).

  **Further reading:** [DevDocs: floor (related C operation)](https://devdocs.io/c/numeric/math/floor) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_fract`](../../docs/core_catalog/bindings/math.lm2#L25846)

  **Call shape [`glmc_vec2_fract`](../../docs/core_catalog/bindings/math.lm2#L25846):**

  ```lm2
  math\linear\cglm\glmc_vec2_fract(input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-278)

  Source: [vec2.h:194](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L194) · [vec2.c:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L278)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9cf4a89d71ad2b1b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_lerp`](../../docs/core_catalog/bindings/math.lm2#L20717)

  **Call shape [`glmc_vec2_lerp`](../../docs/core_catalog/bindings/math.lm2#L20717):**

  ```lm2
  math\linear\cglm\glmc_vec2_lerp(input_from input_to input_t input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-320)

  Source: [vec2.h:210](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L210) · [vec2.c:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L320)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_79c08a76d785325a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_make`](../../docs/core_catalog/bindings/math.lm2#L13891)

  **Call shape [`glmc_vec2_make`](../../docs/core_catalog/bindings/math.lm2#L13891):**

  ```lm2
  math\linear\cglm\glmc_vec2_make(input_src input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-344)

  Source: [vec2.h:238](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L238) · [vec2.c:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L344)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4e00c95d7519d9de).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L25421)

  **Call shape [`glmc_vec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L25421):**

  ```lm2
  math\linear\cglm\glmc_vec2_maxadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-157)

  Source: [vec2.h:114](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L114) · [vec2.c:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L157)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_177a3b6e1ec05b6d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L25428)

  **Call shape [`glmc_vec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L25428):**

  ```lm2
  math\linear\cglm\glmc_vec2_maxsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-193)

  Source: [vec2.h:138](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L138) · [vec2.c:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L193)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3103f2df07b1c82a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L25435)

  **Call shape [`glmc_vec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L25435):**

  ```lm2
  math\linear\cglm\glmc_vec2_maxv(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-254)

  Source: [vec2.h:178](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L178) · [vec2.c:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L254)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dcad1a3e98cce583).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L25442)

  **Call shape [`glmc_vec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L25442):**

  ```lm2
  math\linear\cglm\glmc_vec2_minadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-163)

  Source: [vec2.h:118](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L118) · [vec2.c:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L163)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_13246bbd7b6fcaae).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L25449)

  **Call shape [`glmc_vec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L25449):**

  ```lm2
  math\linear\cglm\glmc_vec2_minsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-199)

  Source: [vec2.h:142](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L142) · [vec2.c:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L199)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f131d32f6c00ef39).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_minv`](../../docs/core_catalog/bindings/math.lm2#L25456)

  **Call shape [`glmc_vec2_minv`](../../docs/core_catalog/bindings/math.lm2#L25456):**

  ```lm2
  math\linear\cglm\glmc_vec2_minv(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-260)

  Source: [vec2.h:182](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L182) · [vec2.c:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L260)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8a4a4987e816e0e6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_mods`](../../docs/core_catalog/bindings/math.lm2#L20589)

  **Call shape [`glmc_vec2_mods`](../../docs/core_catalog/bindings/math.lm2#L20589):**

  ```lm2
  math\linear\cglm\glmc_vec2_mods(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-290)

  Source: [vec2.h:202](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L202) · [vec2.c:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L290)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8d8644d7ef1471dc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_mul`](../../docs/core_catalog/bindings/math.lm2#L25463)

  **Call shape [`glmc_vec2_mul`](../../docs/core_catalog/bindings/math.lm2#L25463):**

  ```lm2
  math\linear\cglm\glmc_vec2_mul(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-103)

  Source: [vec2.h:78](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L78) · [vec2.c:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L103)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_45dc4ffd4678f7dc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L25470)

  **Call shape [`glmc_vec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L25470):**

  ```lm2
  math\linear\cglm\glmc_vec2_muladd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-145)

  Source: [vec2.h:106](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L106) · [vec2.c:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e58b9179cc872d1b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L20500)

  **Call shape [`glmc_vec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L20500):**

  ```lm2
  math\linear\cglm\glmc_vec2_muladds(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-151)

  Source: [vec2.h:110](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L110) · [vec2.c:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_285e016cadf3f276).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L25477)

  **Call shape [`glmc_vec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L25477):**

  ```lm2
  math\linear\cglm\glmc_vec2_mulsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-181)

  Source: [vec2.h:130](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L130) · [vec2.c:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L181)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4292f767c8ad20c0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L20507)

  **Call shape [`glmc_vec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L20507):**

  ```lm2
  math\linear\cglm\glmc_vec2_mulsubs(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-187)

  Source: [vec2.h:134](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L134) · [vec2.c:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L187)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5d9fb0cb38fab667).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_negate`](../../docs/core_catalog/bindings/math.lm2#L25996)

  **Call shape [`glmc_vec2_negate`](../../docs/core_catalog/bindings/math.lm2#L25996):**

  ```lm2
  math\linear\cglm\glmc_vec2_negate(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-212)

  Source: [vec2.h:150](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L150) · [vec2.c:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L212)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3e07caee11c52755).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_negate_to`](../../docs/core_catalog/bindings/math.lm2#L25852)

  **Call shape [`glmc_vec2_negate_to`](../../docs/core_catalog/bindings/math.lm2#L25852):**

  ```lm2
  math\linear\cglm\glmc_vec2_negate_to(input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-206)

  Source: [vec2.h:146](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L146) · [vec2.c:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L206)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e7ff280480b619ec).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L25964)

  **Call shape [`glmc_vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L25964):**

  ```lm2
  math\linear\cglm\glmc_vec2_norm(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-73)

  Source: [vec2.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L58) · [vec2.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bf04c6fccce28728).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_norm2`](../../docs/core_catalog/bindings/math.lm2#L25969)

  **Call shape [`glmc_vec2_norm2`](../../docs/core_catalog/bindings/math.lm2#L25969):**

  ```lm2
  math\linear\cglm\glmc_vec2_norm2(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-67)

  Source: [vec2.h:54](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L54) · [vec2.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5a6a39aea6a47222).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_normalize`](../../docs/core_catalog/bindings/math.lm2#L26001)

  **Call shape [`glmc_vec2_normalize`](../../docs/core_catalog/bindings/math.lm2#L26001):**

  ```lm2
  math\linear\cglm\glmc_vec2_normalize(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-218)

  Source: [vec2.h:154](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L154) · [vec2.c:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L218)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6896f2647298d69e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L25858)

  **Call shape [`glmc_vec2_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L25858):**

  ```lm2
  math\linear\cglm\glmc_vec2_normalize_to(input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-224)

  Source: [vec2.h:158](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L158) · [vec2.c:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L224)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_465f3aab8b91a80a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_one`](../../docs/core_catalog/bindings/math.lm2#L26006)

  **Call shape [`glmc_vec2_one`](../../docs/core_catalog/bindings/math.lm2#L26006):**

  ```lm2
  math\linear\cglm\glmc_vec2_one(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-49)

  Source: [vec2.h:42](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L42) · [vec2.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fbe942fb33385d46).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_reflect`](../../docs/core_catalog/bindings/math.lm2#L25919)

  **Call shape [`glmc_vec2_reflect`](../../docs/core_catalog/bindings/math.lm2#L25919):**

  ```lm2
  math\linear\cglm\glmc_vec2_reflect(input_v input_n input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-350)

  Source: [vec2.h:242](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L242) · [vec2.c:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L350)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c1f4c9bc1889cd59).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_refract`](../../docs/core_catalog/bindings/math.lm2#L20758)

  **Call shape [`glmc_vec2_refract`](../../docs/core_catalog/bindings/math.lm2#L20758):**

  ```lm2
  math\linear\cglm\glmc_vec2_refract(input_v input_n input_eta input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-356)

  Source: [vec2.h:246](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L246) · [vec2.c:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L356)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_41fc7240a42f49c9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_rotate`](../../docs/core_catalog/bindings/math.lm2#L20555)

  **Call shape [`glmc_vec2_rotate`](../../docs/core_catalog/bindings/math.lm2#L20555):**

  ```lm2
  math\linear\cglm\glmc_vec2_rotate(input_v input_angle input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-230)

  Source: [vec2.h:162](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L162) · [vec2.c:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L230)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2527410e40a329fd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L20596)

  **Call shape [`glmc_vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L20596):**

  ```lm2
  math\linear\cglm\glmc_vec2_scale(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-109)

  Source: [vec2.h:82](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L82) · [vec2.c:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L109)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a9f22638e04e7272).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_scale_as`](../../docs/core_catalog/bindings/math.lm2#L20603)

  **Call shape [`glmc_vec2_scale_as`](../../docs/core_catalog/bindings/math.lm2#L20603):**

  ```lm2
  math\linear\cglm\glmc_vec2_scale_as(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-115)

  Source: [vec2.h:86](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L86) · [vec2.c:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L115)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bcdc3f07846052a6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_step`](../../docs/core_catalog/bindings/math.lm2#L25800)

  **Call shape [`glmc_vec2_step`](../../docs/core_catalog/bindings/math.lm2#L25800):**

  ```lm2
  math\linear\cglm\glmc_vec2_step(input_edge input_x input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-296)

  Source: [vec2.h:214](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L214) · [vec2.c:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L296)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_28b6b0ccbd1b62b8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_stepr`](../../docs/core_catalog/bindings/math.lm2#L20535)

  **Call shape [`glmc_vec2_stepr`](../../docs/core_catalog/bindings/math.lm2#L20535):**

  ```lm2
  math\linear\cglm\glmc_vec2_stepr(input_edge input_x input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-308)

  Source: [vec2.h:222](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L222) · [vec2.c:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L308)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_52753903f860bfbf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_steps`](../../docs/core_catalog/bindings/math.lm2#L14893)

  **Call shape [`glmc_vec2_steps`](../../docs/core_catalog/bindings/math.lm2#L14893):**

  ```lm2
  math\linear\cglm\glmc_vec2_steps(input_edge input_x input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-302)

  Source: [vec2.h:218](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L218) · [vec2.c:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L302)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_da6384c760edf75e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L25484)

  **Call shape [`glmc_vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L25484):**

  ```lm2
  math\linear\cglm\glmc_vec2_sub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-91)

  Source: [vec2.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L70) · [vec2.c:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e9fcfda3e5ce8299).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L25491)

  **Call shape [`glmc_vec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L25491):**

  ```lm2
  math\linear\cglm\glmc_vec2_subadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-139)

  Source: [vec2.h:102](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L102) · [vec2.c:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L139)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5548eb5a1184f7d7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_subs`](../../docs/core_catalog/bindings/math.lm2#L20610)

  **Call shape [`glmc_vec2_subs`](../../docs/core_catalog/bindings/math.lm2#L20610):**

  ```lm2
  math\linear\cglm\glmc_vec2_subs(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-97)

  Source: [vec2.h:74](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L74) · [vec2.c:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6f026e57d76d087d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L25498)

  **Call shape [`glmc_vec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L25498):**

  ```lm2
  math\linear\cglm\glmc_vec2_subsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-169)

  Source: [vec2.h:122](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L122) · [vec2.c:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L169)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4a32e44ac1a8c59f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_swap`](../../docs/core_catalog/bindings/math.lm2#L25781)

  **Call shape [`glmc_vec2_swap`](../../docs/core_catalog/bindings/math.lm2#L25781):**

  ```lm2
  math\linear\cglm\glmc_vec2_swap(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-362)

  Source: [vec2.h:250](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L250) · [vec2.c:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L362)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e2d3be265221bb1f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_swizzle`](../../docs/core_catalog/bindings/math.lm2#L20671)

  **Call shape [`glmc_vec2_swizzle`](../../docs/core_catalog/bindings/math.lm2#L20671):**

  ```lm2
  math\linear\cglm\glmc_vec2_swizzle(input_v input_mask input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-314)

  Source: [vec2.h:206](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L206) · [vec2.c:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L314)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8fefd0d0a0efe700).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_zero`](../../docs/core_catalog/bindings/math.lm2#L26011)

  **Call shape [`glmc_vec2_zero`](../../docs/core_catalog/bindings/math.lm2#L26011):**

  ```lm2
  math\linear\cglm\glmc_vec2_zero(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec2.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-43)

  Source: [vec2.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L38) · [vec2.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec2.c#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ce1bba3600930208).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

<a id="family-v3"></a>
### Three-component vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v`, `src` | Input 3-component vectors (`vec3`). Array forms of `normalize` and `clamp` modify the vector in place; `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |
| `from`, `to`, `t` | Interpolation endpoints and parameter `t`; `edge`, `edge0`, `edge1` specify `step`/`smoothstep` thresholds. |
| `n`, `eta` | For reflection, `n` is the normal; for refraction, `eta` is the refractive-index ratio. `angle` is in radians and `axis` specifies the rotation axis. |

- [`math\linear\glmc_perlin_vec3`](../../docs/core_catalog/bindings/math.lm2#L27168)

  **Call shape [`glmc_perlin_vec3`](../../docs/core_catalog/bindings/math.lm2#L27168):**

  ```lm2
  math\linear\cglm\glmc_perlin_vec3(input_point)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [noise.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fnoise.c&lang=en#line-19)

  Source: [noise.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/noise.h#L22) · [noise.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/noise.c#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6642a6691b4c2a2d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec3`](../../docs/core_catalog/bindings/math.lm2#L23925)

  DEPRECATED! use _copy, _ucopy versions

  **Call shape [`glmc_vec3`](../../docs/core_catalog/bindings/math.lm2#L23925):**

  ```lm2
  math\linear\cglm\glmc_vec3(input_v4 input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-13)

  Source: [vec3.h:16](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L16) · [vec3.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ac327a0b915f1933).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L26)

- [`math\linear\glmc_vec3_abs`](../../docs/core_catalog/bindings/math.lm2#L27195)

  **Call shape [`glmc_vec3_abs`](../../docs/core_catalog/bindings/math.lm2#L27195):**

  ```lm2
  math\linear\cglm\glmc_vec3_abs(input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-435)

  Source: [vec3.h:320](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L320) · [vec3.c:435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L435)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_65d1c8d20041d55f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_abs](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L320)

- [`math\linear\glmc_vec3_add`](../../docs/core_catalog/bindings/math.lm2#L26640)

  **Call shape [`glmc_vec3_add`](../../docs/core_catalog/bindings/math.lm2#L26640):**

  ```lm2
  math\linear\cglm\glmc_vec3_add(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-91)

  Source: [vec3.h:78](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L78) · [vec3.c:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0d847aae4f1daf17).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_add](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L78)

- [`math\linear\glmc_vec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L26647)

  **Call shape [`glmc_vec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L26647):**

  ```lm2
  math\linear\cglm\glmc_vec3_addadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-145)

  Source: [vec3.h:114](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L114) · [vec3.c:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3ae07b7a47dc64ac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_addadd](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L114)

- [`math\linear\glmc_vec3_adds`](../../docs/core_catalog/bindings/math.lm2#L21578)

  **Call shape [`glmc_vec3_adds`](../../docs/core_catalog/bindings/math.lm2#L21578):**

  ```lm2
  math\linear\cglm\glmc_vec3_adds(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-97)

  Source: [vec3.h:82](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L82) · [vec3.c:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3e63b18f88d71543).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_adds](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L82)

- [`math\linear\glmc_vec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L26654)

  **Call shape [`glmc_vec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L26654):**

  ```lm2
  math\linear\cglm\glmc_vec3_addsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-187)

  Source: [vec3.h:142](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L142) · [vec3.c:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L187)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_151bb76620a6e032).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_addsub](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L142)

- [`math\linear\glmc_vec3_angle`](../../docs/core_catalog/bindings/math.lm2#L26981)

  **Call shape [`glmc_vec3_angle`](../../docs/core_catalog/bindings/math.lm2#L26981):**

  ```lm2
  math\linear\cglm\glmc_vec3_angle(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-229)

  Source: [vec3.h:170](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L170) · [vec3.c:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L229)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6749051c4c1c305f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_angle](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L170)

- [`math\linear\glmc_vec3_broadcast`](../../docs/core_catalog/bindings/math.lm2#L14926)

  **Call shape [`glmc_vec3_broadcast`](../../docs/core_catalog/bindings/math.lm2#L14926):**

  ```lm2
  math\linear\cglm\glmc_vec3_broadcast(input_val input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-357)

  Source: [vec3.h:268](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L268) · [vec3.c:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L357)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1499a4d0efe2aac4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_broadcast](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L268)

- [`math\linear\glmc_vec3_center`](../../docs/core_catalog/bindings/math.lm2#L26661)

  **Call shape [`glmc_vec3_center`](../../docs/core_catalog/bindings/math.lm2#L26661):**

  ```lm2
  math\linear\cglm\glmc_vec3_center(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-259)

  Source: [vec3.h:190](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L190) · [vec3.c:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L259)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_10707de985e714e2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_center](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L190)

- [`math\linear\glmc_vec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L21475)

  **Call shape [`glmc_vec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L21475):**

  ```lm2
  math\linear\cglm\glmc_vec3_clamp(input_v input_minVal input_maxVal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-289)

  Source: [vec3.h:210](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L210) · [vec3.c:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L289)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_43c023c0de2f1eef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_clamp](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L210)

- [`math\linear\glmc_vec3_copy`](../../docs/core_catalog/bindings/math.lm2#L26936)

  **Call shape [`glmc_vec3_copy`](../../docs/core_catalog/bindings/math.lm2#L26936):**

  ```lm2
  math\linear\cglm\glmc_vec3_copy(input_a input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-19)

  Source: [vec3.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L30) · [vec3.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_096ede779d6b6e99).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_copy](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L30)

- [`math\linear\glmc_vec3_cross`](../../docs/core_catalog/bindings/math.lm2#L26668)

  **Call shape [`glmc_vec3_cross`](../../docs/core_catalog/bindings/math.lm2#L26668):**

  ```lm2
  math\linear\cglm\glmc_vec3_cross(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-43)

  Source: [vec3.h:46](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L46) · [vec3.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_705c7076bc863a23).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cross product](https://en.wikipedia.org/wiki/Cross_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_cross](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L46)

- [`math\linear\glmc_vec3_crossn`](../../docs/core_catalog/bindings/math.lm2#L26675)

  **Call shape [`glmc_vec3_crossn`](../../docs/core_catalog/bindings/math.lm2#L26675):**

  ```lm2
  math\linear\cglm\glmc_vec3_crossn(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-49)

  Source: [vec3.h:50](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L50) · [vec3.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_73db2624c40f0eb5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cross product](https://en.wikipedia.org/wiki/Cross_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_crossn](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L50)

- [`math\linear\glmc_vec3_distance`](../../docs/core_catalog/bindings/math.lm2#L26987)

  **Call shape [`glmc_vec3_distance`](../../docs/core_catalog/bindings/math.lm2#L26987):**

  ```lm2
  math\linear\cglm\glmc_vec3_distance(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-265)

  Source: [vec3.h:198](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L198) · [vec3.c:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L265)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e5ff0d162e217b91).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_distance](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L198)

- [`math\linear\glmc_vec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L26993)

  **Call shape [`glmc_vec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L26993):**

  ```lm2
  math\linear\cglm\glmc_vec3_distance2(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-271)

  Source: [vec3.h:194](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L194) · [vec3.c:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L271)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3145226fd4929151).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_distance2](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L194)

- [`math\linear\glmc_vec3_div`](../../docs/core_catalog/bindings/math.lm2#L26682)

  **Call shape [`glmc_vec3_div`](../../docs/core_catalog/bindings/math.lm2#L26682):**

  ```lm2
  math\linear\cglm\glmc_vec3_div(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-133)

  Source: [vec3.h:106](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L106) · [vec3.c:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L133)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_36ebd3ce53563a94).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_div](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L106)

- [`math\linear\glmc_vec3_divs`](../../docs/core_catalog/bindings/math.lm2#L21496)

  **Call shape [`glmc_vec3_divs`](../../docs/core_catalog/bindings/math.lm2#L21496):**

  ```lm2
  math\linear\cglm\glmc_vec3_divs(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-139)

  Source: [vec3.h:110](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L110) · [vec3.c:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L139)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_659ab190f4f39d1b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_divs](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L110)

- [`math\linear\glmc_vec3_dot`](../../docs/core_catalog/bindings/math.lm2#L26999)

  **Call shape [`glmc_vec3_dot`](../../docs/core_catalog/bindings/math.lm2#L26999):**

  ```lm2
  math\linear\cglm\glmc_vec3_dot(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-37)

  Source: [vec3.h:42](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L42) · [vec3.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e856fe4de6ce11ca).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Dot product](https://en.wikipedia.org/wiki/Dot_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_dot](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L42)

- [`math\linear\glmc_vec3_eq`](../../docs/core_catalog/bindings/math.lm2#L21439)

  **Call shape [`glmc_vec3_eq`](../../docs/core_catalog/bindings/math.lm2#L21439):**

  ```lm2
  math\linear\cglm\glmc_vec3_eq(input_v input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-369)

  Source: [vec3.h:276](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L276) · [vec3.c:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L369)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a05000f42cdedbee).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_eq](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L276)

- [`math\linear\glmc_vec3_eq_all`](../../docs/core_catalog/bindings/math.lm2#L27446)

  **Call shape [`glmc_vec3_eq_all`](../../docs/core_catalog/bindings/math.lm2#L27446):**

  ```lm2
  math\linear\cglm\glmc_vec3_eq_all(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-381)

  Source: [vec3.h:284](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L284) · [vec3.c:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bb2862a738924bc3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_eq_all](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L284)

- [`math\linear\glmc_vec3_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L21445)

  **Call shape [`glmc_vec3_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L21445):**

  ```lm2
  math\linear\cglm\glmc_vec3_eq_eps(input_v input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-375)

  Source: [vec3.h:280](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L280) · [vec3.c:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L375)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b63c3491eb4de765).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_eq_eps](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L280)

- [`math\linear\glmc_vec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L27042)

  **Call shape [`glmc_vec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L27042):**

  ```lm2
  math\linear\cglm\glmc_vec3_eqv(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-387)

  Source: [vec3.h:288](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L288) · [vec3.c:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L387)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_efd2148980cdf431).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_eqv](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L288)

- [`math\linear\glmc_vec3_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L27048)

  **Call shape [`glmc_vec3_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L27048):**

  ```lm2
  math\linear\cglm\glmc_vec3_eqv_eps(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-393)

  Source: [vec3.h:292](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L292) · [vec3.c:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L393)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d12eb7c12a9af85f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_eqv_eps](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L292)

- [`math\linear\glmc_vec3_faceforward`](../../docs/core_catalog/bindings/math.lm2#L27150)

  **Call shape [`glmc_vec3_faceforward`](../../docs/core_catalog/bindings/math.lm2#L27150):**

  ```lm2
  math\linear\cglm\glmc_vec3_faceforward(input_n input_v input_nref input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-489)

  Source: [vec3.h:356](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L356) · [vec3.c:489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L489)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cfce1f564a87ada9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_faceforward](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L356)

- [`math\linear\glmc_vec3_fill`](../../docs/core_catalog/bindings/math.lm2#L21455)

  **Call shape [`glmc_vec3_fill`](../../docs/core_catalog/bindings/math.lm2#L21455):**

  ```lm2
  math\linear\cglm\glmc_vec3_fill(input_v input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-363)

  Source: [vec3.h:272](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L272) · [vec3.c:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L363)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d5eddaa5c909ebef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_fill](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L272)

- [`math\linear\glmc_vec3_floor`](../../docs/core_catalog/bindings/math.lm2#L27201)

  **Call shape [`glmc_vec3_floor`](../../docs/core_catalog/bindings/math.lm2#L27201):**

  ```lm2
  math\linear\cglm\glmc_vec3_floor(input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-447)

  Source: [vec3.h:328](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L328) · [vec3.c:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L447)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4edc31563e7f30c8).

  **Further reading:** [DevDocs: floor (related C operation)](https://devdocs.io/c/numeric/math/floor) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_floor](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L328)

- [`math\linear\glmc_vec3_fract`](../../docs/core_catalog/bindings/math.lm2#L27207)

  **Call shape [`glmc_vec3_fract`](../../docs/core_catalog/bindings/math.lm2#L27207):**

  ```lm2
  math\linear\cglm\glmc_vec3_fract(input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-441)

  Source: [vec3.h:324](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L324) · [vec3.c:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L441)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8b2aa2f90b48038b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_fract](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L324)

- [`math\linear\glmc_vec3_hadd`](../../docs/core_catalog/bindings/math.lm2#L27357)

  **Call shape [`glmc_vec3_hadd`](../../docs/core_catalog/bindings/math.lm2#L27357):**

  ```lm2
  math\linear\cglm\glmc_vec3_hadd(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-471)

  Source: [vec3.h:344](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L344) · [vec3.c:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L471)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_de5e15eed9795671).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_hadd](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L344)

- [`math\linear\glmc_vec3_isinf`](../../docs/core_catalog/bindings/math.lm2#L27451)

  **Call shape [`glmc_vec3_isinf`](../../docs/core_catalog/bindings/math.lm2#L27451):**

  ```lm2
  math\linear\cglm\glmc_vec3_isinf(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-417)

  Source: [vec3.h:308](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L308) · [vec3.c:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L417)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ddcd44c1147808d1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_isinf](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L308)

- [`math\linear\glmc_vec3_isnan`](../../docs/core_catalog/bindings/math.lm2#L27456)

  **Call shape [`glmc_vec3_isnan`](../../docs/core_catalog/bindings/math.lm2#L27456):**

  ```lm2
  math\linear\cglm\glmc_vec3_isnan(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-411)

  Source: [vec3.h:304](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L304) · [vec3.c:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L411)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0a5718397d897000).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_isnan](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L304)

- [`math\linear\glmc_vec3_isvalid`](../../docs/core_catalog/bindings/math.lm2#L27461)

  **Call shape [`glmc_vec3_isvalid`](../../docs/core_catalog/bindings/math.lm2#L27461):**

  ```lm2
  math\linear\cglm\glmc_vec3_isvalid(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-423)

  Source: [vec3.h:312](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L312) · [vec3.c:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L423)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ee6db4513f138ded).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_isvalid](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L312)

- [`math\linear\glmc_vec3_lerp`](../../docs/core_catalog/bindings/math.lm2#L22041)

  **Call shape [`glmc_vec3_lerp`](../../docs/core_catalog/bindings/math.lm2#L22041):**

  ```lm2
  math\linear\cglm\glmc_vec3_lerp(input_from input_to input_t input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-301)

  Source: [vec3.h:218](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L218) · [vec3.c:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L301)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5a10f41f9ee9214c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_lerp](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L218)

- [`math\linear\glmc_vec3_lerpc`](../../docs/core_catalog/bindings/math.lm2#L22049)

  **Call shape [`glmc_vec3_lerpc`](../../docs/core_catalog/bindings/math.lm2#L22049):**

  ```lm2
  math\linear\cglm\glmc_vec3_lerpc(input_from input_to input_t input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-307)

  Source: [vec3.h:222](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L222) · [vec3.c:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L307)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2c7cc8a72d4d7d21).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_lerpc](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L222)

- [`math\linear\glmc_vec3_make`](../../docs/core_catalog/bindings/math.lm2#L13909)

  **Call shape [`glmc_vec3_make`](../../docs/core_catalog/bindings/math.lm2#L13909):**

  ```lm2
  math\linear\cglm\glmc_vec3_make(input_src input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-483)

  Source: [vec3.h:352](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L352) · [vec3.c:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L483)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_99281e33b951065a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_make](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L352)

- [`math\linear\glmc_vec3_max`](../../docs/core_catalog/bindings/math.lm2#L27362)

  **Call shape [`glmc_vec3_max`](../../docs/core_catalog/bindings/math.lm2#L27362):**

  ```lm2
  math\linear\cglm\glmc_vec3_max(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-399)

  Source: [vec3.h:296](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L296) · [vec3.c:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L399)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_899390e1f47e17f8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_max](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L296)

- [`math\linear\glmc_vec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L26689)

  **Call shape [`glmc_vec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L26689):**

  ```lm2
  math\linear\cglm\glmc_vec3_maxadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-169)

  Source: [vec3.h:130](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L130) · [vec3.c:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L169)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_50cd869042e146a7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_maxadd](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L130)

- [`math\linear\glmc_vec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L26696)

  **Call shape [`glmc_vec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L26696):**

  ```lm2
  math\linear\cglm\glmc_vec3_maxsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-205)

  Source: [vec3.h:154](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L154) · [vec3.c:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L205)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ce64f7e0fcd171f4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_maxsub](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L154)

- [`math\linear\glmc_vec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L26703)

  **Call shape [`glmc_vec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L26703):**

  ```lm2
  math\linear\cglm\glmc_vec3_maxv(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-277)

  Source: [vec3.h:202](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L202) · [vec3.c:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L277)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_99fd04d46528114d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_maxv](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L202)

- [`math\linear\glmc_vec3_min`](../../docs/core_catalog/bindings/math.lm2#L27367)

  **Call shape [`glmc_vec3_min`](../../docs/core_catalog/bindings/math.lm2#L27367):**

  ```lm2
  math\linear\cglm\glmc_vec3_min(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-405)

  Source: [vec3.h:300](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L300) · [vec3.c:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L405)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_66fa91a33fbef240).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_min](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L300)

- [`math\linear\glmc_vec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L26710)

  **Call shape [`glmc_vec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L26710):**

  ```lm2
  math\linear\cglm\glmc_vec3_minadd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-175)

  Source: [vec3.h:134](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L134) · [vec3.c:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5e0075439ee60c37).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_minadd](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L134)

- [`math\linear\glmc_vec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L26717)

  **Call shape [`glmc_vec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L26717):**

  ```lm2
  math\linear\cglm\glmc_vec3_minsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-211)

  Source: [vec3.h:158](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L158) · [vec3.c:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L211)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_026aa77dc64fd561).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_minsub](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L158)

- [`math\linear\glmc_vec3_minv`](../../docs/core_catalog/bindings/math.lm2#L26724)

  **Call shape [`glmc_vec3_minv`](../../docs/core_catalog/bindings/math.lm2#L26724):**

  ```lm2
  math\linear\cglm\glmc_vec3_minv(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-283)

  Source: [vec3.h:206](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L206) · [vec3.c:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L283)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f7d602630bbd844a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_minv](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L206)

- [`math\linear\glmc_vec3_mix`](../../docs/core_catalog/bindings/math.lm2#L22057)

  **Call shape [`glmc_vec3_mix`](../../docs/core_catalog/bindings/math.lm2#L22057):**

  ```lm2
  math\linear\cglm\glmc_vec3_mix(input_from input_to input_t input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-226)

  Source: [vec3.h:226](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L226) · [vec3.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L226)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_274f88a16b9ec0ec).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_mix](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L226)

- [`math\linear\glmc_vec3_mixc`](../../docs/core_catalog/bindings/math.lm2#L22065)

  **Call shape [`glmc_vec3_mixc`](../../docs/core_catalog/bindings/math.lm2#L22065):**

  ```lm2
  math\linear\cglm\glmc_vec3_mixc(input_from input_to input_t input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-232)

  Source: [vec3.h:232](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L232) · [vec3.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec3.h#L232)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_38a29847a60fbaca).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_mixc](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L232)

- [`math\linear\glmc_vec3_mods`](../../docs/core_catalog/bindings/math.lm2#L21585)

  **Call shape [`glmc_vec3_mods`](../../docs/core_catalog/bindings/math.lm2#L21585):**

  ```lm2
  math\linear\cglm\glmc_vec3_mods(input_v input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-453)

  Source: [vec3.h:332](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L332) · [vec3.c:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L453)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c74f4a231dfe89ad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_mods](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L332)

- [`math\linear\glmc_vec3_mul`](../../docs/core_catalog/bindings/math.lm2#L27085)

  **Call shape [`glmc_vec3_mul`](../../docs/core_catalog/bindings/math.lm2#L27085):**

  ```lm2
  math\linear\cglm\glmc_vec3_mul(input_a input_b input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-115)

  Source: [vec3.h:94](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L94) · [vec3.c:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L115)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f33f5c31007f92a9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_mul](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L94)

- [`math\linear\glmc_vec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L26731)

  **Call shape [`glmc_vec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L26731):**

  ```lm2
  math\linear\cglm\glmc_vec3_muladd(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-157)

  Source: [vec3.h:122](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L122) · [vec3.c:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L157)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_25825a4de19e31f0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_muladd](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L122)

- [`math\linear\glmc_vec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L21503)

  **Call shape [`glmc_vec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L21503):**

  ```lm2
  math\linear\cglm\glmc_vec3_muladds(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-163)

  Source: [vec3.h:126](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L126) · [vec3.c:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L163)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6ae4a7127413f7aa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_muladds](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L126)

- [`math\linear\glmc_vec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L26738)

  **Call shape [`glmc_vec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L26738):**

  ```lm2
  math\linear\cglm\glmc_vec3_mulsub(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-193)

  Source: [vec3.h:146](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L146) · [vec3.c:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L193)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c5480164ca865ad0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_mulsub](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L146)

- [`math\linear\glmc_vec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L21510)

  **Call shape [`glmc_vec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L21510):**

  ```lm2
  math\linear\cglm\glmc_vec3_mulsubs(input_a input_s input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-199)

  Source: [vec3.h:150](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L150) · [vec3.c:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L199)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1e94d1c9a2cae24d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_mulsubs](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L150)

- [`math\linear\glmc_vec3_mulv`](../../docs/core_catalog/bindings/math.lm2#L27093)

  ext

  **Call shape [`glmc_vec3_mulv`](../../docs/core_catalog/bindings/math.lm2#L27093):**

  ```lm2
  math\linear\cglm\glmc_vec3_mulv(input_a input_b input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-351)

  Source: [vec3.c:347](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/src/vec3.c#L347) · [vec3.h:260](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L260)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_53f6d801774f8f3a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_mulv](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L264)

- [`math\linear\glmc_vec3_negate`](../../docs/core_catalog/bindings/math.lm2#L27480)

  **Call shape [`glmc_vec3_negate`](../../docs/core_catalog/bindings/math.lm2#L27480):**

  ```lm2
  math\linear\cglm\glmc_vec3_negate(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-217)

  Source: [vec3.h:162](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L162) · [vec3.c:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L217)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_38673d1cc6ce16ce).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_negate](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L162)

- [`math\linear\glmc_vec3_negate_to`](../../docs/core_catalog/bindings/math.lm2#L27213)

  **Call shape [`glmc_vec3_negate_to`](../../docs/core_catalog/bindings/math.lm2#L27213):**

  ```lm2
  math\linear\cglm\glmc_vec3_negate_to(input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-223)

  Source: [vec3.h:166](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L166) · [vec3.c:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L223)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5bc4d6afe337f37c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_negate_to](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L166)

- [`math\linear\glmc_vec3_norm`](../../docs/core_catalog/bindings/math.lm2#L27372)

  **Call shape [`glmc_vec3_norm`](../../docs/core_catalog/bindings/math.lm2#L27372):**

  ```lm2
  math\linear\cglm\glmc_vec3_norm(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-55)

  Source: [vec3.h:54](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L54) · [vec3.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ee6435e0ba3646f0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_norm](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L54)

- [`math\linear\glmc_vec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L27377)

  **Call shape [`glmc_vec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L27377):**

  ```lm2
  math\linear\cglm\glmc_vec3_norm2(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-73)

  Source: [vec3.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L58) · [vec3.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_49b6e4a532c46af1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_norm2](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L58)

- [`math\linear\glmc_vec3_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L27382)

  **Call shape [`glmc_vec3_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L27382):**

  ```lm2
  math\linear\cglm\glmc_vec3_norm_inf(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-85)

  Source: [vec3.h:66](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L66) · [vec3.c:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c7e90001bc13e89e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_norm_inf](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L66)

- [`math\linear\glmc_vec3_norm_one`](../../docs/core_catalog/bindings/math.lm2#L27387)

  **Call shape [`glmc_vec3_norm_one`](../../docs/core_catalog/bindings/math.lm2#L27387):**

  ```lm2
  math\linear\cglm\glmc_vec3_norm_one(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-79)

  Source: [vec3.h:62](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L62) · [vec3.c:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L79)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_da5fdb761d6397c2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_norm_one](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L62)

- [`math\linear\glmc_vec3_normalize`](../../docs/core_catalog/bindings/math.lm2#L27485)

  **Call shape [`glmc_vec3_normalize`](../../docs/core_catalog/bindings/math.lm2#L27485):**

  ```lm2
  math\linear\cglm\glmc_vec3_normalize(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-67)

  Source: [vec3.h:74](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L74) · [vec3.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_758e646e198dfb6f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_normalize](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L74)

- [`math\linear\glmc_vec3_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L27219)

  **Call shape [`glmc_vec3_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L27219):**

  ```lm2
  math\linear\cglm\glmc_vec3_normalize_to(input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-61)

  Source: [vec3.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L70) · [vec3.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b2beb2155d684ae5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_normalize_to](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L70)

- [`math\linear\glmc_vec3_one`](../../docs/core_catalog/bindings/math.lm2#L27490)

  **Call shape [`glmc_vec3_one`](../../docs/core_catalog/bindings/math.lm2#L27490):**

  ```lm2
  math\linear\cglm\glmc_vec3_one(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-31)

  Source: [vec3.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L38) · [vec3.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_949d7899a270f382).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_one](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L38)

- [`math\linear\glmc_vec3_ortho`](../../docs/core_catalog/bindings/math.lm2#L27225)

  **Call shape [`glmc_vec3_ortho`](../../docs/core_catalog/bindings/math.lm2#L27225):**

  ```lm2
  math\linear\cglm\glmc_vec3_ortho(input_v input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-295)

  Source: [vec3.h:214](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L214) · [vec3.c:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L295)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_744e61acb02b38df).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm: glmc_vec3_ortho](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L214)

- [`math\linear\glmc_vec3_print`](../../docs/core_catalog/bindings/math.lm2#L21402)

  **Call shape [`glmc_vec3_print`](../../docs/core_catalog/bindings/math.lm2#L21402):**

  ```lm2
  math\linear\cglm\glmc_vec3_print(input_vec input_ostream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [io.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fio.c&lang=en#line-36)

  Source: [io.h:35](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/io.h#L35) · [io.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/io.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f32bc75ded7dd989).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec3_proj`](../../docs/core_catalog/bindings/math.lm2#L26745)

  **Call shape [`glmc_vec3_proj`](../../docs/core_catalog/bindings/math.lm2#L26745):**

  ```lm2
  math\linear\cglm\glmc_vec3_proj(input_a input_b input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-253)

  Source: [vec3.h:186](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L186) · [vec3.c:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L253)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5e084cfb0bf0027a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_proj](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L186)

- [`math\linear\glmc_vec3_reflect`](../../docs/core_catalog/bindings/math.lm2#L27312)

  **Call shape [`glmc_vec3_reflect`](../../docs/core_catalog/bindings/math.lm2#L27312):**

  ```lm2
  math\linear\cglm\glmc_vec3_reflect(input_v input_n input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-495)

  Source: [vec3.h:360](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L360) · [vec3.c:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L495)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_70c67ec459b62d8d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_reflect](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L360)

- [`math\linear\glmc_vec3_refract`](../../docs/core_catalog/bindings/math.lm2#L22190)

  **Call shape [`glmc_vec3_refract`](../../docs/core_catalog/bindings/math.lm2#L22190):**

  ```lm2
  math\linear\cglm\glmc_vec3_refract(input_v input_n input_eta input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-501)

  Source: [vec3.h:364](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L364) · [vec3.c:501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L501)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5ff8b5f35f486afa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm: glmc_vec3_refract](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L364)

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
