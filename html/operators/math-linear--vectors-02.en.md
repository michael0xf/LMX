# Vectors — 2

Vectors — the cglm library.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math.linear`.

Vector operations are grouped by component count. `dot` returns a scalar; three-dimensional `cross` returns a cross product, while its two-dimensional form returns `a₀b₁ − a₁b₀`. The `glm_`, `glmc_` and `glms_` variants provide different forms of the same interface families.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lm2) · [Example](../../docs/core_catalog/bindings/help/extras_cglm.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8826) | Vectors, matrices, quaternions and graphics transforms. |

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

- [`math.linear\vec4_eqv`](../../docs/core_catalog/bindings/math.lm2#L28174)

  check if vector is equal to another (without epsilon)

  **Call shape [`glm_vec4_eqv`](../../docs/core_catalog/bindings/math.lm2#L28174):**

  ```lm2
  math.linear\cglm\vec4_eqv(input_a input_b)
  ```

  **Implementation in header:** [vec4-ext.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-128) · [LMX adapter: math.lm2:28167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28167)

  Source: [vec4-ext.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-120) · [LMX adapter: math.lm2:28167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28167) · [vec4-ext.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-128) · [LMX adapter: math.lm2:28167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28167)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e85e45c274ddafde).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L28181)

  check if vector is equal to another (with epsilon)

  **Call shape [`glm_vec4_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L28181):**

  ```lm2
  math.linear\cglm\vec4_eqv_eps(input_a input_b)
  ```

  **Implementation in header:** [vec4-ext.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-143) · [LMX adapter: math.lm2:28167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28167)

  Source: [vec4-ext.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-135) · [LMX adapter: math.lm2:28167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28167) · [vec4-ext.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-143) · [LMX adapter: math.lm2:28167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28167)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_121239f273ddf13f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_fill`](../../docs/core_catalog/bindings/math.lm2#L23189)

  fill a vector with specified value

  **Call shape [`glm_vec4_fill`](../../docs/core_catalog/bindings/math.lm2#L23189):**

  ```lm2
  math.linear\cglm\vec4_fill(input_v input_val)
  ```

  **Implementation in header:** [vec4-ext.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-69) · [LMX adapter: math.lm2:23176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23176)

  Source: [vec4-ext.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-61) · [LMX adapter: math.lm2:23176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23176) · [vec4-ext.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-69) · [LMX adapter: math.lm2:23176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23176)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_454b935604582d28).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_floor`](../../docs/core_catalog/bindings/math.lm2#L28478)

  floor of each vector item

  **Call shape [`glm_vec4_floor`](../../docs/core_catalog/bindings/math.lm2#L28478):**

  ```lm2
  math.linear\cglm\vec4_floor(input_v input_dest)
  ```

  **Implementation in header:** [vec4-ext.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-305) · [LMX adapter: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28404)

  Source: [vec4-ext.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-297) · [LMX adapter: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28404) · [vec4-ext.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-305) · [LMX adapter: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28404)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9401df4e2d3f8f9d).

  **Further reading:** [DevDocs: floor (related C operation)](https://devdocs.io/c/numeric/math/floor) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_fract`](../../docs/core_catalog/bindings/math.lm2#L28485)

  fractional part of each vector item

  **Call shape [`glm_vec4_fract`](../../docs/core_catalog/bindings/math.lm2#L28485):**

  ```lm2
  math.linear\cglm\vec4_fract(input_v input_dest)
  ```

  **Implementation in header:** [vec4-ext.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-290) · [LMX adapter: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28404)

  Source: [vec4-ext.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-282) · [LMX adapter: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28404) · [vec4-ext.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-290) · [LMX adapter: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28404)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cd718f10daa520ff).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_hadd`](../../docs/core_catalog/bindings/math.lm2#L28612)

  vector reduction by summation

  **Result:** sum of all vector's elements

  **Call shape [`glm_vec4_hadd`](../../docs/core_catalog/bindings/math.lm2#L28612):**

  ```lm2
  math.linear\cglm\vec4_hadd(input_v)
  ```

  <a id="worked-capi_af6d08ea0335af7a"></a>
  **LMX example · `glm_vec4_hadd`**

  The vector readings holds four temperatures of 18, 20, 21 and 21 degrees. Find their mean.

  ```lm2
  float: total := math.linear\cglm\vec4_hadd(readings), mean := total / 4.0
  ```

  They sum to 80 and average 20 degrees.

  <details>
  <summary>Details from the library documentation</summary>

  warning: could overflow

  </details>

  **Implementation in header:** [vec4-ext.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-371) · [LMX adapter: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28570)

  Source: [vec4-ext.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-362) · [LMX adapter: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28570) · [vec4-ext.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-371) · [LMX adapter: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28570)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_af6d08ea0335af7a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_isinf`](../../docs/core_catalog/bindings/math.lm2#L28554)

  check if one of items is INFINITY you should only use this in DEBUG mode or very critical asserts

  **Call shape [`glm_vec4_isinf`](../../docs/core_catalog/bindings/math.lm2#L28554):**

  ```lm2
  math.linear\cglm\vec4_isinf(input_v)
  ```

  **Implementation in header:** [vec4-ext.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-209) · [LMX adapter: math.lm2:28542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28542)

  Source: [vec4-ext.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-201) · [LMX adapter: math.lm2:28542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28542) · [vec4-ext.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-209) · [LMX adapter: math.lm2:28542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28542)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_129e41b448fcdd17).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_isnan`](../../docs/core_catalog/bindings/math.lm2#L28560)

  check if one of items is NaN (not a number) you should only use this in DEBUG mode or very critical asserts

  **Call shape [`glm_vec4_isnan`](../../docs/core_catalog/bindings/math.lm2#L28560):**

  ```lm2
  math.linear\cglm\vec4_isnan(input_v)
  ```

  **Implementation in header:** [vec4-ext.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-192) · [LMX adapter: math.lm2:28542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28542)

  Source: [vec4-ext.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-184) · [LMX adapter: math.lm2:28542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28542) · [vec4-ext.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-192) · [LMX adapter: math.lm2:28542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28542)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1045af68755fee5f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_isvalid`](../../docs/core_catalog/bindings/math.lm2#L28566)

  check if all items are valid number you should only use this in DEBUG mode or very critical asserts

  **Call shape [`glm_vec4_isvalid`](../../docs/core_catalog/bindings/math.lm2#L28566):**

  ```lm2
  math.linear\cglm\vec4_isvalid(input_v)
  ```

  **Implementation in header:** [vec4-ext.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-226) · [LMX adapter: math.lm2:28542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28542)

  Source: [vec4-ext.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-218) · [LMX adapter: math.lm2:28542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28542) · [vec4-ext.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-226) · [LMX adapter: math.lm2:28542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28542)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3e7d18025546e4c1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_lerp`](../../docs/core_catalog/bindings/math.lm2#L23550)

  linear interpolation between two vectors

  **Call shape [`glm_vec4_lerp`](../../docs/core_catalog/bindings/math.lm2#L23550):**

  ```lm2
  math.linear\cglm\vec4_lerp(input_from input_to input_t input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  formula:  from + t * (to - from)

  </details>

  **Implementation in header:** [vec4.h:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1093) · [LMX adapter: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23492)

  Source: [vec4.h:1081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1081) · [LMX adapter: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23492) · [vec4.h:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1093) · [LMX adapter: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23492)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_42e50574366d6300).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_lerpc`](../../docs/core_catalog/bindings/math.lm2#L23559)

  linear interpolation between two vectors (clamped)

  **Call shape [`glm_vec4_lerpc`](../../docs/core_catalog/bindings/math.lm2#L23559):**

  ```lm2
  math.linear\cglm\vec4_lerpc(input_from input_to input_t input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  formula:  from + t * (to - from)

  </details>

  **Implementation in header:** [vec4.h:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1115) · [LMX adapter: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23492)

  Source: [vec4.h:1103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1103) · [LMX adapter: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23492) · [vec4.h:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1115) · [LMX adapter: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23492)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_04cd58b65b677ab1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_make`](../../docs/core_catalog/bindings/math.lm2#L13592)

  Create four dimensional vector from pointer

  **Call shape [`glm_vec4_make`](../../docs/core_catalog/bindings/math.lm2#L13592):**

  ```lm2
  math.linear\cglm\vec4_make(input_src input_dest)
  ```

  **Implementation in header:** [vec4.h:1288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1288) · [LMX adapter: math.lm2:13579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13579)

  Source: [vec4.h:1280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1280) · [LMX adapter: math.lm2:13579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13579) · [vec4.h:1288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1288) · [LMX adapter: math.lm2:13579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13579)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2d1dd70b8116d0e6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_max`](../../docs/core_catalog/bindings/math.lm2#L28618)

  max value of vector

  **Call shape [`glm_vec4_max`](../../docs/core_catalog/bindings/math.lm2#L28618):**

  ```lm2
  math.linear\cglm\vec4_max(input_v)
  ```

  **Implementation in header:** [vec4-ext.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-157) · [LMX adapter: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28570)

  Source: [vec4-ext.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-150) · [LMX adapter: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28570) · [vec4-ext.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-157) · [LMX adapter: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28570)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_09c883d26b87b80d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L28075)

  add max of two vectors to result/dest

  **Call shape [`glm_vec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L28075):**

  ```lm2
  math.linear\cglm\vec4_maxadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [vec4.h:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-656) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931)

  Source: [vec4.h:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-645) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931) · [vec4.h:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-656) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ad1a2edbcbc59935).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L28083)

  sub max of two vectors to dest

  **Call shape [`glm_vec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L28083):**

  ```lm2
  math.linear\cglm\vec4_maxsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it applies -= operator so dest must be initialized

  </details>

  **Implementation in header:** [vec4.h:822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-822) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931)

  Source: [vec4.h:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-811) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931) · [vec4.h:822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-822) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2a9b674a2bb8d415).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L28091)

  max values of vectors

  **Call shape [`glm_vec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L28091):**

  ```lm2
  math.linear\cglm\vec4_maxv(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec4.h:1023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1023) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931)

  Source: [vec4.h:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1014) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931) · [vec4.h:1023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1023) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6675bbd332a6ff9b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_min`](../../docs/core_catalog/bindings/math.lm2#L28624)

  min value of vector

  **Call shape [`glm_vec4_min`](../../docs/core_catalog/bindings/math.lm2#L28624):**

  ```lm2
  math.linear\cglm\vec4_min(input_v)
  ```

  **Implementation in header:** [vec4-ext.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-174) · [LMX adapter: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28570)

  Source: [vec4-ext.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-167) · [LMX adapter: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28570) · [vec4-ext.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-174) · [LMX adapter: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28570)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c0652f940cf62854).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L28099)

  add min of two vectors to result/dest

  **Call shape [`glm_vec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L28099):**

  ```lm2
  math.linear\cglm\vec4_minadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [vec4.h:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-685) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931)

  Source: [vec4.h:674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-674) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931) · [vec4.h:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-685) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_453253034fb39a2d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L28107)

  sub min of two vectors to dest

  **Call shape [`glm_vec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L28107):**

  ```lm2
  math.linear\cglm\vec4_minsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it applies -= operator so dest must be initialized

  </details>

  **Implementation in header:** [vec4.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-851) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931)

  Source: [vec4.h:840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-840) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931) · [vec4.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-851) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_95f2dc3a1bd9b3d8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_minv`](../../docs/core_catalog/bindings/math.lm2#L28115)

  min values of vectors

  **Call shape [`glm_vec4_minv`](../../docs/core_catalog/bindings/math.lm2#L28115):**

  ```lm2
  math.linear\cglm\vec4_minv(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec4.h:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1043) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931)

  Source: [vec4.h:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1034) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931) · [vec4.h:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1043) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f642ebf71d0f25fd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_mix`](../../docs/core_catalog/bindings/math.lm2#L23568)

  linear interpolation between two vectors

  **Call shape [`glm_vec4_mix`](../../docs/core_catalog/bindings/math.lm2#L23568):**

  ```lm2
  math.linear\cglm\vec4_mix(input_from input_to input_t input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  formula:  from + t * (to - from)

  </details>

  **Implementation in header:** [vec4.h:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1131) · [LMX adapter: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23492)

  Source: [vec4.h:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1119) · [LMX adapter: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23492) · [vec4.h:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1131) · [LMX adapter: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23492)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b7d4c6adeb60bfc7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_mixc`](../../docs/core_catalog/bindings/math.lm2#L23577)

  linear interpolation between two vectors (clamped)

  **Call shape [`glm_vec4_mixc`](../../docs/core_catalog/bindings/math.lm2#L23577):**

  ```lm2
  math.linear\cglm\vec4_mixc(input_from input_to input_t input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  formula:  from + t * (to - from)

  </details>

  **Implementation in header:** [vec4.h:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1147) · [LMX adapter: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23492)

  Source: [vec4.h:1135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1135) · [LMX adapter: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23492) · [vec4.h:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1147) · [LMX adapter: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23492)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fa5a62de4fe61e7d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_mods`](../../docs/core_catalog/bindings/math.lm2#L23336)

  mod of each vector item, result is written to dest (dest = v % s)

  **Call shape [`glm_vec4_mods`](../../docs/core_catalog/bindings/math.lm2#L23336):**

  ```lm2
  math.linear\cglm\vec4_mods(input_v input_s input_dest)
  ```

  **Implementation in header:** [vec4-ext.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-321) · [LMX adapter: math.lm2:23269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23269)

  Source: [vec4-ext.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-312) · [LMX adapter: math.lm2:23269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23269) · [vec4-ext.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-321) · [LMX adapter: math.lm2:23269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23269)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3697d63819b2b8e9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_mul`](../../docs/core_catalog/bindings/math.lm2#L28123)

  multiply two vectors (component-wise multiplication)

  **Call shape [`glm_vec4_mul`](../../docs/core_catalog/bindings/math.lm2#L28123):**

  ```lm2
  math.linear\cglm\vec4_mul(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec4.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-440) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931)

  Source: [vec4.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-431) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931) · [vec4.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-440) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_25ea1786e5a06c0b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L28131)

  mul two vectors and add result to dest

  **Call shape [`glm_vec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L28131):**

  ```lm2
  math.linear\cglm\vec4_muladd(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [vec4.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-612) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931)

  Source: [vec4.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-601) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931) · [vec4.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-612) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d67f07ba41c9215c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L23237)

  mul vector with scalar and add result to sum

  **Call shape [`glm_vec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L23237):**

  ```lm2
  math.linear\cglm\vec4_muladds(input_a input_s input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [vec4.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-634) · [LMX adapter: math.lm2:23214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23214)

  Source: [vec4.h:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-623) · [LMX adapter: math.lm2:23214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23214) · [vec4.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-634) · [LMX adapter: math.lm2:23214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23214)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_158cbbff180ecd8a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L28139)

  mul two vectors and sub result to dest

  **Call shape [`glm_vec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L28139):**

  ```lm2
  math.linear\cglm\vec4_mulsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it applies -= operator so dest must be initialized

  </details>

  **Implementation in header:** [vec4.h:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-778) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931)

  Source: [vec4.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-767) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931) · [vec4.h:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-778) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0829eb392e0886b0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L23245)

  mul vector with scalar and sub result to dest

  **Call shape [`glm_vec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L23245):**

  ```lm2
  math.linear\cglm\vec4_mulsubs(input_a input_s input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it applies -= operator so dest must be initialized

  </details>

  **Implementation in header:** [vec4.h:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-800) · [LMX adapter: math.lm2:23214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23214)

  Source: [vec4.h:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-789) · [LMX adapter: math.lm2:23214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23214) · [vec4.h:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-800) · [LMX adapter: math.lm2:23214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23214)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_92503056ae32de16).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_negate`](../../docs/core_catalog/bindings/math.lm2#L28719)

  flip sign of all vec4 members

  **Call shape [`glm_vec4_negate`](../../docs/core_catalog/bindings/math.lm2#L28719):**

  ```lm2
  math.linear\cglm\vec4_negate(input_v)
  ```

  **Implementation in header:** [vec4.h:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-899) · [LMX adapter: math.lm2:28694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28694)

  Source: [vec4.h:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-892) · [LMX adapter: math.lm2:28694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28694) · [vec4.h:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-899) · [LMX adapter: math.lm2:28694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28694)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_27bc2b7b1104c6f1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_negate_to`](../../docs/core_catalog/bindings/math.lm2#L28492)

  negate vector components and store result in dest

  **Call shape [`glm_vec4_negate_to`](../../docs/core_catalog/bindings/math.lm2#L28492):**

  ```lm2
  math.linear\cglm\vec4_negate_to(input_v input_dest)
  ```

  **Implementation in header:** [vec4.h:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-877) · [LMX adapter: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28404)

  Source: [vec4.h:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-869) · [LMX adapter: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28404) · [vec4.h:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-877) · [LMX adapter: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28404)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d6589afde10d421a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L28631)

  euclidean norm (magnitude), also called L2 norm this will give magnitude of vector in euclidean space

  **Result:** norm

  **Call shape [`glm_vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L28631):**

  ```lm2
  math.linear\cglm\vec4_norm(input_v)
  ```

  **Implementation in header:** [vec4.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-276) · [LMX adapter: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28570)

  Source: [vec4.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-266) · [LMX adapter: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28570) · [vec4.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-276) · [LMX adapter: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28570)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1c7547c4682374f5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_norm2`](../../docs/core_catalog/bindings/math.lm2#L28638)

  norm * norm (magnitude) of vec

  **Result:** norm * norm

  **Call shape [`glm_vec4_norm2`](../../docs/core_catalog/bindings/math.lm2#L28638):**

  ```lm2
  math.linear\cglm\vec4_norm2(input_v)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  we can use this func instead of calling norm * norm, because it would call
  sqrtf function twice but with this func we can avoid func call, maybe this is
  not good name for this func

  </details>

  **Implementation in header:** [vec4.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-262) · [LMX adapter: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28570)

  Source: [vec4.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-249) · [LMX adapter: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28570) · [vec4.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-262) · [LMX adapter: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28570)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_556d5c255978f221).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L28646)

  infinity norm of vec4 Also known as Maximum norm. Infinity Norm is the largest magnitude among each element of a vector. It is calculated as the maximum of the absolute values of the vector components.

  **Result:** infinity norm

  **Call shape [`glm_vec4_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L28646):**

  ```lm2
  math.linear\cglm\vec4_norm_inf(input_v)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This computes:
  inf norm = max(|v[0]|, |v[1]|, |v[2]|, |v[3]|)

  </details>

  **Implementation in header:** [vec4.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-325) · [LMX adapter: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28570)

  Source: [vec4.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-310) · [LMX adapter: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28570) · [vec4.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-325) · [LMX adapter: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28570)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cec5369ab4aa4c69).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_norm_one`](../../docs/core_catalog/bindings/math.lm2#L28655)

  L1 norm of vec4 Also known as Manhattan Distance or Taxicab norm. L1 Norm is the sum of the magnitudes of the vectors in a space. It is calculated as the sum of the absolute values of the vector components. In this norm, all the components of the vector are weighted equally.

  **Result:** L1 norm

  **Call shape [`glm_vec4_norm_one`](../../docs/core_catalog/bindings/math.lm2#L28655):**

  ```lm2
  math.linear\cglm\vec4_norm_one(input_v)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This computes:
  L1 norm = |v[0]| + |v[1]| + |v[2]| + |v[3]|

  </details>

  **Implementation in header:** [vec4.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-300) · [LMX adapter: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28570)

  Source: [vec4.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-284) · [LMX adapter: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28570) · [vec4.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-300) · [LMX adapter: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28570)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_507db8d61e288fb0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_normalize`](../../docs/core_catalog/bindings/math.lm2#L28725)

  normalize vec4 and store result in same vec

  **Call shape [`glm_vec4_normalize`](../../docs/core_catalog/bindings/math.lm2#L28725):**

  ```lm2
  math.linear\cglm\vec4_normalize(input_v)
  ```

  **Implementation in header:** [vec4.h:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-962) · [LMX adapter: math.lm2:28694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28694)

  Source: [vec4.h:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-955) · [LMX adapter: math.lm2:28694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28694) · [vec4.h:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-962) · [LMX adapter: math.lm2:28694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28694)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8b3c6c186ef6e5cb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L28499)

  normalize vec4 to dest

  **Call shape [`glm_vec4_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L28499):**

  ```lm2
  math.linear\cglm\vec4_normalize_to(input_v input_dest)
  ```

  **Implementation in header:** [vec4.h:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-911) · [LMX adapter: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28404)

  Source: [vec4.h:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-903) · [LMX adapter: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28404) · [vec4.h:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-911) · [LMX adapter: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28404)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8f689255c8e66827).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_one`](../../docs/core_catalog/bindings/math.lm2#L28731)

  make vector one

  **Call shape [`glm_vec4_one`](../../docs/core_catalog/bindings/math.lm2#L28731):**

  ```lm2
  math.linear\cglm\vec4_one(input_v)
  ```

  **Implementation in header:** [vec4.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-216) · [LMX adapter: math.lm2:28694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28694)

  Source: [vec4.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-209) · [LMX adapter: math.lm2:28694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28694) · [vec4.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-216) · [LMX adapter: math.lm2:28694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28694)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3526bb425a89146b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_print`](../../docs/core_catalog/bindings/math.lm2#L23135)

  **Call shape [`glm_vec4_print`](../../docs/core_catalog/bindings/math.lm2#L23135):**

  ```lm2
  math.linear\cglm\vec4_print(input_vec input_ostream)
  ```

  **Implementation in header:** [io.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-247) · [LMX adapter: math.lm2:23123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23123)

  Source: [io.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-247) · [LMX adapter: math.lm2:23123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23123) · [io.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-247) · [LMX adapter: math.lm2:23123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23123)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_213d7970c35d4abd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L28538)

  reflection vector using an incident ray and a surface normal

  **Call shape [`glm_vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L28538):**

  ```lm2
  math.linear\cglm\vec4_reflect(input_v input_n input_dest)
  ```

  **Implementation in header:** [vec4.h:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1302) · [LMX adapter: math.lm2:28524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28524)

  Source: [vec4.h:1293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1293) · [LMX adapter: math.lm2:28524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28524) · [vec4.h:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1302) · [LMX adapter: math.lm2:28524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28524)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_03cbc4b6fb0cb31e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_refract`](../../docs/core_catalog/bindings/math.lm2#L23611)

  computes refraction vector for an incident vector and a surface normal.

  **Result:** true if refraction occurs; false if total internal reflection occurs.

  **Call shape [`glm_vec4_refract`](../../docs/core_catalog/bindings/math.lm2#L23611):**

  ```lm2
  math.linear\cglm\vec4_refract(input_v input_n input_eta input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  calculates the refraction vector based on Snell's law. If total internal reflection
  occurs (angle too great given eta), dest is set to zero and returns false.
  Otherwise, computes refraction vector, stores it in dest, and returns true.

  this implementation does not explicitly preserve the 'w' component of the
  incident vector 'I' in the output 'dest', users requiring the preservation of
  the 'w' component should manually adjust 'dest' after calling this function.

  </details>

  **Implementation in header:** [vec4.h:1332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1332) · [LMX adapter: math.lm2:23599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23599)

  Source: [vec4.h:1312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1312) · [LMX adapter: math.lm2:23599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23599) · [vec4.h:1332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1332) · [LMX adapter: math.lm2:23599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23599)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_15432721a9c0564f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L23344)

  multiply/scale vec4 vector with scalar: result = v * s

  **Call shape [`glm_vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L23344):**

  ```lm2
  math.linear\cglm\vec4_scale(input_v input_s input_dest)
  ```

  **Implementation in header:** [vec4.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-464) · [LMX adapter: math.lm2:23269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23269)

  Source: [vec4.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-455) · [LMX adapter: math.lm2:23269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23269) · [vec4.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-464) · [LMX adapter: math.lm2:23269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23269)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_acad670a8e7e44eb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_scale_as`](../../docs/core_catalog/bindings/math.lm2#L23352)

  make vec4 vector scale as specified: result = unit(v) * s

  **Call shape [`glm_vec4_scale_as`](../../docs/core_catalog/bindings/math.lm2#L23352):**

  ```lm2
  math.linear\cglm\vec4_scale_as(input_v input_s input_dest)
  ```

  **Implementation in header:** [vec4.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-488) · [LMX adapter: math.lm2:23269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23269)

  Source: [vec4.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-479) · [LMX adapter: math.lm2:23269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23269) · [vec4.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-488) · [LMX adapter: math.lm2:23269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23269)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2815f1e7de448575).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_sign`](../../docs/core_catalog/bindings/math.lm2#L28506)

  get sign of 32 bit float as +1, -1, 0

  **Call shape [`glm_vec4_sign`](../../docs/core_catalog/bindings/math.lm2#L28506):**

  ```lm2
  math.linear\cglm\vec4_sign(input_v input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Important: It returns 0 for zero/NaN input

  </details>

  **Implementation in header:** [vec4-ext.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-239) · [LMX adapter: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28404)

  Source: [vec4-ext.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-230) · [LMX adapter: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28404) · [vec4-ext.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-239) · [LMX adapter: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28404)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_26742df5a68de69e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L23586)

  smooth Hermite interpolation between two vectors

  **Call shape [`glm_vec4_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L23586):**

  ```lm2
  math.linear\cglm\vec4_smoothinterp(input_from input_to input_t input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  formula:  t^2 * (3 - 2*t)

  </details>

  **Implementation in header:** [vec4.h:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1213) · [LMX adapter: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23492)

  Source: [vec4.h:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1201) · [LMX adapter: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23492) · [vec4.h:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1213) · [LMX adapter: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23492)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8db61fcf4a684edd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L23595)

  smooth Hermite interpolation between two vectors (clamped)

  **Call shape [`glm_vec4_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L23595):**

  ```lm2
  math.linear\cglm\vec4_smoothinterpc(input_from input_to input_t input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  formula:  t^2 * (3 - 2*t)

  </details>

  **Implementation in header:** [vec4.h:1235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1235) · [LMX adapter: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23492)

  Source: [vec4.h:1223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1223) · [LMX adapter: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23492) · [vec4.h:1235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1235) · [LMX adapter: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23492)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f3a97a86906f1235).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L28297)

  threshold function with a smooth transition

  **Call shape [`glm_vec4_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L28297):**

  ```lm2
  math.linear\cglm\vec4_smoothstep(input_edge0 input_edge1 input_x input_dest)
  ```

  **Implementation in header:** [vec4.h:1194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1194) · [LMX adapter: math.lm2:28281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28281)

  Source: [vec4.h:1184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1184) · [LMX adapter: math.lm2:28281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28281) · [vec4.h:1194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1194) · [LMX adapter: math.lm2:28281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28281)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d8d8eb8821ea7cc5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L14203)

  threshold function with a smooth transition (unidimensional)

  **Call shape [`glm_vec4_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L14203):**

  ```lm2
  math.linear\cglm\vec4_smoothstep_uni(input_edge0 input_edge1 input_x input_dest)
  ```

  **Implementation in header:** [vec4.h:1177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1177) · [LMX adapter: math.lm2:14186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14186)

  Source: [vec4.h:1167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1167) · [LMX adapter: math.lm2:14186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14186) · [vec4.h:1177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1177) · [LMX adapter: math.lm2:14186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14186)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4ae5709fef1f8a99).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_sqrt`](../../docs/core_catalog/bindings/math.lm2#L28513)

  square root of each vector item

  **Call shape [`glm_vec4_sqrt`](../../docs/core_catalog/bindings/math.lm2#L28513):**

  ```lm2
  math.linear\cglm\vec4_sqrt(input_v input_dest)
  ```

  **Implementation in header:** [vec4-ext.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-389) · [LMX adapter: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28404)

  Source: [vec4-ext.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-381) · [LMX adapter: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28404) · [vec4-ext.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-389) · [LMX adapter: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28404)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_25fe0f3a8fbcf180).

  **Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_step`](../../docs/core_catalog/bindings/math.lm2#L28315)

  threshold function

  **Call shape [`glm_vec4_step`](../../docs/core_catalog/bindings/math.lm2#L28315):**

  ```lm2
  math.linear\cglm\vec4_step(input_edge input_x input_dest)
  ```

  **Implementation in header:** [vec4.h:1160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1160) · [LMX adapter: math.lm2:28301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28301)

  Source: [vec4.h:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1151) · [LMX adapter: math.lm2:28301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28301) · [vec4.h:1160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1160) · [LMX adapter: math.lm2:28301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28301)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0aba096689fa1d3f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_stepr`](../../docs/core_catalog/bindings/math.lm2#L23265)

  threshold a value with *vector* as the threshold condition is: (x < edge[i]) ? 0.0 : 1.0

  **Call shape [`glm_vec4_stepr`](../../docs/core_catalog/bindings/math.lm2#L23265):**

  ```lm2
  math.linear\cglm\vec4_stepr(input_edge input_x input_dest)
  ```

  **Implementation in header:** [vec4-ext.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-355) · [LMX adapter: math.lm2:23249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23249)

  Source: [vec4-ext.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-345) · [LMX adapter: math.lm2:23249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23249) · [vec4-ext.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-355) · [LMX adapter: math.lm2:23249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23249)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_00086266c34fba62).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_steps`](../../docs/core_catalog/bindings/math.lm2#L14677)

  threshold each vector item with scalar condition is: (x[i] < edge) ? 0.0 : 1.0

  **Call shape [`glm_vec4_steps`](../../docs/core_catalog/bindings/math.lm2#L14677):**

  ```lm2
  math.linear\cglm\vec4_steps(input_edge input_x input_dest)
  ```

  **Implementation in header:** [vec4-ext.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-338) · [LMX adapter: math.lm2:14662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14662)

  Source: [vec4-ext.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-328) · [LMX adapter: math.lm2:14662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14662) · [vec4-ext.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-338) · [LMX adapter: math.lm2:14662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14662)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c547d7aae9ca29b0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L28147)

  subtract b vector from a vector store result in dest (d = a - b)

  **Call shape [`glm_vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L28147):**

  ```lm2
  math.linear\cglm\vec4_sub(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec4.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-392) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931)

  Source: [vec4.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-383) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931) · [vec4.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-392) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9f64275acf8cf35d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L28155)

  sub two vectors and add result to dest

  **Call shape [`glm_vec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L28155):**

  ```lm2
  math.linear\cglm\vec4_subadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [vec4.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-580) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931)

  Source: [vec4.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-569) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931) · [vec4.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-580) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c7c0bf2998044b3d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_subs`](../../docs/core_catalog/bindings/math.lm2#L23360)

  subtract scalar from v vector store result in dest (d = v - vec(s))

  **Call shape [`glm_vec4_subs`](../../docs/core_catalog/bindings/math.lm2#L23360):**

  ```lm2
  math.linear\cglm\vec4_subs(input_v input_s input_dest)
  ```

  **Implementation in header:** [vec4.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-416) · [LMX adapter: math.lm2:23269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23269)

  Source: [vec4.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-407) · [LMX adapter: math.lm2:23269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23269) · [vec4.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-416) · [LMX adapter: math.lm2:23269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23269)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a615d1b565231f65).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L28163)

  sub two vectors and sub result to dest

  **Call shape [`glm_vec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L28163):**

  ```lm2
  math.linear\cglm\vec4_subsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it applies -= operator so dest must be initialized

  </details>

  **Implementation in header:** [vec4.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-714) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931)

  Source: [vec4.h:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-703) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931) · [vec4.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-714) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bca7479d6fbdce94).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_swap`](../../docs/core_catalog/bindings/math.lm2#L28259)

  swap two vectors

  **Call shape [`glm_vec4_swap`](../../docs/core_catalog/bindings/math.lm2#L28259):**

  ```lm2
  math.linear\cglm\vec4_swap(input_a input_b)
  ```

  **Implementation in header:** [vec4.h:1354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1354) · [LMX adapter: math.lm2:28247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28247)

  Source: [vec4.h:1349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1349) · [LMX adapter: math.lm2:28247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28247) · [vec4.h:1354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1354) · [LMX adapter: math.lm2:28247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28247)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6bd45db12f4c5259).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_swizzle`](../../docs/core_catalog/bindings/math.lm2#L23381)

  swizzle vector components

  **Call shape [`glm_vec4_swizzle`](../../docs/core_catalog/bindings/math.lm2#L23381):**

  ```lm2
  math.linear\cglm\vec4_swizzle(input_v input_mask input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  you can use existing masks e.g. GLM_XXXX, GLM_WZYX

  </details>

  **Implementation in header:** [vec4.h:1269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1269) · [LMX adapter: math.lm2:23365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23365)

  Source: [vec4.h:1258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1258) · [LMX adapter: math.lm2:23365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23365) · [vec4.h:1269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1269) · [LMX adapter: math.lm2:23365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23365)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b46e50c38b3c0999).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L28520)

  copy all members of [a] to [dest]

  **Call shape [`glm_vec4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L28520):**

  ```lm2
  math.linear\cglm\vec4_ucopy(input_v input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  alignment is not required

  </details>

  **Implementation in header:** [vec4.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-175) · [LMX adapter: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28404)

  Source: [vec4.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-165) · [LMX adapter: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28404) · [vec4.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-175) · [LMX adapter: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28404)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d70f2a573a4bef10).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\vec4_zero`](../../docs/core_catalog/bindings/math.lm2#L28737)

  make vector zero

  **Call shape [`glm_vec4_zero`](../../docs/core_catalog/bindings/math.lm2#L28737):**

  ```lm2
  math.linear\cglm\vec4_zero(input_v)
  ```

  **Implementation in header:** [vec4.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-194) · [LMX adapter: math.lm2:28694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28694)

  Source: [vec4.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-187) · [LMX adapter: math.lm2:28694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28694) · [vec4.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-194) · [LMX adapter: math.lm2:28694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28694)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ee4c9b60b6f7c059).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_perlin_vec4`](../../docs/core_catalog/bindings/math.lm2#L28338)

  **Call shape [`glmc_perlin_vec4`](../../docs/core_catalog/bindings/math.lm2#L28338):**

  ```lm2
  math.linear\cglm\glmc_perlin_vec4(input_point)
  ```

  **C implementation:** [noise.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fnoise.c&lang=en#line-13)

  Source: [noise.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fnoise.h&lang=en#line-18) · [LMX adapter: math.lm2:28333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28333) · [noise.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fnoise.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e69031dee91cbd60).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_plane_normalize`](../../docs/core_catalog/bindings/math.lm2#L28323)

  **Call shape [`glmc_plane_normalize`](../../docs/core_catalog/bindings/math.lm2#L28323):**

  ```lm2
  math.linear\cglm\glmc_plane_normalize(input_plane)
  ```

  **C implementation:** [plane.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fplane.c&lang=en#line-13)

  Source: [plane.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fplane.h&lang=en#line-18) · [LMX adapter: math.lm2:28319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28319) · [plane.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fplane.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_645713e6caca3aec).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

<a id="family-iv2"></a>
### Two-component integer vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v` | Input vectors of 2 integer components (`ivec2`); array `clamp` modifies it in place, while `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |

- [`math.linear\glmc_ivec2`](../../docs/core_catalog/bindings/math.lm2#L14702)

  **Call shape [`glmc_ivec2`](../../docs/core_catalog/bindings/math.lm2#L14702):**

  ```lm2
  math.linear\cglm\glmc_ivec2(input_v input_dest)
  ```

  **C implementation:** [ivec2.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-13)

  Source: [ivec2.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-18) · [LMX adapter: math.lm2:14696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14696) · [ivec2.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3576f0132ca2bb9f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec2_abs`](../../docs/core_catalog/bindings/math.lm2#L10542)

  **Call shape [`glmc_ivec2_abs`](../../docs/core_catalog/bindings/math.lm2#L10542):**

  ```lm2
  math.linear\cglm\glmc_ivec2_abs(input_v input_dest)
  ```

  **C implementation:** [ivec2.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-247)

  Source: [ivec2.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-174) · [LMX adapter: math.lm2:10537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10537) · [ivec2.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-247)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d55e468118e34cff).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec2_add`](../../docs/core_catalog/bindings/math.lm2#L10184)

  **Call shape [`glmc_ivec2_add`](../../docs/core_catalog/bindings/math.lm2#L10184):**

  ```lm2
  math.linear\cglm\glmc_ivec2_add(input_a input_b input_dest)
  ```

  **C implementation:** [ivec2.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-49)

  Source: [ivec2.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-42) · [LMX adapter: math.lm2:10178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10178) · [ivec2.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1ab54451e7562a4b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L10191)

  **Call shape [`glmc_ivec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L10191):**

  ```lm2
  math.linear\cglm\glmc_ivec2_addadd(input_a input_b input_dest)
  ```

  **C implementation:** [ivec2.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-103)

  Source: [ivec2.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-78) · [LMX adapter: math.lm2:10178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10178) · [ivec2.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-103)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a528898006187eac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec2_addadds`](../../docs/core_catalog/bindings/math.lm2#L14810)

  **Call shape [`glmc_ivec2_addadds`](../../docs/core_catalog/bindings/math.lm2#L14810):**

  ```lm2
  math.linear\cglm\glmc_ivec2_addadds(input_a input_s input_dest)
  ```

  **C implementation:** [ivec2.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-109)

  Source: [ivec2.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-82) · [LMX adapter: math.lm2:14802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14802) · [ivec2.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-109)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3a805e16a8dc64e6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec2_adds`](../../docs/core_catalog/bindings/math.lm2#L14905)

  **Call shape [`glmc_ivec2_adds`](../../docs/core_catalog/bindings/math.lm2#L14905):**

  ```lm2
  math.linear\cglm\glmc_ivec2_adds(input_v input_s input_dest)
  ```

  **C implementation:** [ivec2.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-55)

  Source: [ivec2.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-46) · [LMX adapter: math.lm2:14897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14897) · [ivec2.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-55)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_babc113dc48b4529).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L10198)

  **Call shape [`glmc_ivec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L10198):**

  ```lm2
  math.linear\cglm\glmc_ivec2_addsub(input_a input_b input_dest)
  ```

  **C implementation:** [ivec2.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-163)

  Source: [ivec2.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-118) · [LMX adapter: math.lm2:10178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10178) · [ivec2.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-163)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e168ed610d12d603).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec2_addsubs`](../../docs/core_catalog/bindings/math.lm2#L14817)

  **Call shape [`glmc_ivec2_addsubs`](../../docs/core_catalog/bindings/math.lm2#L14817):**

  ```lm2
  math.linear\cglm\glmc_ivec2_addsubs(input_a input_s input_dest)
  ```

  **C implementation:** [ivec2.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-169)

  Source: [ivec2.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-122) · [LMX adapter: math.lm2:14802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14802) · [ivec2.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-169)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4356fd1aa81b7912).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L14789)

  **Call shape [`glmc_ivec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L14789):**

  ```lm2
  math.linear\cglm\glmc_ivec2_clamp(input_v input_minVal input_maxVal)
  ```

  **C implementation:** [ivec2.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-241)

  Source: [ivec2.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-170) · [LMX adapter: math.lm2:14782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14782) · [ivec2.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-241)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dfb8bed2a459d16c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec2_copy`](../../docs/core_catalog/bindings/math.lm2#L10441)

  **Call shape [`glmc_ivec2_copy`](../../docs/core_catalog/bindings/math.lm2#L10441):**

  ```lm2
  math.linear\cglm\glmc_ivec2_copy(input_a input_dest)
  ```

  **C implementation:** [ivec2.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-19)

  Source: [ivec2.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-22) · [LMX adapter: math.lm2:10436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10436) · [ivec2.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2b0452525d1e9530).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec2_cross`](../../docs/core_catalog/bindings/math.lm2#L10487)

  **Call shape [`glmc_ivec2_cross`](../../docs/core_catalog/bindings/math.lm2#L10487):**

  ```lm2
  math.linear\cglm\glmc_ivec2_cross(input_a input_b)
  ```

  **C implementation:** [ivec2.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-43)

  Source: [ivec2.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-38) · [LMX adapter: math.lm2:10481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10481) · [ivec2.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fbbb56b82b5ca25a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cross product](https://en.wikipedia.org/wiki/Cross_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec2_distance`](../../docs/core_catalog/bindings/math.lm2#L10469)

  **Call shape [`glmc_ivec2_distance`](../../docs/core_catalog/bindings/math.lm2#L10469):**

  ```lm2
  math.linear\cglm\glmc_ivec2_distance(input_a input_b)
  ```

  **C implementation:** [ivec2.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-205)

  Source: [ivec2.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-146) · [LMX adapter: math.lm2:10463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10463) · [ivec2.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-205)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_71ab03db3c8b656a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L10493)

  **Call shape [`glmc_ivec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L10493):**

  ```lm2
  math.linear\cglm\glmc_ivec2_distance2(input_a input_b)
  ```

  **C implementation:** [ivec2.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-199)

  Source: [ivec2.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-142) · [LMX adapter: math.lm2:10481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10481) · [ivec2.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-199)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6a5095be24a74af4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec2_div`](../../docs/core_catalog/bindings/math.lm2#L10205)

  **Call shape [`glmc_ivec2_div`](../../docs/core_catalog/bindings/math.lm2#L10205):**

  ```lm2
  math.linear\cglm\glmc_ivec2_div(input_a input_b input_dest)
  ```

  **C implementation:** [ivec2.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-85)

  Source: [ivec2.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-66) · [LMX adapter: math.lm2:10178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10178) · [ivec2.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-85)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a412f23ffb41bec9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec2_divs`](../../docs/core_catalog/bindings/math.lm2#L14912)

  **Call shape [`glmc_ivec2_divs`](../../docs/core_catalog/bindings/math.lm2#L14912):**

  ```lm2
  math.linear\cglm\glmc_ivec2_divs(input_v input_s input_dest)
  ```

  **C implementation:** [ivec2.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-91)

  Source: [ivec2.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-70) · [LMX adapter: math.lm2:14897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14897) · [ivec2.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-91)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_43772c6189d0009e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec2_dot`](../../docs/core_catalog/bindings/math.lm2#L10499)

  **Call shape [`glmc_ivec2_dot`](../../docs/core_catalog/bindings/math.lm2#L10499):**

  ```lm2
  math.linear\cglm\glmc_ivec2_dot(input_a input_b)
  ```

  **C implementation:** [ivec2.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-37)

  Source: [ivec2.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-34) · [LMX adapter: math.lm2:10481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10481) · [ivec2.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0a11f7057f3dfaf7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Dot product](https://en.wikipedia.org/wiki/Dot_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec2_eq`](../../docs/core_catalog/bindings/math.lm2#L14760)

  **Call shape [`glmc_ivec2_eq`](../../docs/core_catalog/bindings/math.lm2#L14760):**

  ```lm2
  math.linear\cglm\glmc_ivec2_eq(input_v input_val)
  ```

  <a id="worked-capi_09a70b963da21ddf"></a>
  **LMX example · `glmc_ivec2_eq`**

  Record the answer from `glmc_ivec2_eq` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := math.linear\cglm\glmc_ivec2_eq(v val)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [ivec2.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-217)

  Source: [ivec2.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-154) · [LMX adapter: math.lm2:14753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14753) · [ivec2.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-217)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_09a70b963da21ddf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L10533)

  **Call shape [`glmc_ivec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L10533):**

  ```lm2
  math.linear\cglm\glmc_ivec2_eqv(input_a input_b)
  ```

  **C implementation:** [ivec2.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-223)

  Source: [ivec2.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-158) · [LMX adapter: math.lm2:10527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10527) · [ivec2.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-223)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7bbb2fd05117b197).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec2_fill`](../../docs/core_catalog/bindings/math.lm2#L14770)

  **Call shape [`glmc_ivec2_fill`](../../docs/core_catalog/bindings/math.lm2#L14770):**

  ```lm2
  math.linear\cglm\glmc_ivec2_fill(input_v input_val)
  ```

  **C implementation:** [ivec2.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-211)

  Source: [ivec2.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-150) · [LMX adapter: math.lm2:14764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14764) · [ivec2.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-211)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5a36c387655fea4b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L10212)

  **Call shape [`glmc_ivec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L10212):**

  ```lm2
  math.linear\cglm\glmc_ivec2_maxadd(input_a input_b input_dest)
  ```

  **C implementation:** [ivec2.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-139)

  Source: [ivec2.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-102) · [LMX adapter: math.lm2:10178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10178) · [ivec2.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-139)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ad00ac80fa2464cf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L10219)

  **Call shape [`glmc_ivec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L10219):**

  ```lm2
  math.linear\cglm\glmc_ivec2_maxsub(input_a input_b input_dest)
  ```

  **C implementation:** [ivec2.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-187)

  Source: [ivec2.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-134) · [LMX adapter: math.lm2:10178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10178) · [ivec2.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-187)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e753552450b7f593).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L10226)

  **Call shape [`glmc_ivec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L10226):**

  ```lm2
  math.linear\cglm\glmc_ivec2_maxv(input_a input_b input_dest)
  ```

  **C implementation:** [ivec2.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-229)

  Source: [ivec2.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-162) · [LMX adapter: math.lm2:10178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10178) · [ivec2.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-229)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9fd49e79cbcee66b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L10233)

  **Call shape [`glmc_ivec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L10233):**

  ```lm2
  math.linear\cglm\glmc_ivec2_minadd(input_a input_b input_dest)
  ```

  **C implementation:** [ivec2.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-145)

  Source: [ivec2.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-106) · [LMX adapter: math.lm2:10178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10178) · [ivec2.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-145)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_50918c695c74112b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L10240)

  **Call shape [`glmc_ivec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L10240):**

  ```lm2
  math.linear\cglm\glmc_ivec2_minsub(input_a input_b input_dest)
  ```

  **C implementation:** [ivec2.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-193)

  Source: [ivec2.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-138) · [LMX adapter: math.lm2:10178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10178) · [ivec2.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-193)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d16c6f151bd010fe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec2_minv`](../../docs/core_catalog/bindings/math.lm2#L10247)

  **Call shape [`glmc_ivec2_minv`](../../docs/core_catalog/bindings/math.lm2#L10247):**

  ```lm2
  math.linear\cglm\glmc_ivec2_minv(input_a input_b input_dest)
  ```

  **C implementation:** [ivec2.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-235)

  Source: [ivec2.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-166) · [LMX adapter: math.lm2:10178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10178) · [ivec2.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-235)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_78d3662cb3e7d1e7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec2_mod`](../../docs/core_catalog/bindings/math.lm2#L10254)

  **Call shape [`glmc_ivec2_mod`](../../docs/core_catalog/bindings/math.lm2#L10254):**

  ```lm2
  math.linear\cglm\glmc_ivec2_mod(input_a input_b input_dest)
  ```

  **C implementation:** [ivec2.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-97)

  Source: [ivec2.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-74) · [LMX adapter: math.lm2:10178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10178) · [ivec2.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-97)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_687dbca255f7c05c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec2_mul`](../../docs/core_catalog/bindings/math.lm2#L10261)

  **Call shape [`glmc_ivec2_mul`](../../docs/core_catalog/bindings/math.lm2#L10261):**

  ```lm2
  math.linear\cglm\glmc_ivec2_mul(input_a input_b input_dest)
  ```

  **C implementation:** [ivec2.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-73)

  Source: [ivec2.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-58) · [LMX adapter: math.lm2:10178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10178) · [ivec2.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-73)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8e37b18a27fafa0d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L10268)

  **Call shape [`glmc_ivec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L10268):**

  ```lm2
  math.linear\cglm\glmc_ivec2_muladd(input_a input_b input_dest)
  ```

  **C implementation:** [ivec2.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-127)

  Source: [ivec2.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-94) · [LMX adapter: math.lm2:10178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10178) · [ivec2.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-127)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_44243c0fe9a4bf62).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L14824)

  **Call shape [`glmc_ivec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L14824):**

  ```lm2
  math.linear\cglm\glmc_ivec2_muladds(input_a input_s input_dest)
  ```

  **C implementation:** [ivec2.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-133)

  Source: [ivec2.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-98) · [LMX adapter: math.lm2:14802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14802) · [ivec2.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-133)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3a1d81c3e19af272).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L10275)

  **Call shape [`glmc_ivec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L10275):**

  ```lm2
  math.linear\cglm\glmc_ivec2_mulsub(input_a input_b input_dest)
  ```

  **C implementation:** [ivec2.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-175)

  Source: [ivec2.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-126) · [LMX adapter: math.lm2:10178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10178) · [ivec2.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-175)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c50e93389c9fe350).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L14831)

  **Call shape [`glmc_ivec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L14831):**

  ```lm2
  math.linear\cglm\glmc_ivec2_mulsubs(input_a input_s input_dest)
  ```

  **C implementation:** [ivec2.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-181)

  Source: [ivec2.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-130) · [LMX adapter: math.lm2:14802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14802) · [ivec2.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-181)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_04ec580c81e71b6f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec2_one`](../../docs/core_catalog/bindings/math.lm2#L10557)

  **Call shape [`glmc_ivec2_one`](../../docs/core_catalog/bindings/math.lm2#L10557):**

  ```lm2
  math.linear\cglm\glmc_ivec2_one(input_v)
  ```

  **C implementation:** [ivec2.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-31)

  Source: [ivec2.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-30) · [LMX adapter: math.lm2:10553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10553) · [ivec2.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9df4fda28fc7a112).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec2_scale`](../../docs/core_catalog/bindings/math.lm2#L14919)

  **Call shape [`glmc_ivec2_scale`](../../docs/core_catalog/bindings/math.lm2#L14919):**

  ```lm2
  math.linear\cglm\glmc_ivec2_scale(input_v input_s input_dest)
  ```

  **C implementation:** [ivec2.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-79)

  Source: [ivec2.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-62) · [LMX adapter: math.lm2:14897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14897) · [ivec2.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-79)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0b31b50be5a24512).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec2_sub`](../../docs/core_catalog/bindings/math.lm2#L10282)

  **Call shape [`glmc_ivec2_sub`](../../docs/core_catalog/bindings/math.lm2#L10282):**

  ```lm2
  math.linear\cglm\glmc_ivec2_sub(input_a input_b input_dest)
  ```

  **C implementation:** [ivec2.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-61)

  Source: [ivec2.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-50) · [LMX adapter: math.lm2:10178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10178) · [ivec2.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-61)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_42c86441f86433d2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L10289)

  **Call shape [`glmc_ivec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L10289):**

  ```lm2
  math.linear\cglm\glmc_ivec2_subadd(input_a input_b input_dest)
  ```

  **C implementation:** [ivec2.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-115)

  Source: [ivec2.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-86) · [LMX adapter: math.lm2:10178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10178) · [ivec2.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-115)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b3ef6c71d77fde14).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec2_subadds`](../../docs/core_catalog/bindings/math.lm2#L14838)

  **Call shape [`glmc_ivec2_subadds`](../../docs/core_catalog/bindings/math.lm2#L14838):**

  ```lm2
  math.linear\cglm\glmc_ivec2_subadds(input_a input_s input_dest)
  ```

  **C implementation:** [ivec2.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-121)

  Source: [ivec2.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-90) · [LMX adapter: math.lm2:14802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14802) · [ivec2.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-121)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cf7a6f32eadc4b6f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec2_subs`](../../docs/core_catalog/bindings/math.lm2#L14926)

  **Call shape [`glmc_ivec2_subs`](../../docs/core_catalog/bindings/math.lm2#L14926):**

  ```lm2
  math.linear\cglm\glmc_ivec2_subs(input_v input_s input_dest)
  ```

  **C implementation:** [ivec2.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-67)

  Source: [ivec2.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-54) · [LMX adapter: math.lm2:14897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14897) · [ivec2.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-67)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ce9299716175229c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L10296)

  **Call shape [`glmc_ivec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L10296):**

  ```lm2
  math.linear\cglm\glmc_ivec2_subsub(input_a input_b input_dest)
  ```

  **C implementation:** [ivec2.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-151)

  Source: [ivec2.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-110) · [LMX adapter: math.lm2:10178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10178) · [ivec2.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-151)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dbe9948c65600d0d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec2_subsubs`](../../docs/core_catalog/bindings/math.lm2#L14845)

  **Call shape [`glmc_ivec2_subsubs`](../../docs/core_catalog/bindings/math.lm2#L14845):**

  ```lm2
  math.linear\cglm\glmc_ivec2_subsubs(input_a input_s input_dest)
  ```

  **C implementation:** [ivec2.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-157)

  Source: [ivec2.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-114) · [LMX adapter: math.lm2:14802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14802) · [ivec2.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-157)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_42064c2f8f629c6d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec2_zero`](../../docs/core_catalog/bindings/math.lm2#L10562)

  **Call shape [`glmc_ivec2_zero`](../../docs/core_catalog/bindings/math.lm2#L10562):**

  ```lm2
  math.linear\cglm\glmc_ivec2_zero(input_v)
  ```

  **C implementation:** [ivec2.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-25)

  Source: [ivec2.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-26) · [LMX adapter: math.lm2:10553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10553) · [ivec2.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_192575bb476ce63d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

<a id="family-iv3"></a>
### Three-component integer vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v` | Input vectors of 3 integer components (`ivec3`); array `clamp` modifies it in place, while `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |

- [`math.linear\glmc_ivec3`](../../docs/core_catalog/bindings/math.lm2#L15745)

  **Call shape [`glmc_ivec3`](../../docs/core_catalog/bindings/math.lm2#L15745):**

  ```lm2
  math.linear\cglm\glmc_ivec3(input_v4 input_dest)
  ```

  **C implementation:** [ivec3.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-13)

  Source: [ivec3.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-18) · [LMX adapter: math.lm2:15739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15739) · [ivec3.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bf30f2aedd91cc91).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec3_abs`](../../docs/core_catalog/bindings/math.lm2#L11149)

  **Call shape [`glmc_ivec3_abs`](../../docs/core_catalog/bindings/math.lm2#L11149):**

  ```lm2
  math.linear\cglm\glmc_ivec3_abs(input_v input_dest)
  ```

  **C implementation:** [ivec3.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-253)

  Source: [ivec3.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-178) · [LMX adapter: math.lm2:11144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11144) · [ivec3.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-253)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a19e0878de403715).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec3_add`](../../docs/core_catalog/bindings/math.lm2#L10805)

  **Call shape [`glmc_ivec3_add`](../../docs/core_catalog/bindings/math.lm2#L10805):**

  ```lm2
  math.linear\cglm\glmc_ivec3_add(input_a input_b input_dest)
  ```

  **C implementation:** [ivec3.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-55)

  Source: [ivec3.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-46) · [LMX adapter: math.lm2:10799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10799) · [ivec3.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-55)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_975d2b8b0562b89a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L10812)

  **Call shape [`glmc_ivec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L10812):**

  ```lm2
  math.linear\cglm\glmc_ivec3_addadd(input_a input_b input_dest)
  ```

  **C implementation:** [ivec3.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-109)

  Source: [ivec3.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-82) · [LMX adapter: math.lm2:10799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10799) · [ivec3.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-109)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fc408b31670c778b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec3_addadds`](../../docs/core_catalog/bindings/math.lm2#L15209)

  **Call shape [`glmc_ivec3_addadds`](../../docs/core_catalog/bindings/math.lm2#L15209):**

  ```lm2
  math.linear\cglm\glmc_ivec3_addadds(input_a input_s input_dest)
  ```

  **C implementation:** [ivec3.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-115)

  Source: [ivec3.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-86) · [LMX adapter: math.lm2:15201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15201) · [ivec3.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-115)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f88c7af71091c735).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec3_adds`](../../docs/core_catalog/bindings/math.lm2#L15304)

  **Call shape [`glmc_ivec3_adds`](../../docs/core_catalog/bindings/math.lm2#L15304):**

  ```lm2
  math.linear\cglm\glmc_ivec3_adds(input_v input_s input_dest)
  ```

  **C implementation:** [ivec3.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-61)

  Source: [ivec3.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-50) · [LMX adapter: math.lm2:15296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15296) · [ivec3.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-61)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_89e1308c5787e03d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L10819)

  **Call shape [`glmc_ivec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L10819):**

  ```lm2
  math.linear\cglm\glmc_ivec3_addsub(input_a input_b input_dest)
  ```

  **C implementation:** [ivec3.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-169)

  Source: [ivec3.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-122) · [LMX adapter: math.lm2:10799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10799) · [ivec3.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-169)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1ff91cd5cbdba079).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec3_addsubs`](../../docs/core_catalog/bindings/math.lm2#L15216)

  **Call shape [`glmc_ivec3_addsubs`](../../docs/core_catalog/bindings/math.lm2#L15216):**

  ```lm2
  math.linear\cglm\glmc_ivec3_addsubs(input_a input_s input_dest)
  ```

  **C implementation:** [ivec3.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-175)

  Source: [ivec3.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-126) · [LMX adapter: math.lm2:15201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15201) · [ivec3.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-175)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_857c00745ed7905f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L15188)

  **Call shape [`glmc_ivec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L15188):**

  ```lm2
  math.linear\cglm\glmc_ivec3_clamp(input_v input_minVal input_maxVal)
  ```

  **C implementation:** [ivec3.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-247)

  Source: [ivec3.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-174) · [LMX adapter: math.lm2:15181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15181) · [ivec3.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-247)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b040a82fadc870c9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec3_copy`](../../docs/core_catalog/bindings/math.lm2#L11062)

  **Call shape [`glmc_ivec3_copy`](../../docs/core_catalog/bindings/math.lm2#L11062):**

  ```lm2
  math.linear\cglm\glmc_ivec3_copy(input_a input_dest)
  ```

  **C implementation:** [ivec3.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-19)

  Source: [ivec3.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-22) · [LMX adapter: math.lm2:11057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11057) · [ivec3.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c175f46baf4f098e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec3_distance`](../../docs/core_catalog/bindings/math.lm2#L11090)

  **Call shape [`glmc_ivec3_distance`](../../docs/core_catalog/bindings/math.lm2#L11090):**

  ```lm2
  math.linear\cglm\glmc_ivec3_distance(input_a input_b)
  ```

  **C implementation:** [ivec3.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-211)

  Source: [ivec3.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-150) · [LMX adapter: math.lm2:11084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11084) · [ivec3.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-211)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_054b03383c263e24).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L11108)

  **Call shape [`glmc_ivec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L11108):**

  ```lm2
  math.linear\cglm\glmc_ivec3_distance2(input_a input_b)
  ```

  **C implementation:** [ivec3.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-205)

  Source: [ivec3.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-146) · [LMX adapter: math.lm2:11102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11102) · [ivec3.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-205)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_118ece7ee49763d2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec3_div`](../../docs/core_catalog/bindings/math.lm2#L10826)

  **Call shape [`glmc_ivec3_div`](../../docs/core_catalog/bindings/math.lm2#L10826):**

  ```lm2
  math.linear\cglm\glmc_ivec3_div(input_a input_b input_dest)
  ```

  **C implementation:** [ivec3.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-91)

  Source: [ivec3.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-70) · [LMX adapter: math.lm2:10799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10799) · [ivec3.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-91)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0ba6b32f5ba50d05).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec3_divs`](../../docs/core_catalog/bindings/math.lm2#L15311)

  **Call shape [`glmc_ivec3_divs`](../../docs/core_catalog/bindings/math.lm2#L15311):**

  ```lm2
  math.linear\cglm\glmc_ivec3_divs(input_v input_s input_dest)
  ```

  **C implementation:** [ivec3.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-97)

  Source: [ivec3.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-74) · [LMX adapter: math.lm2:15296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15296) · [ivec3.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-97)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9cd8ee1332be8fbf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec3_dot`](../../docs/core_catalog/bindings/math.lm2#L11114)

  **Call shape [`glmc_ivec3_dot`](../../docs/core_catalog/bindings/math.lm2#L11114):**

  ```lm2
  math.linear\cglm\glmc_ivec3_dot(input_a input_b)
  ```

  **C implementation:** [ivec3.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-37)

  Source: [ivec3.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-34) · [LMX adapter: math.lm2:11102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11102) · [ivec3.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_40e3466e2606ff50).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Dot product](https://en.wikipedia.org/wiki/Dot_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec3_eq`](../../docs/core_catalog/bindings/math.lm2#L15159)

  **Call shape [`glmc_ivec3_eq`](../../docs/core_catalog/bindings/math.lm2#L15159):**

  ```lm2
  math.linear\cglm\glmc_ivec3_eq(input_v input_val)
  ```

  <a id="worked-capi_ed783f401765a040"></a>
  **LMX example · `glmc_ivec3_eq`**

  Record the answer from `glmc_ivec3_eq` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := math.linear\cglm\glmc_ivec3_eq(v val)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [ivec3.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-223)

  Source: [ivec3.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-158) · [LMX adapter: math.lm2:15152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15152) · [ivec3.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-223)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ed783f401765a040).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L11140)

  **Call shape [`glmc_ivec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L11140):**

  ```lm2
  math.linear\cglm\glmc_ivec3_eqv(input_a input_b)
  ```

  **C implementation:** [ivec3.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-229)

  Source: [ivec3.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-162) · [LMX adapter: math.lm2:11134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11134) · [ivec3.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-229)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_93e9306bf3527819).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec3_fill`](../../docs/core_catalog/bindings/math.lm2#L15169)

  **Call shape [`glmc_ivec3_fill`](../../docs/core_catalog/bindings/math.lm2#L15169):**

  ```lm2
  math.linear\cglm\glmc_ivec3_fill(input_v input_val)
  ```

  **C implementation:** [ivec3.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-217)

  Source: [ivec3.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-154) · [LMX adapter: math.lm2:15163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15163) · [ivec3.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-217)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ae7dceca7dc077a7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L10833)

  **Call shape [`glmc_ivec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L10833):**

  ```lm2
  math.linear\cglm\glmc_ivec3_maxadd(input_a input_b input_dest)
  ```

  **C implementation:** [ivec3.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-145)

  Source: [ivec3.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-106) · [LMX adapter: math.lm2:10799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10799) · [ivec3.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-145)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_874ce32cc45400ae).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L10840)

  **Call shape [`glmc_ivec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L10840):**

  ```lm2
  math.linear\cglm\glmc_ivec3_maxsub(input_a input_b input_dest)
  ```

  **C implementation:** [ivec3.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-193)

  Source: [ivec3.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-138) · [LMX adapter: math.lm2:10799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10799) · [ivec3.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-193)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_acf6bc59a1705f02).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L10847)

  **Call shape [`glmc_ivec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L10847):**

  ```lm2
  math.linear\cglm\glmc_ivec3_maxv(input_a input_b input_dest)
  ```

  **C implementation:** [ivec3.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-235)

  Source: [ivec3.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-166) · [LMX adapter: math.lm2:10799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10799) · [ivec3.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-235)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a2fdf2cb61f8d1bb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L10854)

  **Call shape [`glmc_ivec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L10854):**

  ```lm2
  math.linear\cglm\glmc_ivec3_minadd(input_a input_b input_dest)
  ```

  **C implementation:** [ivec3.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-151)

  Source: [ivec3.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-110) · [LMX adapter: math.lm2:10799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10799) · [ivec3.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-151)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cdbee92e52260a32).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L10861)

  **Call shape [`glmc_ivec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L10861):**

  ```lm2
  math.linear\cglm\glmc_ivec3_minsub(input_a input_b input_dest)
  ```

  **C implementation:** [ivec3.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-199)

  Source: [ivec3.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-142) · [LMX adapter: math.lm2:10799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10799) · [ivec3.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-199)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_789cce10f3086f6b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec3_minv`](../../docs/core_catalog/bindings/math.lm2#L10868)

  **Call shape [`glmc_ivec3_minv`](../../docs/core_catalog/bindings/math.lm2#L10868):**

  ```lm2
  math.linear\cglm\glmc_ivec3_minv(input_a input_b input_dest)
  ```

  **C implementation:** [ivec3.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-241)

  Source: [ivec3.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-170) · [LMX adapter: math.lm2:10799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10799) · [ivec3.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-241)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_24281669ad275f8e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec3_mod`](../../docs/core_catalog/bindings/math.lm2#L10875)

  **Call shape [`glmc_ivec3_mod`](../../docs/core_catalog/bindings/math.lm2#L10875):**

  ```lm2
  math.linear\cglm\glmc_ivec3_mod(input_a input_b input_dest)
  ```

  **C implementation:** [ivec3.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-103)

  Source: [ivec3.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-78) · [LMX adapter: math.lm2:10799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10799) · [ivec3.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-103)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_66794f4ee0835a7b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec3_mul`](../../docs/core_catalog/bindings/math.lm2#L10882)

  **Call shape [`glmc_ivec3_mul`](../../docs/core_catalog/bindings/math.lm2#L10882):**

  ```lm2
  math.linear\cglm\glmc_ivec3_mul(input_a input_b input_dest)
  ```

  **C implementation:** [ivec3.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-79)

  Source: [ivec3.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-62) · [LMX adapter: math.lm2:10799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10799) · [ivec3.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-79)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a77ef5b1d4d26054).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L10889)

  **Call shape [`glmc_ivec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L10889):**

  ```lm2
  math.linear\cglm\glmc_ivec3_muladd(input_a input_b input_dest)
  ```

  **C implementation:** [ivec3.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-133)

  Source: [ivec3.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-98) · [LMX adapter: math.lm2:10799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10799) · [ivec3.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-133)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a083294e67d27342).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L15223)

  **Call shape [`glmc_ivec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L15223):**

  ```lm2
  math.linear\cglm\glmc_ivec3_muladds(input_a input_s input_dest)
  ```

  **C implementation:** [ivec3.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-139)

  Source: [ivec3.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-102) · [LMX adapter: math.lm2:15201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15201) · [ivec3.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-139)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_40f6e24fa7024c12).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L10896)

  **Call shape [`glmc_ivec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L10896):**

  ```lm2
  math.linear\cglm\glmc_ivec3_mulsub(input_a input_b input_dest)
  ```

  **C implementation:** [ivec3.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-181)

  Source: [ivec3.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-130) · [LMX adapter: math.lm2:10799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10799) · [ivec3.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-181)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_70311950b7bc525b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L15230)

  **Call shape [`glmc_ivec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L15230):**

  ```lm2
  math.linear\cglm\glmc_ivec3_mulsubs(input_a input_s input_dest)
  ```

  **C implementation:** [ivec3.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-187)

  Source: [ivec3.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-134) · [LMX adapter: math.lm2:15201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15201) · [ivec3.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-187)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_45371c57a0ee03e1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec3_norm`](../../docs/core_catalog/bindings/math.lm2#L11165)

  **Call shape [`glmc_ivec3_norm`](../../docs/core_catalog/bindings/math.lm2#L11165):**

  ```lm2
  math.linear\cglm\glmc_ivec3_norm(input_v)
  ```

  **C implementation:** [ivec3.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-49)

  Source: [ivec3.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-42) · [LMX adapter: math.lm2:11160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11160) · [ivec3.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_01b2d0f907de55a9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L11170)

  **Call shape [`glmc_ivec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L11170):**

  ```lm2
  math.linear\cglm\glmc_ivec3_norm2(input_v)
  ```

  **C implementation:** [ivec3.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-43)

  Source: [ivec3.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-38) · [LMX adapter: math.lm2:11160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11160) · [ivec3.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_45dfcf5322541159).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec3_one`](../../docs/core_catalog/bindings/math.lm2#L11192)

  **Call shape [`glmc_ivec3_one`](../../docs/core_catalog/bindings/math.lm2#L11192):**

  ```lm2
  math.linear\cglm\glmc_ivec3_one(input_v)
  ```

  **C implementation:** [ivec3.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-31)

  Source: [ivec3.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-30) · [LMX adapter: math.lm2:11188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11188) · [ivec3.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8ba3350c8dfe2733).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec3_scale`](../../docs/core_catalog/bindings/math.lm2#L15318)

  **Call shape [`glmc_ivec3_scale`](../../docs/core_catalog/bindings/math.lm2#L15318):**

  ```lm2
  math.linear\cglm\glmc_ivec3_scale(input_v input_s input_dest)
  ```

  **C implementation:** [ivec3.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-85)

  Source: [ivec3.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-66) · [LMX adapter: math.lm2:15296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15296) · [ivec3.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-85)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_020f08b8a04faaa4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec3_sub`](../../docs/core_catalog/bindings/math.lm2#L10903)

  **Call shape [`glmc_ivec3_sub`](../../docs/core_catalog/bindings/math.lm2#L10903):**

  ```lm2
  math.linear\cglm\glmc_ivec3_sub(input_a input_b input_dest)
  ```

  **C implementation:** [ivec3.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-67)

  Source: [ivec3.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-54) · [LMX adapter: math.lm2:10799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10799) · [ivec3.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-67)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_aba4bd1f70cb5514).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L10910)

  **Call shape [`glmc_ivec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L10910):**

  ```lm2
  math.linear\cglm\glmc_ivec3_subadd(input_a input_b input_dest)
  ```

  **C implementation:** [ivec3.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-121)

  Source: [ivec3.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-90) · [LMX adapter: math.lm2:10799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10799) · [ivec3.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-121)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_da6a880d0573ae67).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec3_subadds`](../../docs/core_catalog/bindings/math.lm2#L15237)

  **Call shape [`glmc_ivec3_subadds`](../../docs/core_catalog/bindings/math.lm2#L15237):**

  ```lm2
  math.linear\cglm\glmc_ivec3_subadds(input_a input_s input_dest)
  ```

  **C implementation:** [ivec3.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-127)

  Source: [ivec3.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-94) · [LMX adapter: math.lm2:15201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15201) · [ivec3.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-127)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_735acdab41879243).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec3_subs`](../../docs/core_catalog/bindings/math.lm2#L15325)

  **Call shape [`glmc_ivec3_subs`](../../docs/core_catalog/bindings/math.lm2#L15325):**

  ```lm2
  math.linear\cglm\glmc_ivec3_subs(input_v input_s input_dest)
  ```

  **C implementation:** [ivec3.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-73)

  Source: [ivec3.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-58) · [LMX adapter: math.lm2:15296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15296) · [ivec3.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-73)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b80592886a17545a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L10917)

  **Call shape [`glmc_ivec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L10917):**

  ```lm2
  math.linear\cglm\glmc_ivec3_subsub(input_a input_b input_dest)
  ```

  **C implementation:** [ivec3.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-157)

  Source: [ivec3.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-114) · [LMX adapter: math.lm2:10799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10799) · [ivec3.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-157)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6b5579cbc35b197a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec3_subsubs`](../../docs/core_catalog/bindings/math.lm2#L15244)

  **Call shape [`glmc_ivec3_subsubs`](../../docs/core_catalog/bindings/math.lm2#L15244):**

  ```lm2
  math.linear\cglm\glmc_ivec3_subsubs(input_a input_s input_dest)
  ```

  **C implementation:** [ivec3.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-163)

  Source: [ivec3.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-118) · [LMX adapter: math.lm2:15201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15201) · [ivec3.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-163)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d56d3ba7fa25ae74).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec3_zero`](../../docs/core_catalog/bindings/math.lm2#L11197)

  **Call shape [`glmc_ivec3_zero`](../../docs/core_catalog/bindings/math.lm2#L11197):**

  ```lm2
  math.linear\cglm\glmc_ivec3_zero(input_v)
  ```

  **C implementation:** [ivec3.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-25)

  Source: [ivec3.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-26) · [LMX adapter: math.lm2:11188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11188) · [ivec3.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8c68680b09ca3b93).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

<a id="family-iv4"></a>
### Four-component integer vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v` | Input vectors of 4 integer components (`ivec4`); array `clamp` modifies it in place, while `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |

- [`math.linear\glmc_ivec4`](../../docs/core_catalog/bindings/math.lm2#L15370)

  **Call shape [`glmc_ivec4`](../../docs/core_catalog/bindings/math.lm2#L15370):**

  ```lm2
  math.linear\cglm\glmc_ivec4(input_v3 input_last input_dest)
  ```

  **C implementation:** [ivec4.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-13)

  Source: [ivec4.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-18) · [LMX adapter: math.lm2:15362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15362) · [ivec4.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1d34a2ed0bbdc76d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec4_abs`](../../docs/core_catalog/bindings/math.lm2#L11726)

  **Call shape [`glmc_ivec4_abs`](../../docs/core_catalog/bindings/math.lm2#L11726):**

  ```lm2
  math.linear\cglm\glmc_ivec4_abs(input_v input_dest)
  ```

  **C implementation:** [ivec4.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-199)

  Source: [ivec4.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-142) · [LMX adapter: math.lm2:11721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11721) · [ivec4.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-199)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_882bf0b660bbc1c2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec4_add`](../../docs/core_catalog/bindings/math.lm2#L11447)

  **Call shape [`glmc_ivec4_add`](../../docs/core_catalog/bindings/math.lm2#L11447):**

  ```lm2
  math.linear\cglm\glmc_ivec4_add(input_a input_b input_dest)
  ```

  **C implementation:** [ivec4.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-37)

  Source: [ivec4.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-34) · [LMX adapter: math.lm2:11441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11441) · [ivec4.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2f3b6a62ecedd1ba).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L11454)

  **Call shape [`glmc_ivec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L11454):**

  ```lm2
  math.linear\cglm\glmc_ivec4_addadd(input_a input_b input_dest)
  ```

  **C implementation:** [ivec4.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-73)

  Source: [ivec4.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-58) · [LMX adapter: math.lm2:11441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11441) · [ivec4.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-73)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_030d7f7913440b89).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec4_addadds`](../../docs/core_catalog/bindings/math.lm2#L15601)

  **Call shape [`glmc_ivec4_addadds`](../../docs/core_catalog/bindings/math.lm2#L15601):**

  ```lm2
  math.linear\cglm\glmc_ivec4_addadds(input_a input_s input_dest)
  ```

  **C implementation:** [ivec4.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-79)

  Source: [ivec4.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-62) · [LMX adapter: math.lm2:15593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15593) · [ivec4.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-79)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ef295c9b9b84cd7a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec4_adds`](../../docs/core_catalog/bindings/math.lm2#L15696)

  **Call shape [`glmc_ivec4_adds`](../../docs/core_catalog/bindings/math.lm2#L15696):**

  ```lm2
  math.linear\cglm\glmc_ivec4_adds(input_v input_s input_dest)
  ```

  **C implementation:** [ivec4.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-43)

  Source: [ivec4.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-38) · [LMX adapter: math.lm2:15688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15688) · [ivec4.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_153c5f6b365a27bd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L11461)

  **Call shape [`glmc_ivec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L11461):**

  ```lm2
  math.linear\cglm\glmc_ivec4_addsub(input_a input_b input_dest)
  ```

  **C implementation:** [ivec4.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-133)

  Source: [ivec4.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-98) · [LMX adapter: math.lm2:11441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11441) · [ivec4.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-133)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2a9ae7217f3ea68f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec4_addsubs`](../../docs/core_catalog/bindings/math.lm2#L15608)

  **Call shape [`glmc_ivec4_addsubs`](../../docs/core_catalog/bindings/math.lm2#L15608):**

  ```lm2
  math.linear\cglm\glmc_ivec4_addsubs(input_a input_s input_dest)
  ```

  **C implementation:** [ivec4.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-139)

  Source: [ivec4.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-102) · [LMX adapter: math.lm2:15593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15593) · [ivec4.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-139)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_614f9db691f15b12).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L15580)

  **Call shape [`glmc_ivec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L15580):**

  ```lm2
  math.linear\cglm\glmc_ivec4_clamp(input_v input_minVal input_maxVal)
  ```

  **C implementation:** [ivec4.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-193)

  Source: [ivec4.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-138) · [LMX adapter: math.lm2:15573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15573) · [ivec4.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-193)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_eb127e570c3cdf3e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec4_copy`](../../docs/core_catalog/bindings/math.lm2#L11674)

  **Call shape [`glmc_ivec4_copy`](../../docs/core_catalog/bindings/math.lm2#L11674):**

  ```lm2
  math.linear\cglm\glmc_ivec4_copy(input_a input_dest)
  ```

  **C implementation:** [ivec4.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-19)

  Source: [ivec4.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-22) · [LMX adapter: math.lm2:11669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11669) · [ivec4.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4c90df8eb8f464b1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec4_distance`](../../docs/core_catalog/bindings/math.lm2#L11691)

  **Call shape [`glmc_ivec4_distance`](../../docs/core_catalog/bindings/math.lm2#L11691):**

  ```lm2
  math.linear\cglm\glmc_ivec4_distance(input_a input_b)
  ```

  **C implementation:** [ivec4.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-175)

  Source: [ivec4.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-126) · [LMX adapter: math.lm2:11685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11685) · [ivec4.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-175)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4522a13add486dbb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L11709)

  **Call shape [`glmc_ivec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L11709):**

  ```lm2
  math.linear\cglm\glmc_ivec4_distance2(input_a input_b)
  ```

  **C implementation:** [ivec4.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-169)

  Source: [ivec4.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-122) · [LMX adapter: math.lm2:11703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11703) · [ivec4.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-169)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fad8944a682d792d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L11468)

  **Call shape [`glmc_ivec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L11468):**

  ```lm2
  math.linear\cglm\glmc_ivec4_maxadd(input_a input_b input_dest)
  ```

  **C implementation:** [ivec4.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-109)

  Source: [ivec4.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-82) · [LMX adapter: math.lm2:11441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11441) · [ivec4.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-109)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a6e1dd664e13fcd0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L11475)

  **Call shape [`glmc_ivec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L11475):**

  ```lm2
  math.linear\cglm\glmc_ivec4_maxsub(input_a input_b input_dest)
  ```

  **C implementation:** [ivec4.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-157)

  Source: [ivec4.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-114) · [LMX adapter: math.lm2:11441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11441) · [ivec4.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-157)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f7817c3c703aa7ef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L11482)

  **Call shape [`glmc_ivec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L11482):**

  ```lm2
  math.linear\cglm\glmc_ivec4_maxv(input_a input_b input_dest)
  ```

  **C implementation:** [ivec4.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-181)

  Source: [ivec4.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-130) · [LMX adapter: math.lm2:11441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11441) · [ivec4.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-181)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c49201ae03a05c30).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L11489)

  **Call shape [`glmc_ivec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L11489):**

  ```lm2
  math.linear\cglm\glmc_ivec4_minadd(input_a input_b input_dest)
  ```

  **C implementation:** [ivec4.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-115)

  Source: [ivec4.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-86) · [LMX adapter: math.lm2:11441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11441) · [ivec4.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-115)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_418497449a5a38d2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L11496)

  **Call shape [`glmc_ivec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L11496):**

  ```lm2
  math.linear\cglm\glmc_ivec4_minsub(input_a input_b input_dest)
  ```

  **C implementation:** [ivec4.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-163)

  Source: [ivec4.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-118) · [LMX adapter: math.lm2:11441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11441) · [ivec4.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-163)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_864f2d962c6beb8d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec4_minv`](../../docs/core_catalog/bindings/math.lm2#L11503)

  **Call shape [`glmc_ivec4_minv`](../../docs/core_catalog/bindings/math.lm2#L11503):**

  ```lm2
  math.linear\cglm\glmc_ivec4_minv(input_a input_b input_dest)
  ```

  **C implementation:** [ivec4.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-187)

  Source: [ivec4.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-134) · [LMX adapter: math.lm2:11441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11441) · [ivec4.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-187)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3565a6ad25ad59ff).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec4_mul`](../../docs/core_catalog/bindings/math.lm2#L11510)

  **Call shape [`glmc_ivec4_mul`](../../docs/core_catalog/bindings/math.lm2#L11510):**

  ```lm2
  math.linear\cglm\glmc_ivec4_mul(input_a input_b input_dest)
  ```

  **C implementation:** [ivec4.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-61)

  Source: [ivec4.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-50) · [LMX adapter: math.lm2:11441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11441) · [ivec4.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-61)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4cade4ea3c759903).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L11517)

  **Call shape [`glmc_ivec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L11517):**

  ```lm2
  math.linear\cglm\glmc_ivec4_muladd(input_a input_b input_dest)
  ```

  **C implementation:** [ivec4.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-97)

  Source: [ivec4.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-74) · [LMX adapter: math.lm2:11441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11441) · [ivec4.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-97)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_88dbfe435a6f20b4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L15615)

  **Call shape [`glmc_ivec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L15615):**

  ```lm2
  math.linear\cglm\glmc_ivec4_muladds(input_a input_s input_dest)
  ```

  **C implementation:** [ivec4.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-103)

  Source: [ivec4.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-78) · [LMX adapter: math.lm2:15593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15593) · [ivec4.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-103)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_87cfb58129fc5239).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L11524)

  **Call shape [`glmc_ivec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L11524):**

  ```lm2
  math.linear\cglm\glmc_ivec4_mulsub(input_a input_b input_dest)
  ```

  **C implementation:** [ivec4.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-145)

  Source: [ivec4.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-106) · [LMX adapter: math.lm2:11441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11441) · [ivec4.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-145)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b4936d8c663a8328).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L15622)

  **Call shape [`glmc_ivec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L15622):**

  ```lm2
  math.linear\cglm\glmc_ivec4_mulsubs(input_a input_s input_dest)
  ```

  **C implementation:** [ivec4.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-151)

  Source: [ivec4.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-110) · [LMX adapter: math.lm2:15593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15593) · [ivec4.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-151)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3e8a5cdbbd0d1469).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec4_one`](../../docs/core_catalog/bindings/math.lm2#L11741)

  **Call shape [`glmc_ivec4_one`](../../docs/core_catalog/bindings/math.lm2#L11741):**

  ```lm2
  math.linear\cglm\glmc_ivec4_one(input_v)
  ```

  <a id="worked-capi_a16091969862dda3"></a>
  **LMX example · `glmc_ivec4_one`**

  Count calls to `glmc_ivec4_one` while processing the next item.

  ```lm2
  if: hasItem
      math.linear\cglm\glmc_ivec4_one(v)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **C implementation:** [ivec4.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-31)

  Source: [ivec4.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-30) · [LMX adapter: math.lm2:11737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11737) · [ivec4.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a16091969862dda3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec4_scale`](../../docs/core_catalog/bindings/math.lm2#L15703)

  **Call shape [`glmc_ivec4_scale`](../../docs/core_catalog/bindings/math.lm2#L15703):**

  ```lm2
  math.linear\cglm\glmc_ivec4_scale(input_v input_s input_dest)
  ```

  **C implementation:** [ivec4.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-67)

  Source: [ivec4.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-54) · [LMX adapter: math.lm2:15688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15688) · [ivec4.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-67)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d813951daf31790a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec4_sub`](../../docs/core_catalog/bindings/math.lm2#L11531)

  **Call shape [`glmc_ivec4_sub`](../../docs/core_catalog/bindings/math.lm2#L11531):**

  ```lm2
  math.linear\cglm\glmc_ivec4_sub(input_a input_b input_dest)
  ```

  **C implementation:** [ivec4.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-49)

  Source: [ivec4.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-42) · [LMX adapter: math.lm2:11441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11441) · [ivec4.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_81348f32155f6576).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L11538)

  **Call shape [`glmc_ivec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L11538):**

  ```lm2
  math.linear\cglm\glmc_ivec4_subadd(input_a input_b input_dest)
  ```

  **C implementation:** [ivec4.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-85)

  Source: [ivec4.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-66) · [LMX adapter: math.lm2:11441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11441) · [ivec4.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-85)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f9d3640db81003a9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec4_subadds`](../../docs/core_catalog/bindings/math.lm2#L15629)

  **Call shape [`glmc_ivec4_subadds`](../../docs/core_catalog/bindings/math.lm2#L15629):**

  ```lm2
  math.linear\cglm\glmc_ivec4_subadds(input_a input_s input_dest)
  ```

  **C implementation:** [ivec4.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-91)

  Source: [ivec4.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-70) · [LMX adapter: math.lm2:15593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15593) · [ivec4.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-91)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0a4e60a0e34b8751).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec4_subs`](../../docs/core_catalog/bindings/math.lm2#L15710)

  **Call shape [`glmc_ivec4_subs`](../../docs/core_catalog/bindings/math.lm2#L15710):**

  ```lm2
  math.linear\cglm\glmc_ivec4_subs(input_v input_s input_dest)
  ```

  **C implementation:** [ivec4.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-55)

  Source: [ivec4.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-46) · [LMX adapter: math.lm2:15688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15688) · [ivec4.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-55)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b640f0726a4b9a1d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L11545)

  **Call shape [`glmc_ivec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L11545):**

  ```lm2
  math.linear\cglm\glmc_ivec4_subsub(input_a input_b input_dest)
  ```

  **C implementation:** [ivec4.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-121)

  Source: [ivec4.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-90) · [LMX adapter: math.lm2:11441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11441) · [ivec4.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-121)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a75214a68e984407).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec4_subsubs`](../../docs/core_catalog/bindings/math.lm2#L15636)

  **Call shape [`glmc_ivec4_subsubs`](../../docs/core_catalog/bindings/math.lm2#L15636):**

  ```lm2
  math.linear\cglm\glmc_ivec4_subsubs(input_a input_s input_dest)
  ```

  **C implementation:** [ivec4.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-127)

  Source: [ivec4.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-94) · [LMX adapter: math.lm2:15593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15593) · [ivec4.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-127)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_344bf07e22e40624).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_ivec4_zero`](../../docs/core_catalog/bindings/math.lm2#L11746)

  **Call shape [`glmc_ivec4_zero`](../../docs/core_catalog/bindings/math.lm2#L11746):**

  ```lm2
  math.linear\cglm\glmc_ivec4_zero(input_v)
  ```

  **C implementation:** [ivec4.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-25)

  Source: [ivec4.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-26) · [LMX adapter: math.lm2:11737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11737) · [ivec4.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-25)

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

- [`math.linear\glmc_perlin_vec2`](../../docs/core_catalog/bindings/math.lm2#L25332)

  **Call shape [`glmc_perlin_vec2`](../../docs/core_catalog/bindings/math.lm2#L25332):**

  ```lm2
  math.linear\cglm\glmc_perlin_vec2(input_point)
  ```

  **C implementation:** [noise.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fnoise.c&lang=en#line-25)

  Source: [noise.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fnoise.h&lang=en#line-26) · [LMX adapter: math.lm2:25327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25327) · [noise.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fnoise.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f81ffb214847ae2b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2`](../../docs/core_catalog/bindings/math.lm2#L14503)

  **Call shape [`glmc_vec2`](../../docs/core_catalog/bindings/math.lm2#L14503):**

  ```lm2
  math.linear\cglm\glmc_vec2(input_v input_dest)
  ```

  **C implementation:** [vec2.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-13)

  Source: [vec2.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-18) · [LMX adapter: math.lm2:14497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14497) · [vec2.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0c34cc367c21567f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_abs`](../../docs/core_catalog/bindings/math.lm2#L25348)

  **Call shape [`glmc_vec2_abs`](../../docs/core_catalog/bindings/math.lm2#L25348):**

  ```lm2
  math.linear\cglm\glmc_vec2_abs(input_v input_dest)
  ```

  **C implementation:** [vec2.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-272)

  Source: [vec2.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-190) · [LMX adapter: math.lm2:25343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25343) · [vec2.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-272)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2a05319e13d68044).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_add`](../../docs/core_catalog/bindings/math.lm2#L24894)

  **Call shape [`glmc_vec2_add`](../../docs/core_catalog/bindings/math.lm2#L24894):**

  ```lm2
  math.linear\cglm\glmc_vec2_add(input_a input_b input_dest)
  ```

  **C implementation:** [vec2.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-79)

  Source: [vec2.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-62) · [LMX adapter: math.lm2:24888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24888) · [vec2.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-79)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2fd38ae187f5663e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L24901)

  **Call shape [`glmc_vec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L24901):**

  ```lm2
  math.linear\cglm\glmc_vec2_addadd(input_a input_b input_dest)
  ```

  **C implementation:** [vec2.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-133)

  Source: [vec2.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-98) · [LMX adapter: math.lm2:24888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24888) · [vec2.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-133)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a5e92c438a92e0d4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_adds`](../../docs/core_catalog/bindings/math.lm2#L20162)

  **Call shape [`glmc_vec2_adds`](../../docs/core_catalog/bindings/math.lm2#L20162):**

  ```lm2
  math.linear\cglm\glmc_vec2_adds(input_v input_s input_dest)
  ```

  **C implementation:** [vec2.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-85)

  Source: [vec2.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-66) · [LMX adapter: math.lm2:20154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20154) · [vec2.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-85)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_74bbd3a26d4a44a1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L24908)

  **Call shape [`glmc_vec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L24908):**

  ```lm2
  math.linear\cglm\glmc_vec2_addsub(input_a input_b input_dest)
  ```

  **C implementation:** [vec2.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-175)

  Source: [vec2.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-126) · [LMX adapter: math.lm2:24888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24888) · [vec2.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-175)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3913b4c3806e8efa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_center`](../../docs/core_catalog/bindings/math.lm2#L24915)

  **Call shape [`glmc_vec2_center`](../../docs/core_catalog/bindings/math.lm2#L24915):**

  ```lm2
  math.linear\cglm\glmc_vec2_center(input_a input_b input_dest)
  ```

  **C implementation:** [vec2.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-236)

  Source: [vec2.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-166) · [LMX adapter: math.lm2:24888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24888) · [vec2.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-236)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e211504239fccafd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L20066)

  **Call shape [`glmc_vec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L20066):**

  ```lm2
  math.linear\cglm\glmc_vec2_clamp(input_v input_minval input_maxval)
  ```

  **C implementation:** [vec2.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-266)

  Source: [vec2.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-186) · [LMX adapter: math.lm2:20059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20059) · [vec2.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-266)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2f7cd18e464e63f4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_complex_conjugate`](../../docs/core_catalog/bindings/math.lm2#L25181)

  **Call shape [`glmc_vec2_complex_conjugate`](../../docs/core_catalog/bindings/math.lm2#L25181):**

  ```lm2
  math.linear\cglm\glmc_vec2_complex_conjugate(input_a input_dest)
  ```

  **C implementation:** [vec2.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-338)

  Source: [vec2.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-234) · [LMX adapter: math.lm2:25176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25176) · [vec2.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-338)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1a225652db4f68d2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_complex_div`](../../docs/core_catalog/bindings/math.lm2#L24922)

  **Call shape [`glmc_vec2_complex_div`](../../docs/core_catalog/bindings/math.lm2#L24922):**

  ```lm2
  math.linear\cglm\glmc_vec2_complex_div(input_a input_b input_dest)
  ```

  **C implementation:** [vec2.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-332)

  Source: [vec2.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-230) · [LMX adapter: math.lm2:24888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24888) · [vec2.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-332)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4518f75d83fb3edf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_complex_mul`](../../docs/core_catalog/bindings/math.lm2#L24929)

  **Call shape [`glmc_vec2_complex_mul`](../../docs/core_catalog/bindings/math.lm2#L24929):**

  ```lm2
  math.linear\cglm\glmc_vec2_complex_mul(input_a input_b input_dest)
  ```

  **C implementation:** [vec2.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-326)

  Source: [vec2.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-226) · [LMX adapter: math.lm2:24888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24888) · [vec2.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-326)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2852f235d3b70fd6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_copy`](../../docs/core_catalog/bindings/math.lm2#L25187)

  **Call shape [`glmc_vec2_copy`](../../docs/core_catalog/bindings/math.lm2#L25187):**

  ```lm2
  math.linear\cglm\glmc_vec2_copy(input_a input_dest)
  ```

  **C implementation:** [vec2.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-37)

  Source: [vec2.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-34) · [LMX adapter: math.lm2:25176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25176) · [vec2.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fc16b3e07fc39a9b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_cross`](../../docs/core_catalog/bindings/math.lm2#L25229)

  **Call shape [`glmc_vec2_cross`](../../docs/core_catalog/bindings/math.lm2#L25229):**

  ```lm2
  math.linear\cglm\glmc_vec2_cross(input_a input_b)
  ```

  **C implementation:** [vec2.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-61)

  Source: [vec2.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-50) · [LMX adapter: math.lm2:25223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25223) · [vec2.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-61)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_121f0363d438f6f3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cross product](https://en.wikipedia.org/wiki/Cross_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_distance`](../../docs/core_catalog/bindings/math.lm2#L25235)

  **Call shape [`glmc_vec2_distance`](../../docs/core_catalog/bindings/math.lm2#L25235):**

  ```lm2
  math.linear\cglm\glmc_vec2_distance(input_a input_b)
  ```

  **C implementation:** [vec2.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-248)

  Source: [vec2.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-174) · [LMX adapter: math.lm2:25223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25223) · [vec2.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-248)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6882403304de91a8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L25241)

  **Call shape [`glmc_vec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L25241):**

  ```lm2
  math.linear\cglm\glmc_vec2_distance2(input_a input_b)
  ```

  **C implementation:** [vec2.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-242)

  Source: [vec2.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-170) · [LMX adapter: math.lm2:25223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25223) · [vec2.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-242)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_759c65595ad584f8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_div`](../../docs/core_catalog/bindings/math.lm2#L24936)

  **Call shape [`glmc_vec2_div`](../../docs/core_catalog/bindings/math.lm2#L24936):**

  ```lm2
  math.linear\cglm\glmc_vec2_div(input_a input_b input_dest)
  ```

  **C implementation:** [vec2.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-121)

  Source: [vec2.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-90) · [LMX adapter: math.lm2:24888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24888) · [vec2.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-121)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3c36fcda683ce77f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_divs`](../../docs/core_catalog/bindings/math.lm2#L20169)

  **Call shape [`glmc_vec2_divs`](../../docs/core_catalog/bindings/math.lm2#L20169):**

  ```lm2
  math.linear\cglm\glmc_vec2_divs(input_v input_s input_dest)
  ```

  **C implementation:** [vec2.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-127)

  Source: [vec2.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-94) · [LMX adapter: math.lm2:20154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20154) · [vec2.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-127)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_97b8af3e6854c6c1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_dot`](../../docs/core_catalog/bindings/math.lm2#L25247)

  **Call shape [`glmc_vec2_dot`](../../docs/core_catalog/bindings/math.lm2#L25247):**

  ```lm2
  math.linear\cglm\glmc_vec2_dot(input_a input_b)
  ```

  **C implementation:** [vec2.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-55)

  Source: [vec2.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-46) · [LMX adapter: math.lm2:25223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25223) · [vec2.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-55)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4a3acce88a41dbd1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Dot product](https://en.wikipedia.org/wiki/Dot_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_eq`](../../docs/core_catalog/bindings/math.lm2#L20037)

  **Call shape [`glmc_vec2_eq`](../../docs/core_catalog/bindings/math.lm2#L20037):**

  ```lm2
  math.linear\cglm\glmc_vec2_eq(input_v input_val)
  ```

  <a id="worked-capi_7e47bcd0f6d7fcf0"></a>
  **LMX example · `glmc_vec2_eq`**

  Record the answer from `glmc_vec2_eq` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := math.linear\cglm\glmc_vec2_eq(v val)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [vec2.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-25)

  Source: [vec2.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-26) · [LMX adapter: math.lm2:20030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20030) · [vec2.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7e47bcd0f6d7fcf0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L25289)

  **Call shape [`glmc_vec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L25289):**

  ```lm2
  math.linear\cglm\glmc_vec2_eqv(input_a input_b)
  ```

  **C implementation:** [vec2.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-31)

  Source: [vec2.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-30) · [LMX adapter: math.lm2:25283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25283) · [vec2.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8d2c5dedc608d6b0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_fill`](../../docs/core_catalog/bindings/math.lm2#L20047)

  **Call shape [`glmc_vec2_fill`](../../docs/core_catalog/bindings/math.lm2#L20047):**

  ```lm2
  math.linear\cglm\glmc_vec2_fill(input_v input_val)
  ```

  **C implementation:** [vec2.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-19)

  Source: [vec2.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-22) · [LMX adapter: math.lm2:20041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20041) · [vec2.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f8b21a25ccfacd10).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_floor`](../../docs/core_catalog/bindings/math.lm2#L25354)

  **Call shape [`glmc_vec2_floor`](../../docs/core_catalog/bindings/math.lm2#L25354):**

  ```lm2
  math.linear\cglm\glmc_vec2_floor(input_v input_dest)
  ```

  **C implementation:** [vec2.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-284)

  Source: [vec2.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-198) · [LMX adapter: math.lm2:25343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25343) · [vec2.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-284)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_02490a3f4aaa6185).

  **Further reading:** [DevDocs: floor (related C operation)](https://devdocs.io/c/numeric/math/floor) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_fract`](../../docs/core_catalog/bindings/math.lm2#L25360)

  **Call shape [`glmc_vec2_fract`](../../docs/core_catalog/bindings/math.lm2#L25360):**

  ```lm2
  math.linear\cglm\glmc_vec2_fract(input_v input_dest)
  ```

  **C implementation:** [vec2.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-278)

  Source: [vec2.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-194) · [LMX adapter: math.lm2:25343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25343) · [vec2.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-278)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9cf4a89d71ad2b1b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_lerp`](../../docs/core_catalog/bindings/math.lm2#L20303)

  **Call shape [`glmc_vec2_lerp`](../../docs/core_catalog/bindings/math.lm2#L20303):**

  ```lm2
  math.linear\cglm\glmc_vec2_lerp(input_from input_to input_t input_dest)
  ```

  **C implementation:** [vec2.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-320)

  Source: [vec2.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-210) · [LMX adapter: math.lm2:20294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20294) · [vec2.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-320)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_79c08a76d785325a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_make`](../../docs/core_catalog/bindings/math.lm2#L13549)

  **Call shape [`glmc_vec2_make`](../../docs/core_catalog/bindings/math.lm2#L13549):**

  ```lm2
  math.linear\cglm\glmc_vec2_make(input_src input_dest)
  ```

  **C implementation:** [vec2.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-344)

  Source: [vec2.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-238) · [LMX adapter: math.lm2:13543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13543) · [vec2.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-344)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4e00c95d7519d9de).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L24943)

  **Call shape [`glmc_vec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L24943):**

  ```lm2
  math.linear\cglm\glmc_vec2_maxadd(input_a input_b input_dest)
  ```

  **C implementation:** [vec2.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-157)

  Source: [vec2.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-114) · [LMX adapter: math.lm2:24888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24888) · [vec2.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-157)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_177a3b6e1ec05b6d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L24950)

  **Call shape [`glmc_vec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L24950):**

  ```lm2
  math.linear\cglm\glmc_vec2_maxsub(input_a input_b input_dest)
  ```

  **C implementation:** [vec2.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-193)

  Source: [vec2.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-138) · [LMX adapter: math.lm2:24888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24888) · [vec2.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-193)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3103f2df07b1c82a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L24957)

  **Call shape [`glmc_vec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L24957):**

  ```lm2
  math.linear\cglm\glmc_vec2_maxv(input_a input_b input_dest)
  ```

  **C implementation:** [vec2.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-254)

  Source: [vec2.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-178) · [LMX adapter: math.lm2:24888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24888) · [vec2.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-254)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dcad1a3e98cce583).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L24964)

  **Call shape [`glmc_vec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L24964):**

  ```lm2
  math.linear\cglm\glmc_vec2_minadd(input_a input_b input_dest)
  ```

  **C implementation:** [vec2.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-163)

  Source: [vec2.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-118) · [LMX adapter: math.lm2:24888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24888) · [vec2.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-163)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_13246bbd7b6fcaae).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L24971)

  **Call shape [`glmc_vec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L24971):**

  ```lm2
  math.linear\cglm\glmc_vec2_minsub(input_a input_b input_dest)
  ```

  **C implementation:** [vec2.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-199)

  Source: [vec2.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-142) · [LMX adapter: math.lm2:24888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24888) · [vec2.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-199)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f131d32f6c00ef39).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_minv`](../../docs/core_catalog/bindings/math.lm2#L24978)

  **Call shape [`glmc_vec2_minv`](../../docs/core_catalog/bindings/math.lm2#L24978):**

  ```lm2
  math.linear\cglm\glmc_vec2_minv(input_a input_b input_dest)
  ```

  **C implementation:** [vec2.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-260)

  Source: [vec2.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-182) · [LMX adapter: math.lm2:24888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24888) · [vec2.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-260)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8a4a4987e816e0e6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_mods`](../../docs/core_catalog/bindings/math.lm2#L20176)

  **Call shape [`glmc_vec2_mods`](../../docs/core_catalog/bindings/math.lm2#L20176):**

  ```lm2
  math.linear\cglm\glmc_vec2_mods(input_v input_s input_dest)
  ```

  **C implementation:** [vec2.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-290)

  Source: [vec2.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-202) · [LMX adapter: math.lm2:20154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20154) · [vec2.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-290)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8d8644d7ef1471dc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_mul`](../../docs/core_catalog/bindings/math.lm2#L24985)

  **Call shape [`glmc_vec2_mul`](../../docs/core_catalog/bindings/math.lm2#L24985):**

  ```lm2
  math.linear\cglm\glmc_vec2_mul(input_a input_b input_dest)
  ```

  **C implementation:** [vec2.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-103)

  Source: [vec2.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-78) · [LMX adapter: math.lm2:24888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24888) · [vec2.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-103)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_45dc4ffd4678f7dc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L24992)

  **Call shape [`glmc_vec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L24992):**

  ```lm2
  math.linear\cglm\glmc_vec2_muladd(input_a input_b input_dest)
  ```

  **C implementation:** [vec2.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-145)

  Source: [vec2.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-106) · [LMX adapter: math.lm2:24888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24888) · [vec2.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-145)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e58b9179cc872d1b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L20087)

  **Call shape [`glmc_vec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L20087):**

  ```lm2
  math.linear\cglm\glmc_vec2_muladds(input_a input_s input_dest)
  ```

  **C implementation:** [vec2.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-151)

  Source: [vec2.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-110) · [LMX adapter: math.lm2:20079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20079) · [vec2.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-151)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_285e016cadf3f276).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L24999)

  **Call shape [`glmc_vec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L24999):**

  ```lm2
  math.linear\cglm\glmc_vec2_mulsub(input_a input_b input_dest)
  ```

  **C implementation:** [vec2.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-181)

  Source: [vec2.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-130) · [LMX adapter: math.lm2:24888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24888) · [vec2.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-181)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4292f767c8ad20c0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L20094)

  **Call shape [`glmc_vec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L20094):**

  ```lm2
  math.linear\cglm\glmc_vec2_mulsubs(input_a input_s input_dest)
  ```

  **C implementation:** [vec2.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-187)

  Source: [vec2.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-134) · [LMX adapter: math.lm2:20079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20079) · [vec2.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-187)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5d9fb0cb38fab667).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_negate`](../../docs/core_catalog/bindings/math.lm2#L25508)

  **Call shape [`glmc_vec2_negate`](../../docs/core_catalog/bindings/math.lm2#L25508):**

  ```lm2
  math.linear\cglm\glmc_vec2_negate(input_v)
  ```

  **C implementation:** [vec2.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-212)

  Source: [vec2.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-150) · [LMX adapter: math.lm2:25504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25504) · [vec2.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-212)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3e07caee11c52755).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_negate_to`](../../docs/core_catalog/bindings/math.lm2#L25366)

  **Call shape [`glmc_vec2_negate_to`](../../docs/core_catalog/bindings/math.lm2#L25366):**

  ```lm2
  math.linear\cglm\glmc_vec2_negate_to(input_v input_dest)
  ```

  **C implementation:** [vec2.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-206)

  Source: [vec2.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-146) · [LMX adapter: math.lm2:25343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25343) · [vec2.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-206)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e7ff280480b619ec).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L25476)

  **Call shape [`glmc_vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L25476):**

  ```lm2
  math.linear\cglm\glmc_vec2_norm(input_v)
  ```

  **C implementation:** [vec2.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-73)

  Source: [vec2.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-58) · [LMX adapter: math.lm2:25471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25471) · [vec2.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-73)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bf04c6fccce28728).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_norm2`](../../docs/core_catalog/bindings/math.lm2#L25481)

  **Call shape [`glmc_vec2_norm2`](../../docs/core_catalog/bindings/math.lm2#L25481):**

  ```lm2
  math.linear\cglm\glmc_vec2_norm2(input_v)
  ```

  **C implementation:** [vec2.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-67)

  Source: [vec2.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-54) · [LMX adapter: math.lm2:25471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25471) · [vec2.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-67)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5a6a39aea6a47222).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_normalize`](../../docs/core_catalog/bindings/math.lm2#L25513)

  **Call shape [`glmc_vec2_normalize`](../../docs/core_catalog/bindings/math.lm2#L25513):**

  ```lm2
  math.linear\cglm\glmc_vec2_normalize(input_v)
  ```

  **C implementation:** [vec2.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-218)

  Source: [vec2.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-154) · [LMX adapter: math.lm2:25504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25504) · [vec2.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-218)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6896f2647298d69e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L25372)

  **Call shape [`glmc_vec2_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L25372):**

  ```lm2
  math.linear\cglm\glmc_vec2_normalize_to(input_v input_dest)
  ```

  **C implementation:** [vec2.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-224)

  Source: [vec2.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-158) · [LMX adapter: math.lm2:25343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25343) · [vec2.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-224)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_465f3aab8b91a80a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_one`](../../docs/core_catalog/bindings/math.lm2#L25518)

  **Call shape [`glmc_vec2_one`](../../docs/core_catalog/bindings/math.lm2#L25518):**

  ```lm2
  math.linear\cglm\glmc_vec2_one(input_v)
  ```

  **C implementation:** [vec2.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-49)

  Source: [vec2.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-42) · [LMX adapter: math.lm2:25504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25504) · [vec2.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fbe942fb33385d46).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_reflect`](../../docs/core_catalog/bindings/math.lm2#L25431)

  **Call shape [`glmc_vec2_reflect`](../../docs/core_catalog/bindings/math.lm2#L25431):**

  ```lm2
  math.linear\cglm\glmc_vec2_reflect(input_v input_n input_dest)
  ```

  **C implementation:** [vec2.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-350)

  Source: [vec2.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-242) · [LMX adapter: math.lm2:25425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25425) · [vec2.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-350)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c1f4c9bc1889cd59).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_refract`](../../docs/core_catalog/bindings/math.lm2#L20342)

  **Call shape [`glmc_vec2_refract`](../../docs/core_catalog/bindings/math.lm2#L20342):**

  ```lm2
  math.linear\cglm\glmc_vec2_refract(input_v input_n input_eta input_dest)
  ```

  **C implementation:** [vec2.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-356)

  Source: [vec2.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-246) · [LMX adapter: math.lm2:20332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20332) · [vec2.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-356)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_41fc7240a42f49c9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_rotate`](../../docs/core_catalog/bindings/math.lm2#L20142)

  **Call shape [`glmc_vec2_rotate`](../../docs/core_catalog/bindings/math.lm2#L20142):**

  ```lm2
  math.linear\cglm\glmc_vec2_rotate(input_v input_angle input_dest)
  ```

  **C implementation:** [vec2.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-230)

  Source: [vec2.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-162) · [LMX adapter: math.lm2:20134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20134) · [vec2.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-230)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2527410e40a329fd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L20183)

  **Call shape [`glmc_vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L20183):**

  ```lm2
  math.linear\cglm\glmc_vec2_scale(input_v input_s input_dest)
  ```

  **C implementation:** [vec2.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-109)

  Source: [vec2.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-82) · [LMX adapter: math.lm2:20154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20154) · [vec2.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-109)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a9f22638e04e7272).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_scale_as`](../../docs/core_catalog/bindings/math.lm2#L20190)

  **Call shape [`glmc_vec2_scale_as`](../../docs/core_catalog/bindings/math.lm2#L20190):**

  ```lm2
  math.linear\cglm\glmc_vec2_scale_as(input_v input_s input_dest)
  ```

  **C implementation:** [vec2.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-115)

  Source: [vec2.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-86) · [LMX adapter: math.lm2:20154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20154) · [vec2.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-115)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bcdc3f07846052a6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_step`](../../docs/core_catalog/bindings/math.lm2#L25315)

  **Call shape [`glmc_vec2_step`](../../docs/core_catalog/bindings/math.lm2#L25315):**

  ```lm2
  math.linear\cglm\glmc_vec2_step(input_edge input_x input_dest)
  ```

  **C implementation:** [vec2.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-296)

  Source: [vec2.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-214) · [LMX adapter: math.lm2:25309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25309) · [vec2.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-296)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_28b6b0ccbd1b62b8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_stepr`](../../docs/core_catalog/bindings/math.lm2#L20122)

  **Call shape [`glmc_vec2_stepr`](../../docs/core_catalog/bindings/math.lm2#L20122):**

  ```lm2
  math.linear\cglm\glmc_vec2_stepr(input_edge input_x input_dest)
  ```

  **C implementation:** [vec2.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-308)

  Source: [vec2.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-222) · [LMX adapter: math.lm2:20114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20114) · [vec2.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-308)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_52753903f860bfbf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_steps`](../../docs/core_catalog/bindings/math.lm2#L14522)

  **Call shape [`glmc_vec2_steps`](../../docs/core_catalog/bindings/math.lm2#L14522):**

  ```lm2
  math.linear\cglm\glmc_vec2_steps(input_edge input_x input_dest)
  ```

  **C implementation:** [vec2.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-302)

  Source: [vec2.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-218) · [LMX adapter: math.lm2:14515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14515) · [vec2.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-302)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_da6384c760edf75e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L25006)

  **Call shape [`glmc_vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L25006):**

  ```lm2
  math.linear\cglm\glmc_vec2_sub(input_a input_b input_dest)
  ```

  **C implementation:** [vec2.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-91)

  Source: [vec2.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-70) · [LMX adapter: math.lm2:24888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24888) · [vec2.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-91)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e9fcfda3e5ce8299).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L25013)

  **Call shape [`glmc_vec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L25013):**

  ```lm2
  math.linear\cglm\glmc_vec2_subadd(input_a input_b input_dest)
  ```

  **C implementation:** [vec2.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-139)

  Source: [vec2.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-102) · [LMX adapter: math.lm2:24888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24888) · [vec2.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-139)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5548eb5a1184f7d7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_subs`](../../docs/core_catalog/bindings/math.lm2#L20197)

  **Call shape [`glmc_vec2_subs`](../../docs/core_catalog/bindings/math.lm2#L20197):**

  ```lm2
  math.linear\cglm\glmc_vec2_subs(input_v input_s input_dest)
  ```

  **C implementation:** [vec2.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-97)

  Source: [vec2.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-74) · [LMX adapter: math.lm2:20154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20154) · [vec2.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-97)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6f026e57d76d087d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L25020)

  **Call shape [`glmc_vec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L25020):**

  ```lm2
  math.linear\cglm\glmc_vec2_subsub(input_a input_b input_dest)
  ```

  **C implementation:** [vec2.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-169)

  Source: [vec2.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-122) · [LMX adapter: math.lm2:24888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24888) · [vec2.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-169)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4a32e44ac1a8c59f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_swap`](../../docs/core_catalog/bindings/math.lm2#L25298)

  **Call shape [`glmc_vec2_swap`](../../docs/core_catalog/bindings/math.lm2#L25298):**

  ```lm2
  math.linear\cglm\glmc_vec2_swap(input_a input_b)
  ```

  **C implementation:** [vec2.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-362)

  Source: [vec2.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-250) · [LMX adapter: math.lm2:25293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25293) · [vec2.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-362)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e2d3be265221bb1f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_swizzle`](../../docs/core_catalog/bindings/math.lm2#L20258)

  **Call shape [`glmc_vec2_swizzle`](../../docs/core_catalog/bindings/math.lm2#L20258):**

  ```lm2
  math.linear\cglm\glmc_vec2_swizzle(input_v input_mask input_dest)
  ```

  **C implementation:** [vec2.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-314)

  Source: [vec2.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-206) · [LMX adapter: math.lm2:20250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20250) · [vec2.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-314)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8fefd0d0a0efe700).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec2_zero`](../../docs/core_catalog/bindings/math.lm2#L25523)

  **Call shape [`glmc_vec2_zero`](../../docs/core_catalog/bindings/math.lm2#L25523):**

  ```lm2
  math.linear\cglm\glmc_vec2_zero(input_v)
  ```

  **C implementation:** [vec2.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-43)

  Source: [vec2.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-38) · [LMX adapter: math.lm2:25504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25504) · [vec2.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-43)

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

- [`math.linear\glmc_perlin_vec3`](../../docs/core_catalog/bindings/math.lm2#L26620)

  **Call shape [`glmc_perlin_vec3`](../../docs/core_catalog/bindings/math.lm2#L26620):**

  ```lm2
  math.linear\cglm\glmc_perlin_vec3(input_point)
  ```

  **C implementation:** [noise.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fnoise.c&lang=en#line-19)

  Source: [noise.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fnoise.h&lang=en#line-22) · [LMX adapter: math.lm2:26615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26615) · [noise.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fnoise.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6642a6691b4c2a2d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec3`](../../docs/core_catalog/bindings/math.lm2#L23470)

  DEPRECATED! use _copy, _ucopy versions

  **Call shape [`glmc_vec3`](../../docs/core_catalog/bindings/math.lm2#L23470):**

  ```lm2
  math.linear\cglm\glmc_vec3(input_v4 input_dest)
  ```

  **C implementation:** [vec3.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-13)

  Source: [vec3.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-16) · [LMX adapter: math.lm2:23463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23463) · [vec3.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-26) · [LMX adapter: math.lm2:23463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23463)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ac327a0b915f1933).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:26 (cglm: glmc_vec3)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-26) · [LMX adapter: math.lm2:23463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23463)

- [`math.linear\glmc_vec3_abs`](../../docs/core_catalog/bindings/math.lm2#L26646)

  **Call shape [`glmc_vec3_abs`](../../docs/core_catalog/bindings/math.lm2#L26646):**

  ```lm2
  math.linear\cglm\glmc_vec3_abs(input_v input_dest)
  ```

  **C implementation:** [vec3.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-435)

  Source: [vec3.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-320) · [LMX adapter: math.lm2:26641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26641) · [vec3.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-435)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_65d1c8d20041d55f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:320 (cglm: glmc_vec3_abs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-320) · [LMX adapter: math.lm2:26641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26641)

- [`math.linear\glmc_vec3_add`](../../docs/core_catalog/bindings/math.lm2#L26107)

  **Call shape [`glmc_vec3_add`](../../docs/core_catalog/bindings/math.lm2#L26107):**

  ```lm2
  math.linear\cglm\glmc_vec3_add(input_a input_b input_dest)
  ```

  **C implementation:** [vec3.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-91)

  Source: [vec3.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-78) · [LMX adapter: math.lm2:26101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26101) · [vec3.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-91)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0d847aae4f1daf17).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:78 (cglm: glmc_vec3_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-78) · [LMX adapter: math.lm2:26101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26101)

- [`math.linear\glmc_vec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L26114)

  **Call shape [`glmc_vec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L26114):**

  ```lm2
  math.linear\cglm\glmc_vec3_addadd(input_a input_b input_dest)
  ```

  **C implementation:** [vec3.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-145)

  Source: [vec3.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-114) · [LMX adapter: math.lm2:26101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26101) · [vec3.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-145)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3ae07b7a47dc64ac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:114 (cglm: glmc_vec3_addadd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-114) · [LMX adapter: math.lm2:26101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26101)

- [`math.linear\glmc_vec3_adds`](../../docs/core_catalog/bindings/math.lm2#L21158)

  **Call shape [`glmc_vec3_adds`](../../docs/core_catalog/bindings/math.lm2#L21158):**

  ```lm2
  math.linear\cglm\glmc_vec3_adds(input_v input_s input_dest)
  ```

  **C implementation:** [vec3.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-97)

  Source: [vec3.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-82) · [LMX adapter: math.lm2:21150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21150) · [vec3.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-97)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3e63b18f88d71543).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:82 (cglm: glmc_vec3_adds)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-82) · [LMX adapter: math.lm2:21150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21150)

- [`math.linear\glmc_vec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L26121)

  **Call shape [`glmc_vec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L26121):**

  ```lm2
  math.linear\cglm\glmc_vec3_addsub(input_a input_b input_dest)
  ```

  **C implementation:** [vec3.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-187)

  Source: [vec3.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-142) · [LMX adapter: math.lm2:26101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26101) · [vec3.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-187)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_151bb76620a6e032).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:142 (cglm: glmc_vec3_addsub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-142) · [LMX adapter: math.lm2:26101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26101)

- [`math.linear\glmc_vec3_angle`](../../docs/core_catalog/bindings/math.lm2#L26445)

  **Call shape [`glmc_vec3_angle`](../../docs/core_catalog/bindings/math.lm2#L26445):**

  ```lm2
  math.linear\cglm\glmc_vec3_angle(input_a input_b)
  ```

  **C implementation:** [vec3.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-229)

  Source: [vec3.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-170) · [LMX adapter: math.lm2:26431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26431) · [vec3.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-229)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6749051c4c1c305f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:170 (cglm: glmc_vec3_angle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-170) · [LMX adapter: math.lm2:26431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26431)

- [`math.linear\glmc_vec3_broadcast`](../../docs/core_catalog/bindings/math.lm2#L14555)

  **Call shape [`glmc_vec3_broadcast`](../../docs/core_catalog/bindings/math.lm2#L14555):**

  ```lm2
  math.linear\cglm\glmc_vec3_broadcast(input_val input_d)
  ```

  **C implementation:** [vec3.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-357)

  Source: [vec3.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-268) · [LMX adapter: math.lm2:14549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14549) · [vec3.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-357)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1499a4d0efe2aac4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:268 (cglm: glmc_vec3_broadcast)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-268) · [LMX adapter: math.lm2:14549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14549)

- [`math.linear\glmc_vec3_center`](../../docs/core_catalog/bindings/math.lm2#L26128)

  **Call shape [`glmc_vec3_center`](../../docs/core_catalog/bindings/math.lm2#L26128):**

  ```lm2
  math.linear\cglm\glmc_vec3_center(input_a input_b input_dest)
  ```

  **C implementation:** [vec3.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-259)

  Source: [vec3.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-190) · [LMX adapter: math.lm2:26101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26101) · [vec3.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-259)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_10707de985e714e2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:190 (cglm: glmc_vec3_center)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-190) · [LMX adapter: math.lm2:26101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26101)

- [`math.linear\glmc_vec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L21055)

  **Call shape [`glmc_vec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L21055):**

  ```lm2
  math.linear\cglm\glmc_vec3_clamp(input_v input_minVal input_maxVal)
  ```

  **C implementation:** [vec3.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-289)

  Source: [vec3.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-210) · [LMX adapter: math.lm2:21048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21048) · [vec3.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-289)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_43c023c0de2f1eef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:210 (cglm: glmc_vec3_clamp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-210) · [LMX adapter: math.lm2:21048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21048)

- [`math.linear\glmc_vec3_copy`](../../docs/core_catalog/bindings/math.lm2#L26402)

  **Call shape [`glmc_vec3_copy`](../../docs/core_catalog/bindings/math.lm2#L26402):**

  ```lm2
  math.linear\cglm\glmc_vec3_copy(input_a input_dest)
  ```

  **C implementation:** [vec3.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-19)

  Source: [vec3.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-30) · [LMX adapter: math.lm2:26397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26397) · [vec3.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_096ede779d6b6e99).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:30 (cglm: glmc_vec3_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-30) · [LMX adapter: math.lm2:26397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26397)

- [`math.linear\glmc_vec3_cross`](../../docs/core_catalog/bindings/math.lm2#L26135)

  **Call shape [`glmc_vec3_cross`](../../docs/core_catalog/bindings/math.lm2#L26135):**

  ```lm2
  math.linear\cglm\glmc_vec3_cross(input_a input_b input_dest)
  ```

  **C implementation:** [vec3.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-43)

  Source: [vec3.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-46) · [LMX adapter: math.lm2:26101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26101) · [vec3.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_705c7076bc863a23).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cross product](https://en.wikipedia.org/wiki/Cross_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:46 (cglm: glmc_vec3_cross)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-46) · [LMX adapter: math.lm2:26101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26101)

- [`math.linear\glmc_vec3_crossn`](../../docs/core_catalog/bindings/math.lm2#L26142)

  **Call shape [`glmc_vec3_crossn`](../../docs/core_catalog/bindings/math.lm2#L26142):**

  ```lm2
  math.linear\cglm\glmc_vec3_crossn(input_a input_b input_dest)
  ```

  **C implementation:** [vec3.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-49)

  Source: [vec3.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-50) · [LMX adapter: math.lm2:26101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26101) · [vec3.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_73db2624c40f0eb5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cross product](https://en.wikipedia.org/wiki/Cross_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:50 (cglm: glmc_vec3_crossn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-50) · [LMX adapter: math.lm2:26101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26101)

- [`math.linear\glmc_vec3_distance`](../../docs/core_catalog/bindings/math.lm2#L26451)

  **Call shape [`glmc_vec3_distance`](../../docs/core_catalog/bindings/math.lm2#L26451):**

  ```lm2
  math.linear\cglm\glmc_vec3_distance(input_a input_b)
  ```

  **C implementation:** [vec3.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-265)

  Source: [vec3.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-198) · [LMX adapter: math.lm2:26431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26431) · [vec3.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-265)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e5ff0d162e217b91).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:198 (cglm: glmc_vec3_distance)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-198) · [LMX adapter: math.lm2:26431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26431)

- [`math.linear\glmc_vec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L26457)

  **Call shape [`glmc_vec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L26457):**

  ```lm2
  math.linear\cglm\glmc_vec3_distance2(input_a input_b)
  ```

  **C implementation:** [vec3.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-271)

  Source: [vec3.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-194) · [LMX adapter: math.lm2:26431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26431) · [vec3.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-271)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3145226fd4929151).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:194 (cglm: glmc_vec3_distance2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-194) · [LMX adapter: math.lm2:26431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26431)

- [`math.linear\glmc_vec3_div`](../../docs/core_catalog/bindings/math.lm2#L26149)

  **Call shape [`glmc_vec3_div`](../../docs/core_catalog/bindings/math.lm2#L26149):**

  ```lm2
  math.linear\cglm\glmc_vec3_div(input_a input_b input_dest)
  ```

  **C implementation:** [vec3.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-133)

  Source: [vec3.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-106) · [LMX adapter: math.lm2:26101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26101) · [vec3.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-133)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_36ebd3ce53563a94).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:106 (cglm: glmc_vec3_div)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-106) · [LMX adapter: math.lm2:26101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26101)

- [`math.linear\glmc_vec3_divs`](../../docs/core_catalog/bindings/math.lm2#L21076)

  **Call shape [`glmc_vec3_divs`](../../docs/core_catalog/bindings/math.lm2#L21076):**

  ```lm2
  math.linear\cglm\glmc_vec3_divs(input_a input_s input_dest)
  ```

  **C implementation:** [vec3.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-139)

  Source: [vec3.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-110) · [LMX adapter: math.lm2:21068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21068) · [vec3.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-139)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_659ab190f4f39d1b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:110 (cglm: glmc_vec3_divs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-110) · [LMX adapter: math.lm2:21068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21068)

- [`math.linear\glmc_vec3_dot`](../../docs/core_catalog/bindings/math.lm2#L26463)

  **Call shape [`glmc_vec3_dot`](../../docs/core_catalog/bindings/math.lm2#L26463):**

  ```lm2
  math.linear\cglm\glmc_vec3_dot(input_a input_b)
  ```

  **C implementation:** [vec3.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-37)

  Source: [vec3.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-42) · [LMX adapter: math.lm2:26431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26431) · [vec3.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e856fe4de6ce11ca).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Dot product](https://en.wikipedia.org/wiki/Dot_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:42 (cglm: glmc_vec3_dot)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-42) · [LMX adapter: math.lm2:26431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26431)

- [`math.linear\glmc_vec3_eq`](../../docs/core_catalog/bindings/math.lm2#L21020)

  **Call shape [`glmc_vec3_eq`](../../docs/core_catalog/bindings/math.lm2#L21020):**

  ```lm2
  math.linear\cglm\glmc_vec3_eq(input_v input_val)
  ```

  **C implementation:** [vec3.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-369)

  Source: [vec3.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-276) · [LMX adapter: math.lm2:21013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21013) · [vec3.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-369)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a05000f42cdedbee).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:276 (cglm: glmc_vec3_eq)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-276) · [LMX adapter: math.lm2:21013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21013)

- [`math.linear\glmc_vec3_eq_all`](../../docs/core_catalog/bindings/math.lm2#L26895)

  **Call shape [`glmc_vec3_eq_all`](../../docs/core_catalog/bindings/math.lm2#L26895):**

  ```lm2
  math.linear\cglm\glmc_vec3_eq_all(input_v)
  ```

  **C implementation:** [vec3.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-381)

  Source: [vec3.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-284) · [LMX adapter: math.lm2:26890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26890) · [vec3.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bb2862a738924bc3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:284 (cglm: glmc_vec3_eq_all)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-284) · [LMX adapter: math.lm2:26890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26890)

- [`math.linear\glmc_vec3_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L21026)

  **Call shape [`glmc_vec3_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L21026):**

  ```lm2
  math.linear\cglm\glmc_vec3_eq_eps(input_v input_val)
  ```

  **C implementation:** [vec3.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-375)

  Source: [vec3.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-280) · [LMX adapter: math.lm2:21013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21013) · [vec3.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-375)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b63c3491eb4de765).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:280 (cglm: glmc_vec3_eq_eps)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-280) · [LMX adapter: math.lm2:21013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21013)

- [`math.linear\glmc_vec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L26505)

  **Call shape [`glmc_vec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L26505):**

  ```lm2
  math.linear\cglm\glmc_vec3_eqv(input_a input_b)
  ```

  **C implementation:** [vec3.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-387)

  Source: [vec3.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-288) · [LMX adapter: math.lm2:26499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26499) · [vec3.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-387)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_efd2148980cdf431).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:288 (cglm: glmc_vec3_eqv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-288) · [LMX adapter: math.lm2:26499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26499)

- [`math.linear\glmc_vec3_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L26511)

  **Call shape [`glmc_vec3_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L26511):**

  ```lm2
  math.linear\cglm\glmc_vec3_eqv_eps(input_a input_b)
  ```

  **C implementation:** [vec3.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-393)

  Source: [vec3.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-292) · [LMX adapter: math.lm2:26499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26499) · [vec3.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-393)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d12eb7c12a9af85f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:292 (cglm: glmc_vec3_eqv_eps)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-292) · [LMX adapter: math.lm2:26499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26499)

- [`math.linear\glmc_vec3_faceforward`](../../docs/core_catalog/bindings/math.lm2#L26602)

  **Call shape [`glmc_vec3_faceforward`](../../docs/core_catalog/bindings/math.lm2#L26602):**

  ```lm2
  math.linear\cglm\glmc_vec3_faceforward(input_n input_v input_nref input_dest)
  ```

  **C implementation:** [vec3.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-489)

  Source: [vec3.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-356) · [LMX adapter: math.lm2:26595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26595) · [vec3.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-489)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cfce1f564a87ada9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:356 (cglm: glmc_vec3_faceforward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-356) · [LMX adapter: math.lm2:26595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26595)

- [`math.linear\glmc_vec3_fill`](../../docs/core_catalog/bindings/math.lm2#L21036)

  **Call shape [`glmc_vec3_fill`](../../docs/core_catalog/bindings/math.lm2#L21036):**

  ```lm2
  math.linear\cglm\glmc_vec3_fill(input_v input_val)
  ```

  **C implementation:** [vec3.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-363)

  Source: [vec3.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-272) · [LMX adapter: math.lm2:21030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21030) · [vec3.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-363)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d5eddaa5c909ebef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:272 (cglm: glmc_vec3_fill)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-272) · [LMX adapter: math.lm2:21030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21030)

- [`math.linear\glmc_vec3_floor`](../../docs/core_catalog/bindings/math.lm2#L26652)

  **Call shape [`glmc_vec3_floor`](../../docs/core_catalog/bindings/math.lm2#L26652):**

  ```lm2
  math.linear\cglm\glmc_vec3_floor(input_v input_dest)
  ```

  **C implementation:** [vec3.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-447)

  Source: [vec3.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-328) · [LMX adapter: math.lm2:26641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26641) · [vec3.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-447)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4edc31563e7f30c8).

  **Further reading:** [DevDocs: floor (related C operation)](https://devdocs.io/c/numeric/math/floor) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:328 (cglm: glmc_vec3_floor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-328) · [LMX adapter: math.lm2:26641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26641)

- [`math.linear\glmc_vec3_fract`](../../docs/core_catalog/bindings/math.lm2#L26658)

  **Call shape [`glmc_vec3_fract`](../../docs/core_catalog/bindings/math.lm2#L26658):**

  ```lm2
  math.linear\cglm\glmc_vec3_fract(input_v input_dest)
  ```

  **C implementation:** [vec3.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-441)

  Source: [vec3.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-324) · [LMX adapter: math.lm2:26641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26641) · [vec3.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-441)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8b2aa2f90b48038b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:324 (cglm: glmc_vec3_fract)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-324) · [LMX adapter: math.lm2:26641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26641)

- [`math.linear\glmc_vec3_hadd`](../../docs/core_catalog/bindings/math.lm2#L26806)

  **Call shape [`glmc_vec3_hadd`](../../docs/core_catalog/bindings/math.lm2#L26806):**

  ```lm2
  math.linear\cglm\glmc_vec3_hadd(input_v)
  ```

  **C implementation:** [vec3.c:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-471)

  Source: [vec3.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-344) · [LMX adapter: math.lm2:26801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26801) · [vec3.c:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-471)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_de5e15eed9795671).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:344 (cglm: glmc_vec3_hadd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-344) · [LMX adapter: math.lm2:26801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26801)

- [`math.linear\glmc_vec3_isinf`](../../docs/core_catalog/bindings/math.lm2#L26900)

  **Call shape [`glmc_vec3_isinf`](../../docs/core_catalog/bindings/math.lm2#L26900):**

  ```lm2
  math.linear\cglm\glmc_vec3_isinf(input_v)
  ```

  **C implementation:** [vec3.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-417)

  Source: [vec3.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-308) · [LMX adapter: math.lm2:26890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26890) · [vec3.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-417)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ddcd44c1147808d1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:308 (cglm: glmc_vec3_isinf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-308) · [LMX adapter: math.lm2:26890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26890)

- [`math.linear\glmc_vec3_isnan`](../../docs/core_catalog/bindings/math.lm2#L26905)

  **Call shape [`glmc_vec3_isnan`](../../docs/core_catalog/bindings/math.lm2#L26905):**

  ```lm2
  math.linear\cglm\glmc_vec3_isnan(input_v)
  ```

  **C implementation:** [vec3.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-411)

  Source: [vec3.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-304) · [LMX adapter: math.lm2:26890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26890) · [vec3.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-411)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0a5718397d897000).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:304 (cglm: glmc_vec3_isnan)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-304) · [LMX adapter: math.lm2:26890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26890)

- [`math.linear\glmc_vec3_isvalid`](../../docs/core_catalog/bindings/math.lm2#L26910)

  **Call shape [`glmc_vec3_isvalid`](../../docs/core_catalog/bindings/math.lm2#L26910):**

  ```lm2
  math.linear\cglm\glmc_vec3_isvalid(input_v)
  ```

  <a id="worked-capi_ee6db4513f138ded"></a>
  **LMX example · `glmc_vec3_isvalid`**

  Record the answer from `glmc_vec3_isvalid` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := math.linear\cglm\glmc_vec3_isvalid(v)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [vec3.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-423)

  Source: [vec3.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-312) · [LMX adapter: math.lm2:26890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26890) · [vec3.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-423)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ee6db4513f138ded).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:312 (cglm: glmc_vec3_isvalid)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-312) · [LMX adapter: math.lm2:26890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26890)

- [`math.linear\glmc_vec3_lerp`](../../docs/core_catalog/bindings/math.lm2#L21620)

  **Call shape [`glmc_vec3_lerp`](../../docs/core_catalog/bindings/math.lm2#L21620):**

  ```lm2
  math.linear\cglm\glmc_vec3_lerp(input_from input_to input_t input_dest)
  ```

  **C implementation:** [vec3.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-301)

  Source: [vec3.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-218) · [LMX adapter: math.lm2:21611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21611) · [vec3.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-301)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5a10f41f9ee9214c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:218 (cglm: glmc_vec3_lerp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-218) · [LMX adapter: math.lm2:21611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21611)

- [`math.linear\glmc_vec3_lerpc`](../../docs/core_catalog/bindings/math.lm2#L21628)

  **Call shape [`glmc_vec3_lerpc`](../../docs/core_catalog/bindings/math.lm2#L21628):**

  ```lm2
  math.linear\cglm\glmc_vec3_lerpc(input_from input_to input_t input_dest)
  ```

  **C implementation:** [vec3.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-307)

  Source: [vec3.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-222) · [LMX adapter: math.lm2:21611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21611) · [vec3.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-307)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2c7cc8a72d4d7d21).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:222 (cglm: glmc_vec3_lerpc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-222) · [LMX adapter: math.lm2:21611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21611)

- [`math.linear\glmc_vec3_make`](../../docs/core_catalog/bindings/math.lm2#L13567)

  **Call shape [`glmc_vec3_make`](../../docs/core_catalog/bindings/math.lm2#L13567):**

  ```lm2
  math.linear\cglm\glmc_vec3_make(input_src input_dest)
  ```

  **C implementation:** [vec3.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-483)

  Source: [vec3.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-352) · [LMX adapter: math.lm2:13561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13561) · [vec3.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-483)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_99281e33b951065a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:352 (cglm: glmc_vec3_make)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-352) · [LMX adapter: math.lm2:13561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13561)

- [`math.linear\glmc_vec3_max`](../../docs/core_catalog/bindings/math.lm2#L26811)

  **Call shape [`glmc_vec3_max`](../../docs/core_catalog/bindings/math.lm2#L26811):**

  ```lm2
  math.linear\cglm\glmc_vec3_max(input_v)
  ```

  **C implementation:** [vec3.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-399)

  Source: [vec3.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-296) · [LMX adapter: math.lm2:26801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26801) · [vec3.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-399)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_899390e1f47e17f8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:296 (cglm: glmc_vec3_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-296) · [LMX adapter: math.lm2:26801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26801)

- [`math.linear\glmc_vec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L26156)

  **Call shape [`glmc_vec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L26156):**

  ```lm2
  math.linear\cglm\glmc_vec3_maxadd(input_a input_b input_dest)
  ```

  **C implementation:** [vec3.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-169)

  Source: [vec3.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-130) · [LMX adapter: math.lm2:26101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26101) · [vec3.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-169)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_50cd869042e146a7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:130 (cglm: glmc_vec3_maxadd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-130) · [LMX adapter: math.lm2:26101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26101)

- [`math.linear\glmc_vec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L26163)

  **Call shape [`glmc_vec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L26163):**

  ```lm2
  math.linear\cglm\glmc_vec3_maxsub(input_a input_b input_dest)
  ```

  **C implementation:** [vec3.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-205)

  Source: [vec3.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-154) · [LMX adapter: math.lm2:26101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26101) · [vec3.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-205)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ce64f7e0fcd171f4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:154 (cglm: glmc_vec3_maxsub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-154) · [LMX adapter: math.lm2:26101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26101)

- [`math.linear\glmc_vec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L26170)

  **Call shape [`glmc_vec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L26170):**

  ```lm2
  math.linear\cglm\glmc_vec3_maxv(input_a input_b input_dest)
  ```

  **C implementation:** [vec3.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-277)

  Source: [vec3.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-202) · [LMX adapter: math.lm2:26101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26101) · [vec3.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-277)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_99fd04d46528114d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:202 (cglm: glmc_vec3_maxv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-202) · [LMX adapter: math.lm2:26101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26101)

- [`math.linear\glmc_vec3_min`](../../docs/core_catalog/bindings/math.lm2#L26816)

  **Call shape [`glmc_vec3_min`](../../docs/core_catalog/bindings/math.lm2#L26816):**

  ```lm2
  math.linear\cglm\glmc_vec3_min(input_v)
  ```

  **C implementation:** [vec3.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-405)

  Source: [vec3.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-300) · [LMX adapter: math.lm2:26801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26801) · [vec3.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-405)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_66fa91a33fbef240).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:300 (cglm: glmc_vec3_min)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-300) · [LMX adapter: math.lm2:26801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26801)

- [`math.linear\glmc_vec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L26177)

  **Call shape [`glmc_vec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L26177):**

  ```lm2
  math.linear\cglm\glmc_vec3_minadd(input_a input_b input_dest)
  ```

  **C implementation:** [vec3.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-175)

  Source: [vec3.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-134) · [LMX adapter: math.lm2:26101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26101) · [vec3.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-175)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5e0075439ee60c37).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:134 (cglm: glmc_vec3_minadd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-134) · [LMX adapter: math.lm2:26101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26101)

- [`math.linear\glmc_vec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L26184)

  **Call shape [`glmc_vec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L26184):**

  ```lm2
  math.linear\cglm\glmc_vec3_minsub(input_a input_b input_dest)
  ```

  **C implementation:** [vec3.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-211)

  Source: [vec3.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-158) · [LMX adapter: math.lm2:26101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26101) · [vec3.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-211)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_026aa77dc64fd561).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:158 (cglm: glmc_vec3_minsub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-158) · [LMX adapter: math.lm2:26101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26101)

- [`math.linear\glmc_vec3_minv`](../../docs/core_catalog/bindings/math.lm2#L26191)

  **Call shape [`glmc_vec3_minv`](../../docs/core_catalog/bindings/math.lm2#L26191):**

  ```lm2
  math.linear\cglm\glmc_vec3_minv(input_a input_b input_dest)
  ```

  **C implementation:** [vec3.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-283)

  Source: [vec3.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-206) · [LMX adapter: math.lm2:26101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26101) · [vec3.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-283)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f7d602630bbd844a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:206 (cglm: glmc_vec3_minv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-206) · [LMX adapter: math.lm2:26101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26101)

- [`math.linear\glmc_vec3_mix`](../../docs/core_catalog/bindings/math.lm2#L21636)

  **Call shape [`glmc_vec3_mix`](../../docs/core_catalog/bindings/math.lm2#L21636):**

  ```lm2
  math.linear\cglm\glmc_vec3_mix(input_from input_to input_t input_dest)
  ```

  **Implementation in header:** [vec3.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-226) · [LMX adapter: math.lm2:21611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21611)

  Source: [vec3.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-226) · [LMX adapter: math.lm2:21611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21611) · [vec3.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-226) · [LMX adapter: math.lm2:21611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21611)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_274f88a16b9ec0ec).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:226 (cglm: glmc_vec3_mix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-226) · [LMX adapter: math.lm2:21611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21611)

- [`math.linear\glmc_vec3_mixc`](../../docs/core_catalog/bindings/math.lm2#L21644)

  **Call shape [`glmc_vec3_mixc`](../../docs/core_catalog/bindings/math.lm2#L21644):**

  ```lm2
  math.linear\cglm\glmc_vec3_mixc(input_from input_to input_t input_dest)
  ```

  **Implementation in header:** [vec3.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-232) · [LMX adapter: math.lm2:21611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21611)

  Source: [vec3.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-232) · [LMX adapter: math.lm2:21611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21611) · [vec3.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-232) · [LMX adapter: math.lm2:21611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21611)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_38a29847a60fbaca).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:232 (cglm: glmc_vec3_mixc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-232) · [LMX adapter: math.lm2:21611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21611)

- [`math.linear\glmc_vec3_mods`](../../docs/core_catalog/bindings/math.lm2#L21165)

  **Call shape [`glmc_vec3_mods`](../../docs/core_catalog/bindings/math.lm2#L21165):**

  ```lm2
  math.linear\cglm\glmc_vec3_mods(input_v input_s input_dest)
  ```

  **C implementation:** [vec3.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-453)

  Source: [vec3.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-332) · [LMX adapter: math.lm2:21150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21150) · [vec3.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-453)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c74f4a231dfe89ad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:332 (cglm: glmc_vec3_mods)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-332) · [LMX adapter: math.lm2:21150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21150)

- [`math.linear\glmc_vec3_mul`](../../docs/core_catalog/bindings/math.lm2#L26545)

  **Call shape [`glmc_vec3_mul`](../../docs/core_catalog/bindings/math.lm2#L26545):**

  ```lm2
  math.linear\cglm\glmc_vec3_mul(input_a input_b input_d)
  ```

  **C implementation:** [vec3.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-115)

  Source: [vec3.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-94) · [LMX adapter: math.lm2:26531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26531) · [vec3.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-115)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f33f5c31007f92a9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:94 (cglm: glmc_vec3_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-94) · [LMX adapter: math.lm2:26531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26531)

- [`math.linear\glmc_vec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L26198)

  **Call shape [`glmc_vec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L26198):**

  ```lm2
  math.linear\cglm\glmc_vec3_muladd(input_a input_b input_dest)
  ```

  **C implementation:** [vec3.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-157)

  Source: [vec3.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-122) · [LMX adapter: math.lm2:26101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26101) · [vec3.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-157)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_25825a4de19e31f0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:122 (cglm: glmc_vec3_muladd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-122) · [LMX adapter: math.lm2:26101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26101)

- [`math.linear\glmc_vec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L21083)

  **Call shape [`glmc_vec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L21083):**

  ```lm2
  math.linear\cglm\glmc_vec3_muladds(input_a input_s input_dest)
  ```

  **C implementation:** [vec3.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-163)

  Source: [vec3.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-126) · [LMX adapter: math.lm2:21068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21068) · [vec3.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-163)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6ae4a7127413f7aa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:126 (cglm: glmc_vec3_muladds)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-126) · [LMX adapter: math.lm2:21068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21068)

- [`math.linear\glmc_vec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L26205)

  **Call shape [`glmc_vec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L26205):**

  ```lm2
  math.linear\cglm\glmc_vec3_mulsub(input_a input_b input_dest)
  ```

  **C implementation:** [vec3.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-193)

  Source: [vec3.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-146) · [LMX adapter: math.lm2:26101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26101) · [vec3.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-193)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c5480164ca865ad0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:146 (cglm: glmc_vec3_mulsub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-146) · [LMX adapter: math.lm2:26101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26101)

- [`math.linear\glmc_vec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L21090)

  **Call shape [`glmc_vec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L21090):**

  ```lm2
  math.linear\cglm\glmc_vec3_mulsubs(input_a input_s input_dest)
  ```

  **C implementation:** [vec3.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-199)

  Source: [vec3.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-150) · [LMX adapter: math.lm2:21068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21068) · [vec3.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-199)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1e94d1c9a2cae24d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:150 (cglm: glmc_vec3_mulsubs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-150) · [LMX adapter: math.lm2:21068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21068)

- [`math.linear\glmc_vec3_mulv`](../../docs/core_catalog/bindings/math.lm2#L26553)

  ext

  **Call shape [`glmc_vec3_mulv`](../../docs/core_catalog/bindings/math.lm2#L26553):**

  ```lm2
  math.linear\cglm\glmc_vec3_mulv(input_a input_b input_d)
  ```

  **C implementation:** [vec3.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-351)

  Source: [vec3.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-347) · [vec3.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-260) · [LMX adapter: math.lm2:26531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26531)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_53f6d801774f8f3a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:264 (cglm: glmc_vec3_mulv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-264) · [LMX adapter: math.lm2:26531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26531)

- [`math.linear\glmc_vec3_negate`](../../docs/core_catalog/bindings/math.lm2#L26929)

  **Call shape [`glmc_vec3_negate`](../../docs/core_catalog/bindings/math.lm2#L26929):**

  ```lm2
  math.linear\cglm\glmc_vec3_negate(input_v)
  ```

  **C implementation:** [vec3.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-217)

  Source: [vec3.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-162) · [LMX adapter: math.lm2:26925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26925) · [vec3.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-217)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_38673d1cc6ce16ce).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:162 (cglm: glmc_vec3_negate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-162) · [LMX adapter: math.lm2:26925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26925)

- [`math.linear\glmc_vec3_negate_to`](../../docs/core_catalog/bindings/math.lm2#L26664)

  **Call shape [`glmc_vec3_negate_to`](../../docs/core_catalog/bindings/math.lm2#L26664):**

  ```lm2
  math.linear\cglm\glmc_vec3_negate_to(input_v input_dest)
  ```

  **C implementation:** [vec3.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-223)

  Source: [vec3.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-166) · [LMX adapter: math.lm2:26641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26641) · [vec3.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-223)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5bc4d6afe337f37c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:166 (cglm: glmc_vec3_negate_to)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-166) · [LMX adapter: math.lm2:26641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26641)

- [`math.linear\glmc_vec3_norm`](../../docs/core_catalog/bindings/math.lm2#L26821)

  **Call shape [`glmc_vec3_norm`](../../docs/core_catalog/bindings/math.lm2#L26821):**

  ```lm2
  math.linear\cglm\glmc_vec3_norm(input_v)
  ```

  **C implementation:** [vec3.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-55)

  Source: [vec3.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-54) · [LMX adapter: math.lm2:26801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26801) · [vec3.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-55)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ee6435e0ba3646f0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:54 (cglm: glmc_vec3_norm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-54) · [LMX adapter: math.lm2:26801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26801)

- [`math.linear\glmc_vec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L26826)

  **Call shape [`glmc_vec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L26826):**

  ```lm2
  math.linear\cglm\glmc_vec3_norm2(input_v)
  ```

  **C implementation:** [vec3.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-73)

  Source: [vec3.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-58) · [LMX adapter: math.lm2:26801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26801) · [vec3.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-73)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_49b6e4a532c46af1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:58 (cglm: glmc_vec3_norm2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-58) · [LMX adapter: math.lm2:26801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26801)

- [`math.linear\glmc_vec3_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L26831)

  **Call shape [`glmc_vec3_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L26831):**

  ```lm2
  math.linear\cglm\glmc_vec3_norm_inf(input_v)
  ```

  **C implementation:** [vec3.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-85)

  Source: [vec3.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-66) · [LMX adapter: math.lm2:26801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26801) · [vec3.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-85)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c7e90001bc13e89e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:66 (cglm: glmc_vec3_norm_inf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-66) · [LMX adapter: math.lm2:26801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26801)

- [`math.linear\glmc_vec3_norm_one`](../../docs/core_catalog/bindings/math.lm2#L26836)

  **Call shape [`glmc_vec3_norm_one`](../../docs/core_catalog/bindings/math.lm2#L26836):**

  ```lm2
  math.linear\cglm\glmc_vec3_norm_one(input_v)
  ```

  **C implementation:** [vec3.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-79)

  Source: [vec3.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-62) · [LMX adapter: math.lm2:26801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26801) · [vec3.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-79)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_da5fdb761d6397c2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:62 (cglm: glmc_vec3_norm_one)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-62) · [LMX adapter: math.lm2:26801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26801)

- [`math.linear\glmc_vec3_normalize`](../../docs/core_catalog/bindings/math.lm2#L26934)

  **Call shape [`glmc_vec3_normalize`](../../docs/core_catalog/bindings/math.lm2#L26934):**

  ```lm2
  math.linear\cglm\glmc_vec3_normalize(input_v)
  ```

  **C implementation:** [vec3.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-67)

  Source: [vec3.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-74) · [LMX adapter: math.lm2:26925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26925) · [vec3.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-67)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_758e646e198dfb6f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:74 (cglm: glmc_vec3_normalize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-74) · [LMX adapter: math.lm2:26925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26925)

- [`math.linear\glmc_vec3_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L26670)

  **Call shape [`glmc_vec3_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L26670):**

  ```lm2
  math.linear\cglm\glmc_vec3_normalize_to(input_v input_dest)
  ```

  **C implementation:** [vec3.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-61)

  Source: [vec3.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-70) · [LMX adapter: math.lm2:26641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26641) · [vec3.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-61)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b2beb2155d684ae5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:70 (cglm: glmc_vec3_normalize_to)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-70) · [LMX adapter: math.lm2:26641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26641)

- [`math.linear\glmc_vec3_one`](../../docs/core_catalog/bindings/math.lm2#L26939)

  **Call shape [`glmc_vec3_one`](../../docs/core_catalog/bindings/math.lm2#L26939):**

  ```lm2
  math.linear\cglm\glmc_vec3_one(input_v)
  ```

  **C implementation:** [vec3.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-31)

  Source: [vec3.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-38) · [LMX adapter: math.lm2:26925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26925) · [vec3.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_949d7899a270f382).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:38 (cglm: glmc_vec3_one)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-38) · [LMX adapter: math.lm2:26925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26925)

- [`math.linear\glmc_vec3_ortho`](../../docs/core_catalog/bindings/math.lm2#L26676)

  **Call shape [`glmc_vec3_ortho`](../../docs/core_catalog/bindings/math.lm2#L26676):**

  ```lm2
  math.linear\cglm\glmc_vec3_ortho(input_v input_dest)
  ```

  **C implementation:** [vec3.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-295)

  Source: [vec3.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-214) · [LMX adapter: math.lm2:26641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26641) · [vec3.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-295)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_744e61acb02b38df).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: vec3.h:214 (cglm: glmc_vec3_ortho)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-214) · [LMX adapter: math.lm2:26641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26641)

- [`math.linear\glmc_vec3_print`](../../docs/core_catalog/bindings/math.lm2#L20983)

  **Call shape [`glmc_vec3_print`](../../docs/core_catalog/bindings/math.lm2#L20983):**

  ```lm2
  math.linear\cglm\glmc_vec3_print(input_vec input_ostream)
  ```

  **C implementation:** [io.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fio.c&lang=en#line-36)

  Source: [io.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fio.h&lang=en#line-35) · [LMX adapter: math.lm2:20977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20977) · [io.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fio.h&lang=en#line-35) · [LMX adapter: math.lm2:20977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20977)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f32bc75ded7dd989).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math.linear\glmc_vec3_proj`](../../docs/core_catalog/bindings/math.lm2#L26212)

  **Call shape [`glmc_vec3_proj`](../../docs/core_catalog/bindings/math.lm2#L26212):**

  ```lm2
  math.linear\cglm\glmc_vec3_proj(input_a input_b input_dest)
  ```

  **C implementation:** [vec3.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-253)

  Source: [vec3.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-186) · [LMX adapter: math.lm2:26101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26101) · [vec3.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-253)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5e084cfb0bf0027a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:186 (cglm: glmc_vec3_proj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-186) · [LMX adapter: math.lm2:26101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26101)

- [`math.linear\glmc_vec3_reflect`](../../docs/core_catalog/bindings/math.lm2#L26761)

  **Call shape [`glmc_vec3_reflect`](../../docs/core_catalog/bindings/math.lm2#L26761):**

  ```lm2
  math.linear\cglm\glmc_vec3_reflect(input_v input_n input_dest)
  ```

  **C implementation:** [vec3.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-495)

  Source: [vec3.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-360) · [LMX adapter: math.lm2:26755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26755) · [vec3.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-495)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_70c67ec459b62d8d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:360 (cglm: glmc_vec3_reflect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-360) · [LMX adapter: math.lm2:26755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26755)

- [`math.linear\glmc_vec3_refract`](../../docs/core_catalog/bindings/math.lm2#L21766)

  **Call shape [`glmc_vec3_refract`](../../docs/core_catalog/bindings/math.lm2#L21766):**

  ```lm2
  math.linear\cglm\glmc_vec3_refract(input_v input_n input_eta input_dest)
  ```

  **C implementation:** [vec3.c:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-501)

  Source: [vec3.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-364) · [LMX adapter: math.lm2:21756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21756) · [vec3.c:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-501)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5ff8b5f35f486afa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:364 (cglm: glmc_vec3_refract)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-364) · [LMX adapter: math.lm2:21756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21756)

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
