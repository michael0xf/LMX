# Vectors — 2

Vectors — the cglm library.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math.linear`.

Vector operations are grouped by component count. `dot` returns a scalar; three-dimensional `cross` returns a cross product, while its two-dimensional form returns `a₀b₁ − a₁b₀`. The `glm_`, `glmc_` and `glms_` variants provide different forms of the same interface families.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lm2) · [Example](../../docs/core_catalog/bindings/help/extras_cglm.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8586) | Vectors, matrices, quaternions and graphics transforms. |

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

- [`math.linear\vec4_eqv`](../../docs/core_catalog/bindings/math.lm2#L27453)

  check if vector is equal to another (without epsilon)

  **Call shape [`glm_vec4_eqv`](../../docs/core_catalog/bindings/math.lm2#L27453):**

  ```lm2
  math.linear\cglm\vec4_eqv(input_a input_b)
  ```

  **Implementation in header:** [vec4-ext.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-128) · [LMX adapter: math.lm2:27446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27446)

  Source: [vec4-ext.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-120) · [LMX adapter: math.lm2:27446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27446) · [vec4-ext.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-128) · [LMX adapter: math.lm2:27446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27446)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e85e45c274ddafde).

  <a id="reading-method-capi_e85e45c274ddafde"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L27460)

  check if vector is equal to another (with epsilon)

  **Call shape [`glm_vec4_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L27460):**

  ```lm2
  math.linear\cglm\vec4_eqv_eps(input_a input_b)
  ```

  **Implementation in header:** [vec4-ext.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-143) · [LMX adapter: math.lm2:27446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27446)

  Source: [vec4-ext.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-135) · [LMX adapter: math.lm2:27446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27446) · [vec4-ext.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-143) · [LMX adapter: math.lm2:27446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27446)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_121239f273ddf13f).

  <a id="reading-method-capi_121239f273ddf13f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_fill`](../../docs/core_catalog/bindings/math.lm2#L22612)

  fill a vector with specified value

  **Call shape [`glm_vec4_fill`](../../docs/core_catalog/bindings/math.lm2#L22612):**

  ```lm2
  math.linear\cglm\vec4_fill(input_v input_val)
  ```

  **Implementation in header:** [vec4-ext.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-69) · [LMX adapter: math.lm2:22599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22599)

  Source: [vec4-ext.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-61) · [LMX adapter: math.lm2:22599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22599) · [vec4-ext.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-69) · [LMX adapter: math.lm2:22599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22599)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_454b935604582d28).

  <a id="reading-method-capi_454b935604582d28"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_floor`](../../docs/core_catalog/bindings/math.lm2#L27757)

  floor of each vector item

  **Call shape [`glm_vec4_floor`](../../docs/core_catalog/bindings/math.lm2#L27757):**

  ```lm2
  math.linear\cglm\vec4_floor(input_v input_dest)
  ```

  **Implementation in header:** [vec4-ext.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-305) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27683)

  Source: [vec4-ext.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-297) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27683) · [vec4-ext.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-305) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27683)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9401df4e2d3f8f9d).

  <a id="reading-method-capi_9401df4e2d3f8f9d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_fract`](../../docs/core_catalog/bindings/math.lm2#L27764)

  fractional part of each vector item

  **Call shape [`glm_vec4_fract`](../../docs/core_catalog/bindings/math.lm2#L27764):**

  ```lm2
  math.linear\cglm\vec4_fract(input_v input_dest)
  ```

  **Implementation in header:** [vec4-ext.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-290) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27683)

  Source: [vec4-ext.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-282) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27683) · [vec4-ext.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-290) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27683)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cd718f10daa520ff).

  <a id="reading-method-capi_cd718f10daa520ff"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_hadd`](../../docs/core_catalog/bindings/math.lm2#L27891)

  vector reduction by summation

  **Result:** sum of all vector's elements

  **Call shape [`glm_vec4_hadd`](../../docs/core_catalog/bindings/math.lm2#L27891):**

  ```lm2
  math.linear\cglm\vec4_hadd(input_v)
  ```

  <a id="worked-capi_af6d08ea0335af7a"></a>
  **LMX example · `glm_vec4_hadd`**

  The vector readings holds four temperatures of 18, 20, 21 and 21 degrees. Find their mean.

  ```lm2
  float:
      total := math.linear\cglm\vec4_hadd(readings), mean := total / 4.0
  ```

  They sum to 80 and average 20 degrees.

  <details>
  <summary>Details from the library documentation</summary>

  warning: could overflow

  </details>

  **Implementation in header:** [vec4-ext.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-371) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27849)

  Source: [vec4-ext.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-362) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27849) · [vec4-ext.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-371) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27849)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_af6d08ea0335af7a).

  <a id="reading-method-capi_af6d08ea0335af7a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_isinf`](../../docs/core_catalog/bindings/math.lm2#L27833)

  check if one of items is INFINITY you should only use this in DEBUG mode or very critical asserts

  **Call shape [`glm_vec4_isinf`](../../docs/core_catalog/bindings/math.lm2#L27833):**

  ```lm2
  math.linear\cglm\vec4_isinf(input_v)
  ```

  **Implementation in header:** [vec4-ext.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-209) · [LMX adapter: math.lm2:27821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27821)

  Source: [vec4-ext.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-201) · [LMX adapter: math.lm2:27821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27821) · [vec4-ext.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-209) · [LMX adapter: math.lm2:27821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27821)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_129e41b448fcdd17).

  <a id="reading-method-capi_129e41b448fcdd17"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_isnan`](../../docs/core_catalog/bindings/math.lm2#L27839)

  check if one of items is NaN (not a number) you should only use this in DEBUG mode or very critical asserts

  **Call shape [`glm_vec4_isnan`](../../docs/core_catalog/bindings/math.lm2#L27839):**

  ```lm2
  math.linear\cglm\vec4_isnan(input_v)
  ```

  **Implementation in header:** [vec4-ext.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-192) · [LMX adapter: math.lm2:27821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27821)

  Source: [vec4-ext.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-184) · [LMX adapter: math.lm2:27821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27821) · [vec4-ext.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-192) · [LMX adapter: math.lm2:27821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27821)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1045af68755fee5f).

  <a id="reading-method-capi_1045af68755fee5f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_isvalid`](../../docs/core_catalog/bindings/math.lm2#L27845)

  check if all items are valid number you should only use this in DEBUG mode or very critical asserts

  **Call shape [`glm_vec4_isvalid`](../../docs/core_catalog/bindings/math.lm2#L27845):**

  ```lm2
  math.linear\cglm\vec4_isvalid(input_v)
  ```

  **Implementation in header:** [vec4-ext.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-226) · [LMX adapter: math.lm2:27821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27821)

  Source: [vec4-ext.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-218) · [LMX adapter: math.lm2:27821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27821) · [vec4-ext.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-226) · [LMX adapter: math.lm2:27821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27821)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3e7d18025546e4c1).

  <a id="reading-method-capi_3e7d18025546e4c1"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_lerp`](../../docs/core_catalog/bindings/math.lm2#L22973)

  linear interpolation between two vectors

  **Call shape [`glm_vec4_lerp`](../../docs/core_catalog/bindings/math.lm2#L22973):**

  ```lm2
  math.linear\cglm\vec4_lerp(input_from input_to input_t input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  formula:  from + t * (to - from)

  </details>

  **Implementation in header:** [vec4.h:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1093) · [LMX adapter: math.lm2:22915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22915)

  Source: [vec4.h:1081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1081) · [LMX adapter: math.lm2:22915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22915) · [vec4.h:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1093) · [LMX adapter: math.lm2:22915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22915)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_42e50574366d6300).

  <a id="reading-method-capi_42e50574366d6300"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_lerpc`](../../docs/core_catalog/bindings/math.lm2#L22982)

  linear interpolation between two vectors (clamped)

  **Call shape [`glm_vec4_lerpc`](../../docs/core_catalog/bindings/math.lm2#L22982):**

  ```lm2
  math.linear\cglm\vec4_lerpc(input_from input_to input_t input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  formula:  from + t * (to - from)

  </details>

  **Implementation in header:** [vec4.h:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1115) · [LMX adapter: math.lm2:22915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22915)

  Source: [vec4.h:1103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1103) · [LMX adapter: math.lm2:22915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22915) · [vec4.h:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1115) · [LMX adapter: math.lm2:22915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22915)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_04cd58b65b677ab1).

  <a id="reading-method-capi_04cd58b65b677ab1"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_make`](../../docs/core_catalog/bindings/math.lm2#L13015)

  Create four dimensional vector from pointer

  **Call shape [`glm_vec4_make`](../../docs/core_catalog/bindings/math.lm2#L13015):**

  ```lm2
  math.linear\cglm\vec4_make(input_src input_dest)
  ```

  **Implementation in header:** [vec4.h:1288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1288) · [LMX adapter: math.lm2:13002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13002)

  Source: [vec4.h:1280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1280) · [LMX adapter: math.lm2:13002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13002) · [vec4.h:1288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1288) · [LMX adapter: math.lm2:13002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13002)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2d1dd70b8116d0e6).

  <a id="reading-method-capi_2d1dd70b8116d0e6"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_max`](../../docs/core_catalog/bindings/math.lm2#L27897)

  max value of vector

  **Call shape [`glm_vec4_max`](../../docs/core_catalog/bindings/math.lm2#L27897):**

  ```lm2
  math.linear\cglm\vec4_max(input_v)
  ```

  **Implementation in header:** [vec4-ext.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-157) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27849)

  Source: [vec4-ext.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-150) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27849) · [vec4-ext.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-157) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27849)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_09c883d26b87b80d).

  <a id="reading-method-capi_09c883d26b87b80d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L27354)

  add max of two vectors to result/dest

  **Call shape [`glm_vec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L27354):**

  ```lm2
  math.linear\cglm\vec4_maxadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [vec4.h:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-656) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210)

  Source: [vec4.h:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-645) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210) · [vec4.h:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-656) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ad1a2edbcbc59935).

  <a id="reading-method-capi_ad1a2edbcbc59935"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L27362)

  sub max of two vectors to dest

  **Call shape [`glm_vec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L27362):**

  ```lm2
  math.linear\cglm\vec4_maxsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it applies -= operator so dest must be initialized

  </details>

  **Implementation in header:** [vec4.h:822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-822) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210)

  Source: [vec4.h:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-811) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210) · [vec4.h:822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-822) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2a9b674a2bb8d415).

  <a id="reading-method-capi_2a9b674a2bb8d415"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L27370)

  max values of vectors

  **Call shape [`glm_vec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L27370):**

  ```lm2
  math.linear\cglm\vec4_maxv(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec4.h:1023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1023) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210)

  Source: [vec4.h:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1014) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210) · [vec4.h:1023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1023) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6675bbd332a6ff9b).

  <a id="reading-method-capi_6675bbd332a6ff9b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_min`](../../docs/core_catalog/bindings/math.lm2#L27903)

  min value of vector

  **Call shape [`glm_vec4_min`](../../docs/core_catalog/bindings/math.lm2#L27903):**

  ```lm2
  math.linear\cglm\vec4_min(input_v)
  ```

  **Implementation in header:** [vec4-ext.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-174) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27849)

  Source: [vec4-ext.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-167) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27849) · [vec4-ext.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-174) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27849)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c0652f940cf62854).

  <a id="reading-method-capi_c0652f940cf62854"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L27378)

  add min of two vectors to result/dest

  **Call shape [`glm_vec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L27378):**

  ```lm2
  math.linear\cglm\vec4_minadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [vec4.h:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-685) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210)

  Source: [vec4.h:674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-674) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210) · [vec4.h:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-685) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_453253034fb39a2d).

  <a id="reading-method-capi_453253034fb39a2d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L27386)

  sub min of two vectors to dest

  **Call shape [`glm_vec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L27386):**

  ```lm2
  math.linear\cglm\vec4_minsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it applies -= operator so dest must be initialized

  </details>

  **Implementation in header:** [vec4.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-851) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210)

  Source: [vec4.h:840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-840) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210) · [vec4.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-851) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_95f2dc3a1bd9b3d8).

  <a id="reading-method-capi_95f2dc3a1bd9b3d8"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_minv`](../../docs/core_catalog/bindings/math.lm2#L27394)

  min values of vectors

  **Call shape [`glm_vec4_minv`](../../docs/core_catalog/bindings/math.lm2#L27394):**

  ```lm2
  math.linear\cglm\vec4_minv(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec4.h:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1043) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210)

  Source: [vec4.h:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1034) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210) · [vec4.h:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1043) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f642ebf71d0f25fd).

  <a id="reading-method-capi_f642ebf71d0f25fd"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_mix`](../../docs/core_catalog/bindings/math.lm2#L22991)

  linear interpolation between two vectors

  **Call shape [`glm_vec4_mix`](../../docs/core_catalog/bindings/math.lm2#L22991):**

  ```lm2
  math.linear\cglm\vec4_mix(input_from input_to input_t input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  formula:  from + t * (to - from)

  </details>

  **Implementation in header:** [vec4.h:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1131) · [LMX adapter: math.lm2:22915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22915)

  Source: [vec4.h:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1119) · [LMX adapter: math.lm2:22915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22915) · [vec4.h:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1131) · [LMX adapter: math.lm2:22915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22915)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b7d4c6adeb60bfc7).

  <a id="reading-method-capi_b7d4c6adeb60bfc7"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_mixc`](../../docs/core_catalog/bindings/math.lm2#L23000)

  linear interpolation between two vectors (clamped)

  **Call shape [`glm_vec4_mixc`](../../docs/core_catalog/bindings/math.lm2#L23000):**

  ```lm2
  math.linear\cglm\vec4_mixc(input_from input_to input_t input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  formula:  from + t * (to - from)

  </details>

  **Implementation in header:** [vec4.h:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1147) · [LMX adapter: math.lm2:22915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22915)

  Source: [vec4.h:1135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1135) · [LMX adapter: math.lm2:22915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22915) · [vec4.h:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1147) · [LMX adapter: math.lm2:22915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22915)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fa5a62de4fe61e7d).

  <a id="reading-method-capi_fa5a62de4fe61e7d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_mods`](../../docs/core_catalog/bindings/math.lm2#L22759)

  mod of each vector item, result is written to dest (dest = v % s)

  **Call shape [`glm_vec4_mods`](../../docs/core_catalog/bindings/math.lm2#L22759):**

  ```lm2
  math.linear\cglm\vec4_mods(input_v input_s input_dest)
  ```

  **Implementation in header:** [vec4-ext.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-321) · [LMX adapter: math.lm2:22692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22692)

  Source: [vec4-ext.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-312) · [LMX adapter: math.lm2:22692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22692) · [vec4-ext.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-321) · [LMX adapter: math.lm2:22692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22692)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3697d63819b2b8e9).

  <a id="reading-method-capi_3697d63819b2b8e9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_mul`](../../docs/core_catalog/bindings/math.lm2#L27402)

  multiply two vectors (component-wise multiplication)

  **Call shape [`glm_vec4_mul`](../../docs/core_catalog/bindings/math.lm2#L27402):**

  ```lm2
  math.linear\cglm\vec4_mul(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec4.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-440) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210)

  Source: [vec4.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-431) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210) · [vec4.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-440) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_25ea1786e5a06c0b).

  <a id="reading-method-capi_25ea1786e5a06c0b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L27410)

  mul two vectors and add result to dest

  **Call shape [`glm_vec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L27410):**

  ```lm2
  math.linear\cglm\vec4_muladd(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [vec4.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-612) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210)

  Source: [vec4.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-601) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210) · [vec4.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-612) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d67f07ba41c9215c).

  <a id="reading-method-capi_d67f07ba41c9215c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L22660)

  mul vector with scalar and add result to sum

  **Call shape [`glm_vec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L22660):**

  ```lm2
  math.linear\cglm\vec4_muladds(input_a input_s input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [vec4.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-634) · [LMX adapter: math.lm2:22637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22637)

  Source: [vec4.h:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-623) · [LMX adapter: math.lm2:22637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22637) · [vec4.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-634) · [LMX adapter: math.lm2:22637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22637)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_158cbbff180ecd8a).

  <a id="reading-method-capi_158cbbff180ecd8a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L27418)

  mul two vectors and sub result to dest

  **Call shape [`glm_vec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L27418):**

  ```lm2
  math.linear\cglm\vec4_mulsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it applies -= operator so dest must be initialized

  </details>

  **Implementation in header:** [vec4.h:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-778) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210)

  Source: [vec4.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-767) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210) · [vec4.h:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-778) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0829eb392e0886b0).

  <a id="reading-method-capi_0829eb392e0886b0"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L22668)

  mul vector with scalar and sub result to dest

  **Call shape [`glm_vec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L22668):**

  ```lm2
  math.linear\cglm\vec4_mulsubs(input_a input_s input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it applies -= operator so dest must be initialized

  </details>

  **Implementation in header:** [vec4.h:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-800) · [LMX adapter: math.lm2:22637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22637)

  Source: [vec4.h:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-789) · [LMX adapter: math.lm2:22637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22637) · [vec4.h:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-800) · [LMX adapter: math.lm2:22637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22637)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_92503056ae32de16).

  <a id="reading-method-capi_92503056ae32de16"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_negate`](../../docs/core_catalog/bindings/math.lm2#L27998)

  flip sign of all vec4 members

  **Call shape [`glm_vec4_negate`](../../docs/core_catalog/bindings/math.lm2#L27998):**

  ```lm2
  math.linear\cglm\vec4_negate(input_v)
  ```

  **Implementation in header:** [vec4.h:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-899) · [LMX adapter: math.lm2:27973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27973)

  Source: [vec4.h:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-892) · [LMX adapter: math.lm2:27973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27973) · [vec4.h:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-899) · [LMX adapter: math.lm2:27973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27973)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_27bc2b7b1104c6f1).

  <a id="reading-method-capi_27bc2b7b1104c6f1"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_negate_to`](../../docs/core_catalog/bindings/math.lm2#L27771)

  negate vector components and store result in dest

  **Call shape [`glm_vec4_negate_to`](../../docs/core_catalog/bindings/math.lm2#L27771):**

  ```lm2
  math.linear\cglm\vec4_negate_to(input_v input_dest)
  ```

  **Implementation in header:** [vec4.h:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-877) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27683)

  Source: [vec4.h:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-869) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27683) · [vec4.h:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-877) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27683)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d6589afde10d421a).

  <a id="reading-method-capi_d6589afde10d421a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L27910)

  euclidean norm (magnitude), also called L2 norm this will give magnitude of vector in euclidean space

  **Result:** norm

  **Call shape [`glm_vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L27910):**

  ```lm2
  math.linear\cglm\vec4_norm(input_v)
  ```

  **Implementation in header:** [vec4.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-276) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27849)

  Source: [vec4.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-266) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27849) · [vec4.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-276) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27849)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1c7547c4682374f5).

  <a id="reading-method-capi_1c7547c4682374f5"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_norm2`](../../docs/core_catalog/bindings/math.lm2#L27917)

  norm * norm (magnitude) of vec

  **Result:** norm * norm

  **Call shape [`glm_vec4_norm2`](../../docs/core_catalog/bindings/math.lm2#L27917):**

  ```lm2
  math.linear\cglm\vec4_norm2(input_v)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  we can use this func instead of calling norm * norm, because it would call
  sqrtf function twice but with this func we can avoid func call, maybe this is
  not good name for this func

  </details>

  **Implementation in header:** [vec4.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-262) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27849)

  Source: [vec4.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-249) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27849) · [vec4.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-262) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27849)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_556d5c255978f221).

  <a id="reading-method-capi_556d5c255978f221"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L27925)

  infinity norm of vec4 Also known as Maximum norm. Infinity Norm is the largest magnitude among each element of a vector. It is calculated as the maximum of the absolute values of the vector components.

  **Result:** infinity norm

  **Call shape [`glm_vec4_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L27925):**

  ```lm2
  math.linear\cglm\vec4_norm_inf(input_v)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This computes:
  inf norm = max(|v[0]|, |v[1]|, |v[2]|, |v[3]|)

  </details>

  **Implementation in header:** [vec4.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-325) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27849)

  Source: [vec4.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-310) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27849) · [vec4.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-325) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27849)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cec5369ab4aa4c69).

  <a id="reading-method-capi_cec5369ab4aa4c69"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_norm_one`](../../docs/core_catalog/bindings/math.lm2#L27934)

  L1 norm of vec4 Also known as Manhattan Distance or Taxicab norm. L1 Norm is the sum of the magnitudes of the vectors in a space. It is calculated as the sum of the absolute values of the vector components. In this norm, all the components of the vector are weighted equally.

  **Result:** L1 norm

  **Call shape [`glm_vec4_norm_one`](../../docs/core_catalog/bindings/math.lm2#L27934):**

  ```lm2
  math.linear\cglm\vec4_norm_one(input_v)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This computes:
  L1 norm = |v[0]| + |v[1]| + |v[2]| + |v[3]|

  </details>

  **Implementation in header:** [vec4.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-300) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27849)

  Source: [vec4.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-284) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27849) · [vec4.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-300) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27849)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_507db8d61e288fb0).

  <a id="reading-method-capi_507db8d61e288fb0"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_normalize`](../../docs/core_catalog/bindings/math.lm2#L28004)

  normalize vec4 and store result in same vec

  **Call shape [`glm_vec4_normalize`](../../docs/core_catalog/bindings/math.lm2#L28004):**

  ```lm2
  math.linear\cglm\vec4_normalize(input_v)
  ```

  **Implementation in header:** [vec4.h:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-962) · [LMX adapter: math.lm2:27973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27973)

  Source: [vec4.h:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-955) · [LMX adapter: math.lm2:27973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27973) · [vec4.h:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-962) · [LMX adapter: math.lm2:27973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27973)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8b3c6c186ef6e5cb).

  <a id="reading-method-capi_8b3c6c186ef6e5cb"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L27778)

  normalize vec4 to dest

  **Call shape [`glm_vec4_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L27778):**

  ```lm2
  math.linear\cglm\vec4_normalize_to(input_v input_dest)
  ```

  **Implementation in header:** [vec4.h:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-911) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27683)

  Source: [vec4.h:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-903) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27683) · [vec4.h:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-911) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27683)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8f689255c8e66827).

  <a id="reading-method-capi_8f689255c8e66827"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_one`](../../docs/core_catalog/bindings/math.lm2#L28010)

  make vector one

  **Call shape [`glm_vec4_one`](../../docs/core_catalog/bindings/math.lm2#L28010):**

  ```lm2
  math.linear\cglm\vec4_one(input_v)
  ```

  **Implementation in header:** [vec4.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-216) · [LMX adapter: math.lm2:27973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27973)

  Source: [vec4.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-209) · [LMX adapter: math.lm2:27973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27973) · [vec4.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-216) · [LMX adapter: math.lm2:27973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27973)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3526bb425a89146b).

  <a id="reading-method-capi_3526bb425a89146b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_print`](../../docs/core_catalog/bindings/math.lm2#L22558)

  **Call shape [`glm_vec4_print`](../../docs/core_catalog/bindings/math.lm2#L22558):**

  ```lm2
  math.linear\cglm\vec4_print(input_vec input_ostream)
  ```

  **Implementation in header:** [io.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-247) · [LMX adapter: math.lm2:22546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22546)

  Source: [io.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-247) · [LMX adapter: math.lm2:22546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22546) · [io.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-247) · [LMX adapter: math.lm2:22546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22546)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_213d7970c35d4abd).

  <a id="reading-method-capi_213d7970c35d4abd"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L27817)

  reflection vector using an incident ray and a surface normal

  **Call shape [`glm_vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L27817):**

  ```lm2
  math.linear\cglm\vec4_reflect(input_v input_n input_dest)
  ```

  **Implementation in header:** [vec4.h:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1302) · [LMX adapter: math.lm2:27803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27803)

  Source: [vec4.h:1293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1293) · [LMX adapter: math.lm2:27803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27803) · [vec4.h:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1302) · [LMX adapter: math.lm2:27803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27803)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_03cbc4b6fb0cb31e).

  <a id="reading-method-capi_03cbc4b6fb0cb31e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_refract`](../../docs/core_catalog/bindings/math.lm2#L23034)

  computes refraction vector for an incident vector and a surface normal.

  **Result:** true if refraction occurs; false if total internal reflection occurs.

  **Call shape [`glm_vec4_refract`](../../docs/core_catalog/bindings/math.lm2#L23034):**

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

  **Implementation in header:** [vec4.h:1332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1332) · [LMX adapter: math.lm2:23022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23022)

  Source: [vec4.h:1312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1312) · [LMX adapter: math.lm2:23022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23022) · [vec4.h:1332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1332) · [LMX adapter: math.lm2:23022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23022)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_15432721a9c0564f).

  <a id="reading-method-capi_15432721a9c0564f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L22767)

  multiply/scale vec4 vector with scalar: result = v * s

  **Call shape [`glm_vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L22767):**

  ```lm2
  math.linear\cglm\vec4_scale(input_v input_s input_dest)
  ```

  **Implementation in header:** [vec4.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-464) · [LMX adapter: math.lm2:22692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22692)

  Source: [vec4.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-455) · [LMX adapter: math.lm2:22692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22692) · [vec4.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-464) · [LMX adapter: math.lm2:22692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22692)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_acad670a8e7e44eb).

  <a id="reading-method-capi_acad670a8e7e44eb"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_scale_as`](../../docs/core_catalog/bindings/math.lm2#L22775)

  make vec4 vector scale as specified: result = unit(v) * s

  **Call shape [`glm_vec4_scale_as`](../../docs/core_catalog/bindings/math.lm2#L22775):**

  ```lm2
  math.linear\cglm\vec4_scale_as(input_v input_s input_dest)
  ```

  **Implementation in header:** [vec4.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-488) · [LMX adapter: math.lm2:22692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22692)

  Source: [vec4.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-479) · [LMX adapter: math.lm2:22692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22692) · [vec4.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-488) · [LMX adapter: math.lm2:22692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22692)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2815f1e7de448575).

  <a id="reading-method-capi_2815f1e7de448575"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_sign`](../../docs/core_catalog/bindings/math.lm2#L27785)

  get sign of 32 bit float as +1, -1, 0

  **Call shape [`glm_vec4_sign`](../../docs/core_catalog/bindings/math.lm2#L27785):**

  ```lm2
  math.linear\cglm\vec4_sign(input_v input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Important: It returns 0 for zero/NaN input

  </details>

  **Implementation in header:** [vec4-ext.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-239) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27683)

  Source: [vec4-ext.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-230) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27683) · [vec4-ext.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-239) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27683)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_26742df5a68de69e).

  <a id="reading-method-capi_26742df5a68de69e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L23009)

  smooth Hermite interpolation between two vectors

  **Call shape [`glm_vec4_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L23009):**

  ```lm2
  math.linear\cglm\vec4_smoothinterp(input_from input_to input_t input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  formula:  t^2 * (3 - 2*t)

  </details>

  **Implementation in header:** [vec4.h:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1213) · [LMX adapter: math.lm2:22915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22915)

  Source: [vec4.h:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1201) · [LMX adapter: math.lm2:22915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22915) · [vec4.h:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1213) · [LMX adapter: math.lm2:22915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22915)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8db61fcf4a684edd).

  <a id="reading-method-capi_8db61fcf4a684edd"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L23018)

  smooth Hermite interpolation between two vectors (clamped)

  **Call shape [`glm_vec4_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L23018):**

  ```lm2
  math.linear\cglm\vec4_smoothinterpc(input_from input_to input_t input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  formula:  t^2 * (3 - 2*t)

  </details>

  **Implementation in header:** [vec4.h:1235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1235) · [LMX adapter: math.lm2:22915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22915)

  Source: [vec4.h:1223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1223) · [LMX adapter: math.lm2:22915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22915) · [vec4.h:1235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1235) · [LMX adapter: math.lm2:22915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22915)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f3a97a86906f1235).

  <a id="reading-method-capi_f3a97a86906f1235"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L27576)

  threshold function with a smooth transition

  **Call shape [`glm_vec4_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L27576):**

  ```lm2
  math.linear\cglm\vec4_smoothstep(input_edge0 input_edge1 input_x input_dest)
  ```

  **Implementation in header:** [vec4.h:1194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1194) · [LMX adapter: math.lm2:27560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27560)

  Source: [vec4.h:1184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1184) · [LMX adapter: math.lm2:27560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27560) · [vec4.h:1194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1194) · [LMX adapter: math.lm2:27560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27560)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d8d8eb8821ea7cc5).

  <a id="reading-method-capi_d8d8eb8821ea7cc5"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L13626)

  threshold function with a smooth transition (unidimensional)

  **Call shape [`glm_vec4_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L13626):**

  ```lm2
  math.linear\cglm\vec4_smoothstep_uni(input_edge0 input_edge1 input_x input_dest)
  ```

  **Implementation in header:** [vec4.h:1177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1177) · [LMX adapter: math.lm2:13609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13609)

  Source: [vec4.h:1167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1167) · [LMX adapter: math.lm2:13609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13609) · [vec4.h:1177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1177) · [LMX adapter: math.lm2:13609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13609)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4ae5709fef1f8a99).

  <a id="reading-method-capi_4ae5709fef1f8a99"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_sqrt`](../../docs/core_catalog/bindings/math.lm2#L27792)

  square root of each vector item

  **Call shape [`glm_vec4_sqrt`](../../docs/core_catalog/bindings/math.lm2#L27792):**

  ```lm2
  math.linear\cglm\vec4_sqrt(input_v input_dest)
  ```

  **Implementation in header:** [vec4-ext.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-389) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27683)

  Source: [vec4-ext.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-381) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27683) · [vec4-ext.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-389) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27683)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_25fe0f3a8fbcf180).

  <a id="reading-method-capi_25fe0f3a8fbcf180"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_step`](../../docs/core_catalog/bindings/math.lm2#L27594)

  threshold function

  **Call shape [`glm_vec4_step`](../../docs/core_catalog/bindings/math.lm2#L27594):**

  ```lm2
  math.linear\cglm\vec4_step(input_edge input_x input_dest)
  ```

  **Implementation in header:** [vec4.h:1160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1160) · [LMX adapter: math.lm2:27580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27580)

  Source: [vec4.h:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1151) · [LMX adapter: math.lm2:27580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27580) · [vec4.h:1160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1160) · [LMX adapter: math.lm2:27580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27580)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0aba096689fa1d3f).

  <a id="reading-method-capi_0aba096689fa1d3f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_stepr`](../../docs/core_catalog/bindings/math.lm2#L22688)

  threshold a value with *vector* as the threshold condition is: (x < edge[i]) ? 0.0 : 1.0

  **Call shape [`glm_vec4_stepr`](../../docs/core_catalog/bindings/math.lm2#L22688):**

  ```lm2
  math.linear\cglm\vec4_stepr(input_edge input_x input_dest)
  ```

  **Implementation in header:** [vec4-ext.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-355) · [LMX adapter: math.lm2:22672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22672)

  Source: [vec4-ext.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-345) · [LMX adapter: math.lm2:22672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22672) · [vec4-ext.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-355) · [LMX adapter: math.lm2:22672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22672)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_00086266c34fba62).

  <a id="reading-method-capi_00086266c34fba62"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_steps`](../../docs/core_catalog/bindings/math.lm2#L14100)

  threshold each vector item with scalar condition is: (x[i] < edge) ? 0.0 : 1.0

  **Call shape [`glm_vec4_steps`](../../docs/core_catalog/bindings/math.lm2#L14100):**

  ```lm2
  math.linear\cglm\vec4_steps(input_edge input_x input_dest)
  ```

  **Implementation in header:** [vec4-ext.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-338) · [LMX adapter: math.lm2:14085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14085)

  Source: [vec4-ext.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-328) · [LMX adapter: math.lm2:14085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14085) · [vec4-ext.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=en#line-338) · [LMX adapter: math.lm2:14085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14085)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c547d7aae9ca29b0).

  <a id="reading-method-capi_c547d7aae9ca29b0"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L27426)

  subtract b vector from a vector store result in dest (d = a - b)

  **Call shape [`glm_vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L27426):**

  ```lm2
  math.linear\cglm\vec4_sub(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec4.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-392) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210)

  Source: [vec4.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-383) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210) · [vec4.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-392) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9f64275acf8cf35d).

  <a id="reading-method-capi_9f64275acf8cf35d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L27434)

  sub two vectors and add result to dest

  **Call shape [`glm_vec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L27434):**

  ```lm2
  math.linear\cglm\vec4_subadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it applies += operator so dest must be initialized

  </details>

  **Implementation in header:** [vec4.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-580) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210)

  Source: [vec4.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-569) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210) · [vec4.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-580) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c7c0bf2998044b3d).

  <a id="reading-method-capi_c7c0bf2998044b3d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_subs`](../../docs/core_catalog/bindings/math.lm2#L22783)

  subtract scalar from v vector store result in dest (d = v - vec(s))

  **Call shape [`glm_vec4_subs`](../../docs/core_catalog/bindings/math.lm2#L22783):**

  ```lm2
  math.linear\cglm\vec4_subs(input_v input_s input_dest)
  ```

  **Implementation in header:** [vec4.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-416) · [LMX adapter: math.lm2:22692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22692)

  Source: [vec4.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-407) · [LMX adapter: math.lm2:22692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22692) · [vec4.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-416) · [LMX adapter: math.lm2:22692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22692)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a615d1b565231f65).

  <a id="reading-method-capi_a615d1b565231f65"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L27442)

  sub two vectors and sub result to dest

  **Call shape [`glm_vec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L27442):**

  ```lm2
  math.linear\cglm\vec4_subsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it applies -= operator so dest must be initialized

  </details>

  **Implementation in header:** [vec4.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-714) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210)

  Source: [vec4.h:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-703) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210) · [vec4.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-714) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bca7479d6fbdce94).

  <a id="reading-method-capi_bca7479d6fbdce94"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_swap`](../../docs/core_catalog/bindings/math.lm2#L27538)

  swap two vectors

  **Call shape [`glm_vec4_swap`](../../docs/core_catalog/bindings/math.lm2#L27538):**

  ```lm2
  math.linear\cglm\vec4_swap(input_a input_b)
  ```

  **Implementation in header:** [vec4.h:1354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1354) · [LMX adapter: math.lm2:27526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27526)

  Source: [vec4.h:1349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1349) · [LMX adapter: math.lm2:27526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27526) · [vec4.h:1354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1354) · [LMX adapter: math.lm2:27526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27526)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6bd45db12f4c5259).

  <a id="reading-method-capi_6bd45db12f4c5259"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_swizzle`](../../docs/core_catalog/bindings/math.lm2#L22804)

  swizzle vector components

  **Call shape [`glm_vec4_swizzle`](../../docs/core_catalog/bindings/math.lm2#L22804):**

  ```lm2
  math.linear\cglm\vec4_swizzle(input_v input_mask input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  you can use existing masks e.g. GLM_XXXX, GLM_WZYX

  </details>

  **Implementation in header:** [vec4.h:1269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1269) · [LMX adapter: math.lm2:22788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22788)

  Source: [vec4.h:1258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1258) · [LMX adapter: math.lm2:22788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22788) · [vec4.h:1269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-1269) · [LMX adapter: math.lm2:22788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22788)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b46e50c38b3c0999).

  <a id="reading-method-capi_b46e50c38b3c0999"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L27799)

  copy all members of [a] to [dest]

  **Call shape [`glm_vec4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L27799):**

  ```lm2
  math.linear\cglm\vec4_ucopy(input_v input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  alignment is not required

  </details>

  **Implementation in header:** [vec4.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-175) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27683)

  Source: [vec4.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-165) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27683) · [vec4.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-175) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27683)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d70f2a573a4bef10).

  <a id="reading-method-capi_d70f2a573a4bef10"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\vec4_zero`](../../docs/core_catalog/bindings/math.lm2#L28016)

  make vector zero

  **Call shape [`glm_vec4_zero`](../../docs/core_catalog/bindings/math.lm2#L28016):**

  ```lm2
  math.linear\cglm\vec4_zero(input_v)
  ```

  **Implementation in header:** [vec4.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-194) · [LMX adapter: math.lm2:27973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27973)

  Source: [vec4.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-187) · [LMX adapter: math.lm2:27973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27973) · [vec4.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=en#line-194) · [LMX adapter: math.lm2:27973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27973)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ee4c9b60b6f7c059).

  <a id="reading-method-capi_ee4c9b60b6f7c059"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_perlin_vec4`](../../docs/core_catalog/bindings/math.lm2#L27617)

  **Call shape [`glmc_perlin_vec4`](../../docs/core_catalog/bindings/math.lm2#L27617):**

  ```lm2
  math.linear\cglm\glmc_perlin_vec4(input_point)
  ```

  **C implementation:** [noise.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fnoise.c&lang=en#line-13)

  Source: [noise.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fnoise.h&lang=en#line-18) · [LMX adapter: math.lm2:27612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27612) · [noise.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fnoise.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e69031dee91cbd60).

  <a id="reading-method-capi_e69031dee91cbd60"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_plane_normalize`](../../docs/core_catalog/bindings/math.lm2#L27602)

  **Call shape [`glmc_plane_normalize`](../../docs/core_catalog/bindings/math.lm2#L27602):**

  ```lm2
  math.linear\cglm\glmc_plane_normalize(input_plane)
  ```

  **C implementation:** [plane.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fplane.c&lang=en#line-13)

  Source: [plane.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fplane.h&lang=en#line-18) · [LMX adapter: math.lm2:27598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27598) · [plane.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fplane.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_645713e6caca3aec).

  <a id="reading-method-capi_645713e6caca3aec"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

<a id="family-iv2"></a>
### Two-component integer vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v` | Input vectors of 2 integer components (`ivec2`); array `clamp` modifies it in place, while `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |

- [`math.linear\glmc_ivec2`](../../docs/core_catalog/bindings/math.lm2#L14125)

  **Call shape [`glmc_ivec2`](../../docs/core_catalog/bindings/math.lm2#L14125):**

  ```lm2
  math.linear\cglm\glmc_ivec2(input_v input_dest)
  ```

  **C implementation:** [ivec2.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-13)

  Source: [ivec2.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-18) · [LMX adapter: math.lm2:14119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14119) · [ivec2.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3576f0132ca2bb9f).

  <a id="reading-method-capi_3576f0132ca2bb9f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec2_abs`](../../docs/core_catalog/bindings/math.lm2#L10253)

  **Call shape [`glmc_ivec2_abs`](../../docs/core_catalog/bindings/math.lm2#L10253):**

  ```lm2
  math.linear\cglm\glmc_ivec2_abs(input_v input_dest)
  ```

  **C implementation:** [ivec2.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-247)

  Source: [ivec2.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-174) · [LMX adapter: math.lm2:10248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10248) · [ivec2.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-247)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d55e468118e34cff).

  <a id="reading-method-capi_d55e468118e34cff"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec2_add`](../../docs/core_catalog/bindings/math.lm2#L9895)

  **Call shape [`glmc_ivec2_add`](../../docs/core_catalog/bindings/math.lm2#L9895):**

  ```lm2
  math.linear\cglm\glmc_ivec2_add(input_a input_b input_dest)
  ```

  **C implementation:** [ivec2.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-49)

  Source: [ivec2.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-42) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9889) · [ivec2.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1ab54451e7562a4b).

  <a id="reading-method-capi_1ab54451e7562a4b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L9902)

  **Call shape [`glmc_ivec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L9902):**

  ```lm2
  math.linear\cglm\glmc_ivec2_addadd(input_a input_b input_dest)
  ```

  **C implementation:** [ivec2.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-103)

  Source: [ivec2.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-78) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9889) · [ivec2.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-103)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a528898006187eac).

  <a id="reading-method-capi_a528898006187eac"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec2_addadds`](../../docs/core_catalog/bindings/math.lm2#L14233)

  **Call shape [`glmc_ivec2_addadds`](../../docs/core_catalog/bindings/math.lm2#L14233):**

  ```lm2
  math.linear\cglm\glmc_ivec2_addadds(input_a input_s input_dest)
  ```

  **C implementation:** [ivec2.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-109)

  Source: [ivec2.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-82) · [LMX adapter: math.lm2:14225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14225) · [ivec2.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-109)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3a805e16a8dc64e6).

  <a id="reading-method-capi_3a805e16a8dc64e6"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec2_adds`](../../docs/core_catalog/bindings/math.lm2#L14328)

  **Call shape [`glmc_ivec2_adds`](../../docs/core_catalog/bindings/math.lm2#L14328):**

  ```lm2
  math.linear\cglm\glmc_ivec2_adds(input_v input_s input_dest)
  ```

  **C implementation:** [ivec2.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-55)

  Source: [ivec2.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-46) · [LMX adapter: math.lm2:14320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14320) · [ivec2.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-55)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_babc113dc48b4529).

  <a id="reading-method-capi_babc113dc48b4529"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L9909)

  **Call shape [`glmc_ivec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L9909):**

  ```lm2
  math.linear\cglm\glmc_ivec2_addsub(input_a input_b input_dest)
  ```

  **C implementation:** [ivec2.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-163)

  Source: [ivec2.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-118) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9889) · [ivec2.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-163)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e168ed610d12d603).

  <a id="reading-method-capi_e168ed610d12d603"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec2_addsubs`](../../docs/core_catalog/bindings/math.lm2#L14240)

  **Call shape [`glmc_ivec2_addsubs`](../../docs/core_catalog/bindings/math.lm2#L14240):**

  ```lm2
  math.linear\cglm\glmc_ivec2_addsubs(input_a input_s input_dest)
  ```

  **C implementation:** [ivec2.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-169)

  Source: [ivec2.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-122) · [LMX adapter: math.lm2:14225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14225) · [ivec2.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-169)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4356fd1aa81b7912).

  <a id="reading-method-capi_4356fd1aa81b7912"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L14212)

  **Call shape [`glmc_ivec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L14212):**

  ```lm2
  math.linear\cglm\glmc_ivec2_clamp(input_v input_minVal input_maxVal)
  ```

  **C implementation:** [ivec2.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-241)

  Source: [ivec2.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-170) · [LMX adapter: math.lm2:14205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14205) · [ivec2.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-241)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dfb8bed2a459d16c).

  <a id="reading-method-capi_dfb8bed2a459d16c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec2_copy`](../../docs/core_catalog/bindings/math.lm2#L10152)

  **Call shape [`glmc_ivec2_copy`](../../docs/core_catalog/bindings/math.lm2#L10152):**

  ```lm2
  math.linear\cglm\glmc_ivec2_copy(input_a input_dest)
  ```

  **C implementation:** [ivec2.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-19)

  Source: [ivec2.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-22) · [LMX adapter: math.lm2:10147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10147) · [ivec2.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2b0452525d1e9530).

  <a id="reading-method-capi_2b0452525d1e9530"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec2_cross`](../../docs/core_catalog/bindings/math.lm2#L10198)

  **Call shape [`glmc_ivec2_cross`](../../docs/core_catalog/bindings/math.lm2#L10198):**

  ```lm2
  math.linear\cglm\glmc_ivec2_cross(input_a input_b)
  ```

  **C implementation:** [ivec2.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-43)

  Source: [ivec2.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-38) · [LMX adapter: math.lm2:10192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10192) · [ivec2.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fbbb56b82b5ca25a).

  <a id="reading-method-capi_fbbb56b82b5ca25a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec2_distance`](../../docs/core_catalog/bindings/math.lm2#L10180)

  **Call shape [`glmc_ivec2_distance`](../../docs/core_catalog/bindings/math.lm2#L10180):**

  ```lm2
  math.linear\cglm\glmc_ivec2_distance(input_a input_b)
  ```

  **C implementation:** [ivec2.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-205)

  Source: [ivec2.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-146) · [LMX adapter: math.lm2:10174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10174) · [ivec2.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-205)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_71ab03db3c8b656a).

  <a id="reading-method-capi_71ab03db3c8b656a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L10204)

  **Call shape [`glmc_ivec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L10204):**

  ```lm2
  math.linear\cglm\glmc_ivec2_distance2(input_a input_b)
  ```

  **C implementation:** [ivec2.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-199)

  Source: [ivec2.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-142) · [LMX adapter: math.lm2:10192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10192) · [ivec2.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-199)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6a5095be24a74af4).

  <a id="reading-method-capi_6a5095be24a74af4"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec2_div`](../../docs/core_catalog/bindings/math.lm2#L9916)

  **Call shape [`glmc_ivec2_div`](../../docs/core_catalog/bindings/math.lm2#L9916):**

  ```lm2
  math.linear\cglm\glmc_ivec2_div(input_a input_b input_dest)
  ```

  **C implementation:** [ivec2.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-85)

  Source: [ivec2.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-66) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9889) · [ivec2.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-85)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a412f23ffb41bec9).

  <a id="reading-method-capi_a412f23ffb41bec9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec2_divs`](../../docs/core_catalog/bindings/math.lm2#L14335)

  **Call shape [`glmc_ivec2_divs`](../../docs/core_catalog/bindings/math.lm2#L14335):**

  ```lm2
  math.linear\cglm\glmc_ivec2_divs(input_v input_s input_dest)
  ```

  **C implementation:** [ivec2.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-91)

  Source: [ivec2.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-70) · [LMX adapter: math.lm2:14320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14320) · [ivec2.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-91)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_43772c6189d0009e).

  <a id="reading-method-capi_43772c6189d0009e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec2_dot`](../../docs/core_catalog/bindings/math.lm2#L10210)

  **Call shape [`glmc_ivec2_dot`](../../docs/core_catalog/bindings/math.lm2#L10210):**

  ```lm2
  math.linear\cglm\glmc_ivec2_dot(input_a input_b)
  ```

  **C implementation:** [ivec2.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-37)

  Source: [ivec2.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-34) · [LMX adapter: math.lm2:10192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10192) · [ivec2.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0a11f7057f3dfaf7).

  <a id="reading-method-capi_0a11f7057f3dfaf7"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec2_eq`](../../docs/core_catalog/bindings/math.lm2#L14183)

  **Call shape [`glmc_ivec2_eq`](../../docs/core_catalog/bindings/math.lm2#L14183):**

  ```lm2
  math.linear\cglm\glmc_ivec2_eq(input_v input_val)
  ```

  <a id="worked-capi_09a70b963da21ddf"></a>
  **LMX example · `glmc_ivec2_eq`**

  Record the answer from `glmc_ivec2_eq` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool math.linear\cglm\glmc_ivec2_eq(v val)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [ivec2.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-217)

  Source: [ivec2.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-154) · [LMX adapter: math.lm2:14176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14176) · [ivec2.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-217)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_09a70b963da21ddf).

  <a id="reading-method-capi_09a70b963da21ddf"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L10244)

  **Call shape [`glmc_ivec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L10244):**

  ```lm2
  math.linear\cglm\glmc_ivec2_eqv(input_a input_b)
  ```

  **C implementation:** [ivec2.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-223)

  Source: [ivec2.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-158) · [LMX adapter: math.lm2:10238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10238) · [ivec2.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-223)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7bbb2fd05117b197).

  <a id="reading-method-capi_7bbb2fd05117b197"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec2_fill`](../../docs/core_catalog/bindings/math.lm2#L14193)

  **Call shape [`glmc_ivec2_fill`](../../docs/core_catalog/bindings/math.lm2#L14193):**

  ```lm2
  math.linear\cglm\glmc_ivec2_fill(input_v input_val)
  ```

  **C implementation:** [ivec2.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-211)

  Source: [ivec2.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-150) · [LMX adapter: math.lm2:14187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14187) · [ivec2.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-211)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5a36c387655fea4b).

  <a id="reading-method-capi_5a36c387655fea4b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L9923)

  **Call shape [`glmc_ivec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L9923):**

  ```lm2
  math.linear\cglm\glmc_ivec2_maxadd(input_a input_b input_dest)
  ```

  **C implementation:** [ivec2.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-139)

  Source: [ivec2.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-102) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9889) · [ivec2.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-139)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ad00ac80fa2464cf).

  <a id="reading-method-capi_ad00ac80fa2464cf"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L9930)

  **Call shape [`glmc_ivec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L9930):**

  ```lm2
  math.linear\cglm\glmc_ivec2_maxsub(input_a input_b input_dest)
  ```

  **C implementation:** [ivec2.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-187)

  Source: [ivec2.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-134) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9889) · [ivec2.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-187)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e753552450b7f593).

  <a id="reading-method-capi_e753552450b7f593"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L9937)

  **Call shape [`glmc_ivec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L9937):**

  ```lm2
  math.linear\cglm\glmc_ivec2_maxv(input_a input_b input_dest)
  ```

  **C implementation:** [ivec2.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-229)

  Source: [ivec2.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-162) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9889) · [ivec2.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-229)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9fd49e79cbcee66b).

  <a id="reading-method-capi_9fd49e79cbcee66b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L9944)

  **Call shape [`glmc_ivec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L9944):**

  ```lm2
  math.linear\cglm\glmc_ivec2_minadd(input_a input_b input_dest)
  ```

  **C implementation:** [ivec2.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-145)

  Source: [ivec2.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-106) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9889) · [ivec2.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-145)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_50918c695c74112b).

  <a id="reading-method-capi_50918c695c74112b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L9951)

  **Call shape [`glmc_ivec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L9951):**

  ```lm2
  math.linear\cglm\glmc_ivec2_minsub(input_a input_b input_dest)
  ```

  **C implementation:** [ivec2.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-193)

  Source: [ivec2.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-138) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9889) · [ivec2.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-193)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d16c6f151bd010fe).

  <a id="reading-method-capi_d16c6f151bd010fe"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec2_minv`](../../docs/core_catalog/bindings/math.lm2#L9958)

  **Call shape [`glmc_ivec2_minv`](../../docs/core_catalog/bindings/math.lm2#L9958):**

  ```lm2
  math.linear\cglm\glmc_ivec2_minv(input_a input_b input_dest)
  ```

  **C implementation:** [ivec2.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-235)

  Source: [ivec2.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-166) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9889) · [ivec2.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-235)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_78d3662cb3e7d1e7).

  <a id="reading-method-capi_78d3662cb3e7d1e7"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec2_mod`](../../docs/core_catalog/bindings/math.lm2#L9965)

  **Call shape [`glmc_ivec2_mod`](../../docs/core_catalog/bindings/math.lm2#L9965):**

  ```lm2
  math.linear\cglm\glmc_ivec2_mod(input_a input_b input_dest)
  ```

  **C implementation:** [ivec2.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-97)

  Source: [ivec2.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-74) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9889) · [ivec2.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-97)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_687dbca255f7c05c).

  <a id="reading-method-capi_687dbca255f7c05c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec2_mul`](../../docs/core_catalog/bindings/math.lm2#L9972)

  **Call shape [`glmc_ivec2_mul`](../../docs/core_catalog/bindings/math.lm2#L9972):**

  ```lm2
  math.linear\cglm\glmc_ivec2_mul(input_a input_b input_dest)
  ```

  **C implementation:** [ivec2.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-73)

  Source: [ivec2.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-58) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9889) · [ivec2.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-73)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8e37b18a27fafa0d).

  <a id="reading-method-capi_8e37b18a27fafa0d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L9979)

  **Call shape [`glmc_ivec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L9979):**

  ```lm2
  math.linear\cglm\glmc_ivec2_muladd(input_a input_b input_dest)
  ```

  **C implementation:** [ivec2.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-127)

  Source: [ivec2.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-94) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9889) · [ivec2.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-127)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_44243c0fe9a4bf62).

  <a id="reading-method-capi_44243c0fe9a4bf62"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L14247)

  **Call shape [`glmc_ivec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L14247):**

  ```lm2
  math.linear\cglm\glmc_ivec2_muladds(input_a input_s input_dest)
  ```

  **C implementation:** [ivec2.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-133)

  Source: [ivec2.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-98) · [LMX adapter: math.lm2:14225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14225) · [ivec2.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-133)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3a1d81c3e19af272).

  <a id="reading-method-capi_3a1d81c3e19af272"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L9986)

  **Call shape [`glmc_ivec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L9986):**

  ```lm2
  math.linear\cglm\glmc_ivec2_mulsub(input_a input_b input_dest)
  ```

  **C implementation:** [ivec2.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-175)

  Source: [ivec2.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-126) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9889) · [ivec2.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-175)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c50e93389c9fe350).

  <a id="reading-method-capi_c50e93389c9fe350"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L14254)

  **Call shape [`glmc_ivec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L14254):**

  ```lm2
  math.linear\cglm\glmc_ivec2_mulsubs(input_a input_s input_dest)
  ```

  **C implementation:** [ivec2.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-181)

  Source: [ivec2.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-130) · [LMX adapter: math.lm2:14225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14225) · [ivec2.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-181)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_04ec580c81e71b6f).

  <a id="reading-method-capi_04ec580c81e71b6f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec2_one`](../../docs/core_catalog/bindings/math.lm2#L10268)

  **Call shape [`glmc_ivec2_one`](../../docs/core_catalog/bindings/math.lm2#L10268):**

  ```lm2
  math.linear\cglm\glmc_ivec2_one(input_v)
  ```

  **C implementation:** [ivec2.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-31)

  Source: [ivec2.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-30) · [LMX adapter: math.lm2:10264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10264) · [ivec2.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9df4fda28fc7a112).

  <a id="reading-method-capi_9df4fda28fc7a112"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec2_scale`](../../docs/core_catalog/bindings/math.lm2#L14342)

  **Call shape [`glmc_ivec2_scale`](../../docs/core_catalog/bindings/math.lm2#L14342):**

  ```lm2
  math.linear\cglm\glmc_ivec2_scale(input_v input_s input_dest)
  ```

  **C implementation:** [ivec2.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-79)

  Source: [ivec2.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-62) · [LMX adapter: math.lm2:14320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14320) · [ivec2.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-79)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0b31b50be5a24512).

  <a id="reading-method-capi_0b31b50be5a24512"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec2_sub`](../../docs/core_catalog/bindings/math.lm2#L9993)

  **Call shape [`glmc_ivec2_sub`](../../docs/core_catalog/bindings/math.lm2#L9993):**

  ```lm2
  math.linear\cglm\glmc_ivec2_sub(input_a input_b input_dest)
  ```

  **C implementation:** [ivec2.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-61)

  Source: [ivec2.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-50) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9889) · [ivec2.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-61)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_42c86441f86433d2).

  <a id="reading-method-capi_42c86441f86433d2"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L10000)

  **Call shape [`glmc_ivec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L10000):**

  ```lm2
  math.linear\cglm\glmc_ivec2_subadd(input_a input_b input_dest)
  ```

  **C implementation:** [ivec2.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-115)

  Source: [ivec2.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-86) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9889) · [ivec2.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-115)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b3ef6c71d77fde14).

  <a id="reading-method-capi_b3ef6c71d77fde14"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec2_subadds`](../../docs/core_catalog/bindings/math.lm2#L14261)

  **Call shape [`glmc_ivec2_subadds`](../../docs/core_catalog/bindings/math.lm2#L14261):**

  ```lm2
  math.linear\cglm\glmc_ivec2_subadds(input_a input_s input_dest)
  ```

  **C implementation:** [ivec2.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-121)

  Source: [ivec2.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-90) · [LMX adapter: math.lm2:14225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14225) · [ivec2.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-121)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cf7a6f32eadc4b6f).

  <a id="reading-method-capi_cf7a6f32eadc4b6f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec2_subs`](../../docs/core_catalog/bindings/math.lm2#L14349)

  **Call shape [`glmc_ivec2_subs`](../../docs/core_catalog/bindings/math.lm2#L14349):**

  ```lm2
  math.linear\cglm\glmc_ivec2_subs(input_v input_s input_dest)
  ```

  **C implementation:** [ivec2.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-67)

  Source: [ivec2.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-54) · [LMX adapter: math.lm2:14320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14320) · [ivec2.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-67)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ce9299716175229c).

  <a id="reading-method-capi_ce9299716175229c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L10007)

  **Call shape [`glmc_ivec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L10007):**

  ```lm2
  math.linear\cglm\glmc_ivec2_subsub(input_a input_b input_dest)
  ```

  **C implementation:** [ivec2.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-151)

  Source: [ivec2.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-110) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9889) · [ivec2.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-151)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dbe9948c65600d0d).

  <a id="reading-method-capi_dbe9948c65600d0d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec2_subsubs`](../../docs/core_catalog/bindings/math.lm2#L14268)

  **Call shape [`glmc_ivec2_subsubs`](../../docs/core_catalog/bindings/math.lm2#L14268):**

  ```lm2
  math.linear\cglm\glmc_ivec2_subsubs(input_a input_s input_dest)
  ```

  **C implementation:** [ivec2.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-157)

  Source: [ivec2.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-114) · [LMX adapter: math.lm2:14225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14225) · [ivec2.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-157)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_42064c2f8f629c6d).

  <a id="reading-method-capi_42064c2f8f629c6d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec2_zero`](../../docs/core_catalog/bindings/math.lm2#L10273)

  **Call shape [`glmc_ivec2_zero`](../../docs/core_catalog/bindings/math.lm2#L10273):**

  ```lm2
  math.linear\cglm\glmc_ivec2_zero(input_v)
  ```

  **C implementation:** [ivec2.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-25)

  Source: [ivec2.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=en#line-26) · [LMX adapter: math.lm2:10264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10264) · [ivec2.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_192575bb476ce63d).

  <a id="reading-method-capi_192575bb476ce63d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

<a id="family-iv3"></a>
### Three-component integer vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v` | Input vectors of 3 integer components (`ivec3`); array `clamp` modifies it in place, while `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |

- [`math.linear\glmc_ivec3`](../../docs/core_catalog/bindings/math.lm2#L15168)

  **Call shape [`glmc_ivec3`](../../docs/core_catalog/bindings/math.lm2#L15168):**

  ```lm2
  math.linear\cglm\glmc_ivec3(input_v4 input_dest)
  ```

  **C implementation:** [ivec3.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-13)

  Source: [ivec3.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-18) · [LMX adapter: math.lm2:15162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15162) · [ivec3.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bf30f2aedd91cc91).

  <a id="reading-method-capi_bf30f2aedd91cc91"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec3_abs`](../../docs/core_catalog/bindings/math.lm2#L10836)

  **Call shape [`glmc_ivec3_abs`](../../docs/core_catalog/bindings/math.lm2#L10836):**

  ```lm2
  math.linear\cglm\glmc_ivec3_abs(input_v input_dest)
  ```

  **C implementation:** [ivec3.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-253)

  Source: [ivec3.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-178) · [LMX adapter: math.lm2:10831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10831) · [ivec3.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-253)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a19e0878de403715).

  <a id="reading-method-capi_a19e0878de403715"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec3_add`](../../docs/core_catalog/bindings/math.lm2#L10492)

  **Call shape [`glmc_ivec3_add`](../../docs/core_catalog/bindings/math.lm2#L10492):**

  ```lm2
  math.linear\cglm\glmc_ivec3_add(input_a input_b input_dest)
  ```

  **C implementation:** [ivec3.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-55)

  Source: [ivec3.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-46) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10486) · [ivec3.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-55)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_975d2b8b0562b89a).

  <a id="reading-method-capi_975d2b8b0562b89a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L10499)

  **Call shape [`glmc_ivec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L10499):**

  ```lm2
  math.linear\cglm\glmc_ivec3_addadd(input_a input_b input_dest)
  ```

  **C implementation:** [ivec3.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-109)

  Source: [ivec3.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-82) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10486) · [ivec3.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-109)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fc408b31670c778b).

  <a id="reading-method-capi_fc408b31670c778b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec3_addadds`](../../docs/core_catalog/bindings/math.lm2#L14632)

  **Call shape [`glmc_ivec3_addadds`](../../docs/core_catalog/bindings/math.lm2#L14632):**

  ```lm2
  math.linear\cglm\glmc_ivec3_addadds(input_a input_s input_dest)
  ```

  **C implementation:** [ivec3.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-115)

  Source: [ivec3.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-86) · [LMX adapter: math.lm2:14624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14624) · [ivec3.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-115)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f88c7af71091c735).

  <a id="reading-method-capi_f88c7af71091c735"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec3_adds`](../../docs/core_catalog/bindings/math.lm2#L14727)

  **Call shape [`glmc_ivec3_adds`](../../docs/core_catalog/bindings/math.lm2#L14727):**

  ```lm2
  math.linear\cglm\glmc_ivec3_adds(input_v input_s input_dest)
  ```

  **C implementation:** [ivec3.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-61)

  Source: [ivec3.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-50) · [LMX adapter: math.lm2:14719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14719) · [ivec3.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-61)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_89e1308c5787e03d).

  <a id="reading-method-capi_89e1308c5787e03d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L10506)

  **Call shape [`glmc_ivec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L10506):**

  ```lm2
  math.linear\cglm\glmc_ivec3_addsub(input_a input_b input_dest)
  ```

  **C implementation:** [ivec3.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-169)

  Source: [ivec3.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-122) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10486) · [ivec3.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-169)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1ff91cd5cbdba079).

  <a id="reading-method-capi_1ff91cd5cbdba079"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec3_addsubs`](../../docs/core_catalog/bindings/math.lm2#L14639)

  **Call shape [`glmc_ivec3_addsubs`](../../docs/core_catalog/bindings/math.lm2#L14639):**

  ```lm2
  math.linear\cglm\glmc_ivec3_addsubs(input_a input_s input_dest)
  ```

  **C implementation:** [ivec3.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-175)

  Source: [ivec3.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-126) · [LMX adapter: math.lm2:14624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14624) · [ivec3.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-175)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_857c00745ed7905f).

  <a id="reading-method-capi_857c00745ed7905f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L14611)

  **Call shape [`glmc_ivec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L14611):**

  ```lm2
  math.linear\cglm\glmc_ivec3_clamp(input_v input_minVal input_maxVal)
  ```

  **C implementation:** [ivec3.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-247)

  Source: [ivec3.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-174) · [LMX adapter: math.lm2:14604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14604) · [ivec3.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-247)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b040a82fadc870c9).

  <a id="reading-method-capi_b040a82fadc870c9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec3_copy`](../../docs/core_catalog/bindings/math.lm2#L10749)

  **Call shape [`glmc_ivec3_copy`](../../docs/core_catalog/bindings/math.lm2#L10749):**

  ```lm2
  math.linear\cglm\glmc_ivec3_copy(input_a input_dest)
  ```

  **C implementation:** [ivec3.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-19)

  Source: [ivec3.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-22) · [LMX adapter: math.lm2:10744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10744) · [ivec3.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c175f46baf4f098e).

  <a id="reading-method-capi_c175f46baf4f098e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec3_distance`](../../docs/core_catalog/bindings/math.lm2#L10777)

  **Call shape [`glmc_ivec3_distance`](../../docs/core_catalog/bindings/math.lm2#L10777):**

  ```lm2
  math.linear\cglm\glmc_ivec3_distance(input_a input_b)
  ```

  **C implementation:** [ivec3.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-211)

  Source: [ivec3.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-150) · [LMX adapter: math.lm2:10771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10771) · [ivec3.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-211)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_054b03383c263e24).

  <a id="reading-method-capi_054b03383c263e24"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L10795)

  **Call shape [`glmc_ivec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L10795):**

  ```lm2
  math.linear\cglm\glmc_ivec3_distance2(input_a input_b)
  ```

  **C implementation:** [ivec3.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-205)

  Source: [ivec3.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-146) · [LMX adapter: math.lm2:10789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10789) · [ivec3.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-205)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_118ece7ee49763d2).

  <a id="reading-method-capi_118ece7ee49763d2"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec3_div`](../../docs/core_catalog/bindings/math.lm2#L10513)

  **Call shape [`glmc_ivec3_div`](../../docs/core_catalog/bindings/math.lm2#L10513):**

  ```lm2
  math.linear\cglm\glmc_ivec3_div(input_a input_b input_dest)
  ```

  **C implementation:** [ivec3.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-91)

  Source: [ivec3.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-70) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10486) · [ivec3.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-91)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0ba6b32f5ba50d05).

  <a id="reading-method-capi_0ba6b32f5ba50d05"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec3_divs`](../../docs/core_catalog/bindings/math.lm2#L14734)

  **Call shape [`glmc_ivec3_divs`](../../docs/core_catalog/bindings/math.lm2#L14734):**

  ```lm2
  math.linear\cglm\glmc_ivec3_divs(input_v input_s input_dest)
  ```

  **C implementation:** [ivec3.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-97)

  Source: [ivec3.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-74) · [LMX adapter: math.lm2:14719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14719) · [ivec3.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-97)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9cd8ee1332be8fbf).

  <a id="reading-method-capi_9cd8ee1332be8fbf"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec3_dot`](../../docs/core_catalog/bindings/math.lm2#L10801)

  **Call shape [`glmc_ivec3_dot`](../../docs/core_catalog/bindings/math.lm2#L10801):**

  ```lm2
  math.linear\cglm\glmc_ivec3_dot(input_a input_b)
  ```

  **C implementation:** [ivec3.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-37)

  Source: [ivec3.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-34) · [LMX adapter: math.lm2:10789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10789) · [ivec3.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_40e3466e2606ff50).

  <a id="reading-method-capi_40e3466e2606ff50"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec3_eq`](../../docs/core_catalog/bindings/math.lm2#L14582)

  **Call shape [`glmc_ivec3_eq`](../../docs/core_catalog/bindings/math.lm2#L14582):**

  ```lm2
  math.linear\cglm\glmc_ivec3_eq(input_v input_val)
  ```

  <a id="worked-capi_ed783f401765a040"></a>
  **LMX example · `glmc_ivec3_eq`**

  Record the answer from `glmc_ivec3_eq` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool math.linear\cglm\glmc_ivec3_eq(v val)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [ivec3.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-223)

  Source: [ivec3.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-158) · [LMX adapter: math.lm2:14575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14575) · [ivec3.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-223)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ed783f401765a040).

  <a id="reading-method-capi_ed783f401765a040"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L10827)

  **Call shape [`glmc_ivec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L10827):**

  ```lm2
  math.linear\cglm\glmc_ivec3_eqv(input_a input_b)
  ```

  **C implementation:** [ivec3.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-229)

  Source: [ivec3.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-162) · [LMX adapter: math.lm2:10821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10821) · [ivec3.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-229)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_93e9306bf3527819).

  <a id="reading-method-capi_93e9306bf3527819"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec3_fill`](../../docs/core_catalog/bindings/math.lm2#L14592)

  **Call shape [`glmc_ivec3_fill`](../../docs/core_catalog/bindings/math.lm2#L14592):**

  ```lm2
  math.linear\cglm\glmc_ivec3_fill(input_v input_val)
  ```

  **C implementation:** [ivec3.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-217)

  Source: [ivec3.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-154) · [LMX adapter: math.lm2:14586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14586) · [ivec3.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-217)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ae7dceca7dc077a7).

  <a id="reading-method-capi_ae7dceca7dc077a7"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L10520)

  **Call shape [`glmc_ivec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L10520):**

  ```lm2
  math.linear\cglm\glmc_ivec3_maxadd(input_a input_b input_dest)
  ```

  **C implementation:** [ivec3.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-145)

  Source: [ivec3.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-106) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10486) · [ivec3.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-145)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_874ce32cc45400ae).

  <a id="reading-method-capi_874ce32cc45400ae"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L10527)

  **Call shape [`glmc_ivec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L10527):**

  ```lm2
  math.linear\cglm\glmc_ivec3_maxsub(input_a input_b input_dest)
  ```

  **C implementation:** [ivec3.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-193)

  Source: [ivec3.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-138) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10486) · [ivec3.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-193)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_acf6bc59a1705f02).

  <a id="reading-method-capi_acf6bc59a1705f02"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L10534)

  **Call shape [`glmc_ivec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L10534):**

  ```lm2
  math.linear\cglm\glmc_ivec3_maxv(input_a input_b input_dest)
  ```

  **C implementation:** [ivec3.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-235)

  Source: [ivec3.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-166) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10486) · [ivec3.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-235)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a2fdf2cb61f8d1bb).

  <a id="reading-method-capi_a2fdf2cb61f8d1bb"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L10541)

  **Call shape [`glmc_ivec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L10541):**

  ```lm2
  math.linear\cglm\glmc_ivec3_minadd(input_a input_b input_dest)
  ```

  **C implementation:** [ivec3.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-151)

  Source: [ivec3.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-110) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10486) · [ivec3.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-151)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cdbee92e52260a32).

  <a id="reading-method-capi_cdbee92e52260a32"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L10548)

  **Call shape [`glmc_ivec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L10548):**

  ```lm2
  math.linear\cglm\glmc_ivec3_minsub(input_a input_b input_dest)
  ```

  **C implementation:** [ivec3.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-199)

  Source: [ivec3.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-142) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10486) · [ivec3.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-199)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_789cce10f3086f6b).

  <a id="reading-method-capi_789cce10f3086f6b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec3_minv`](../../docs/core_catalog/bindings/math.lm2#L10555)

  **Call shape [`glmc_ivec3_minv`](../../docs/core_catalog/bindings/math.lm2#L10555):**

  ```lm2
  math.linear\cglm\glmc_ivec3_minv(input_a input_b input_dest)
  ```

  **C implementation:** [ivec3.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-241)

  Source: [ivec3.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-170) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10486) · [ivec3.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-241)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_24281669ad275f8e).

  <a id="reading-method-capi_24281669ad275f8e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec3_mod`](../../docs/core_catalog/bindings/math.lm2#L10562)

  **Call shape [`glmc_ivec3_mod`](../../docs/core_catalog/bindings/math.lm2#L10562):**

  ```lm2
  math.linear\cglm\glmc_ivec3_mod(input_a input_b input_dest)
  ```

  **C implementation:** [ivec3.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-103)

  Source: [ivec3.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-78) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10486) · [ivec3.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-103)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_66794f4ee0835a7b).

  <a id="reading-method-capi_66794f4ee0835a7b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec3_mul`](../../docs/core_catalog/bindings/math.lm2#L10569)

  **Call shape [`glmc_ivec3_mul`](../../docs/core_catalog/bindings/math.lm2#L10569):**

  ```lm2
  math.linear\cglm\glmc_ivec3_mul(input_a input_b input_dest)
  ```

  **C implementation:** [ivec3.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-79)

  Source: [ivec3.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-62) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10486) · [ivec3.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-79)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a77ef5b1d4d26054).

  <a id="reading-method-capi_a77ef5b1d4d26054"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L10576)

  **Call shape [`glmc_ivec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L10576):**

  ```lm2
  math.linear\cglm\glmc_ivec3_muladd(input_a input_b input_dest)
  ```

  **C implementation:** [ivec3.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-133)

  Source: [ivec3.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-98) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10486) · [ivec3.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-133)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a083294e67d27342).

  <a id="reading-method-capi_a083294e67d27342"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L14646)

  **Call shape [`glmc_ivec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L14646):**

  ```lm2
  math.linear\cglm\glmc_ivec3_muladds(input_a input_s input_dest)
  ```

  **C implementation:** [ivec3.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-139)

  Source: [ivec3.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-102) · [LMX adapter: math.lm2:14624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14624) · [ivec3.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-139)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_40f6e24fa7024c12).

  <a id="reading-method-capi_40f6e24fa7024c12"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L10583)

  **Call shape [`glmc_ivec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L10583):**

  ```lm2
  math.linear\cglm\glmc_ivec3_mulsub(input_a input_b input_dest)
  ```

  **C implementation:** [ivec3.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-181)

  Source: [ivec3.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-130) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10486) · [ivec3.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-181)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_70311950b7bc525b).

  <a id="reading-method-capi_70311950b7bc525b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L14653)

  **Call shape [`glmc_ivec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L14653):**

  ```lm2
  math.linear\cglm\glmc_ivec3_mulsubs(input_a input_s input_dest)
  ```

  **C implementation:** [ivec3.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-187)

  Source: [ivec3.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-134) · [LMX adapter: math.lm2:14624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14624) · [ivec3.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-187)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_45371c57a0ee03e1).

  <a id="reading-method-capi_45371c57a0ee03e1"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec3_norm`](../../docs/core_catalog/bindings/math.lm2#L10852)

  **Call shape [`glmc_ivec3_norm`](../../docs/core_catalog/bindings/math.lm2#L10852):**

  ```lm2
  math.linear\cglm\glmc_ivec3_norm(input_v)
  ```

  **C implementation:** [ivec3.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-49)

  Source: [ivec3.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-42) · [LMX adapter: math.lm2:10847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10847) · [ivec3.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_01b2d0f907de55a9).

  <a id="reading-method-capi_01b2d0f907de55a9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L10857)

  **Call shape [`glmc_ivec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L10857):**

  ```lm2
  math.linear\cglm\glmc_ivec3_norm2(input_v)
  ```

  **C implementation:** [ivec3.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-43)

  Source: [ivec3.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-38) · [LMX adapter: math.lm2:10847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10847) · [ivec3.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_45dfcf5322541159).

  <a id="reading-method-capi_45dfcf5322541159"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec3_one`](../../docs/core_catalog/bindings/math.lm2#L10879)

  **Call shape [`glmc_ivec3_one`](../../docs/core_catalog/bindings/math.lm2#L10879):**

  ```lm2
  math.linear\cglm\glmc_ivec3_one(input_v)
  ```

  **C implementation:** [ivec3.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-31)

  Source: [ivec3.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-30) · [LMX adapter: math.lm2:10875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10875) · [ivec3.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8ba3350c8dfe2733).

  <a id="reading-method-capi_8ba3350c8dfe2733"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec3_scale`](../../docs/core_catalog/bindings/math.lm2#L14741)

  **Call shape [`glmc_ivec3_scale`](../../docs/core_catalog/bindings/math.lm2#L14741):**

  ```lm2
  math.linear\cglm\glmc_ivec3_scale(input_v input_s input_dest)
  ```

  **C implementation:** [ivec3.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-85)

  Source: [ivec3.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-66) · [LMX adapter: math.lm2:14719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14719) · [ivec3.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-85)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_020f08b8a04faaa4).

  <a id="reading-method-capi_020f08b8a04faaa4"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec3_sub`](../../docs/core_catalog/bindings/math.lm2#L10590)

  **Call shape [`glmc_ivec3_sub`](../../docs/core_catalog/bindings/math.lm2#L10590):**

  ```lm2
  math.linear\cglm\glmc_ivec3_sub(input_a input_b input_dest)
  ```

  **C implementation:** [ivec3.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-67)

  Source: [ivec3.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-54) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10486) · [ivec3.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-67)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_aba4bd1f70cb5514).

  <a id="reading-method-capi_aba4bd1f70cb5514"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L10597)

  **Call shape [`glmc_ivec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L10597):**

  ```lm2
  math.linear\cglm\glmc_ivec3_subadd(input_a input_b input_dest)
  ```

  **C implementation:** [ivec3.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-121)

  Source: [ivec3.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-90) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10486) · [ivec3.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-121)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_da6a880d0573ae67).

  <a id="reading-method-capi_da6a880d0573ae67"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec3_subadds`](../../docs/core_catalog/bindings/math.lm2#L14660)

  **Call shape [`glmc_ivec3_subadds`](../../docs/core_catalog/bindings/math.lm2#L14660):**

  ```lm2
  math.linear\cglm\glmc_ivec3_subadds(input_a input_s input_dest)
  ```

  **C implementation:** [ivec3.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-127)

  Source: [ivec3.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-94) · [LMX adapter: math.lm2:14624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14624) · [ivec3.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-127)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_735acdab41879243).

  <a id="reading-method-capi_735acdab41879243"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec3_subs`](../../docs/core_catalog/bindings/math.lm2#L14748)

  **Call shape [`glmc_ivec3_subs`](../../docs/core_catalog/bindings/math.lm2#L14748):**

  ```lm2
  math.linear\cglm\glmc_ivec3_subs(input_v input_s input_dest)
  ```

  **C implementation:** [ivec3.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-73)

  Source: [ivec3.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-58) · [LMX adapter: math.lm2:14719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14719) · [ivec3.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-73)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b80592886a17545a).

  <a id="reading-method-capi_b80592886a17545a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L10604)

  **Call shape [`glmc_ivec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L10604):**

  ```lm2
  math.linear\cglm\glmc_ivec3_subsub(input_a input_b input_dest)
  ```

  **C implementation:** [ivec3.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-157)

  Source: [ivec3.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-114) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10486) · [ivec3.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-157)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6b5579cbc35b197a).

  <a id="reading-method-capi_6b5579cbc35b197a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec3_subsubs`](../../docs/core_catalog/bindings/math.lm2#L14667)

  **Call shape [`glmc_ivec3_subsubs`](../../docs/core_catalog/bindings/math.lm2#L14667):**

  ```lm2
  math.linear\cglm\glmc_ivec3_subsubs(input_a input_s input_dest)
  ```

  **C implementation:** [ivec3.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-163)

  Source: [ivec3.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-118) · [LMX adapter: math.lm2:14624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14624) · [ivec3.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-163)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d56d3ba7fa25ae74).

  <a id="reading-method-capi_d56d3ba7fa25ae74"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec3_zero`](../../docs/core_catalog/bindings/math.lm2#L10884)

  **Call shape [`glmc_ivec3_zero`](../../docs/core_catalog/bindings/math.lm2#L10884):**

  ```lm2
  math.linear\cglm\glmc_ivec3_zero(input_v)
  ```

  **C implementation:** [ivec3.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-25)

  Source: [ivec3.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=en#line-26) · [LMX adapter: math.lm2:10875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10875) · [ivec3.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8c68680b09ca3b93).

  <a id="reading-method-capi_8c68680b09ca3b93"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

<a id="family-iv4"></a>
### Four-component integer vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v` | Input vectors of 4 integer components (`ivec4`); array `clamp` modifies it in place, while `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |

- [`math.linear\glmc_ivec4`](../../docs/core_catalog/bindings/math.lm2#L14793)

  **Call shape [`glmc_ivec4`](../../docs/core_catalog/bindings/math.lm2#L14793):**

  ```lm2
  math.linear\cglm\glmc_ivec4(input_v3 input_last input_dest)
  ```

  **C implementation:** [ivec4.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-13)

  Source: [ivec4.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-18) · [LMX adapter: math.lm2:14785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14785) · [ivec4.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1d34a2ed0bbdc76d).

  <a id="reading-method-capi_1d34a2ed0bbdc76d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec4_abs`](../../docs/core_catalog/bindings/math.lm2#L11389)

  **Call shape [`glmc_ivec4_abs`](../../docs/core_catalog/bindings/math.lm2#L11389):**

  ```lm2
  math.linear\cglm\glmc_ivec4_abs(input_v input_dest)
  ```

  **C implementation:** [ivec4.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-199)

  Source: [ivec4.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-142) · [LMX adapter: math.lm2:11384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11384) · [ivec4.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-199)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_882bf0b660bbc1c2).

  <a id="reading-method-capi_882bf0b660bbc1c2"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec4_add`](../../docs/core_catalog/bindings/math.lm2#L11110)

  **Call shape [`glmc_ivec4_add`](../../docs/core_catalog/bindings/math.lm2#L11110):**

  ```lm2
  math.linear\cglm\glmc_ivec4_add(input_a input_b input_dest)
  ```

  **C implementation:** [ivec4.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-37)

  Source: [ivec4.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-34) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11104) · [ivec4.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2f3b6a62ecedd1ba).

  <a id="reading-method-capi_2f3b6a62ecedd1ba"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L11117)

  **Call shape [`glmc_ivec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L11117):**

  ```lm2
  math.linear\cglm\glmc_ivec4_addadd(input_a input_b input_dest)
  ```

  **C implementation:** [ivec4.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-73)

  Source: [ivec4.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-58) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11104) · [ivec4.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-73)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_030d7f7913440b89).

  <a id="reading-method-capi_030d7f7913440b89"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec4_addadds`](../../docs/core_catalog/bindings/math.lm2#L15024)

  **Call shape [`glmc_ivec4_addadds`](../../docs/core_catalog/bindings/math.lm2#L15024):**

  ```lm2
  math.linear\cglm\glmc_ivec4_addadds(input_a input_s input_dest)
  ```

  **C implementation:** [ivec4.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-79)

  Source: [ivec4.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-62) · [LMX adapter: math.lm2:15016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15016) · [ivec4.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-79)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ef295c9b9b84cd7a).

  <a id="reading-method-capi_ef295c9b9b84cd7a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec4_adds`](../../docs/core_catalog/bindings/math.lm2#L15119)

  **Call shape [`glmc_ivec4_adds`](../../docs/core_catalog/bindings/math.lm2#L15119):**

  ```lm2
  math.linear\cglm\glmc_ivec4_adds(input_v input_s input_dest)
  ```

  **C implementation:** [ivec4.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-43)

  Source: [ivec4.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-38) · [LMX adapter: math.lm2:15111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15111) · [ivec4.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_153c5f6b365a27bd).

  <a id="reading-method-capi_153c5f6b365a27bd"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L11124)

  **Call shape [`glmc_ivec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L11124):**

  ```lm2
  math.linear\cglm\glmc_ivec4_addsub(input_a input_b input_dest)
  ```

  **C implementation:** [ivec4.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-133)

  Source: [ivec4.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-98) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11104) · [ivec4.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-133)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2a9ae7217f3ea68f).

  <a id="reading-method-capi_2a9ae7217f3ea68f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec4_addsubs`](../../docs/core_catalog/bindings/math.lm2#L15031)

  **Call shape [`glmc_ivec4_addsubs`](../../docs/core_catalog/bindings/math.lm2#L15031):**

  ```lm2
  math.linear\cglm\glmc_ivec4_addsubs(input_a input_s input_dest)
  ```

  **C implementation:** [ivec4.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-139)

  Source: [ivec4.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-102) · [LMX adapter: math.lm2:15016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15016) · [ivec4.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-139)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_614f9db691f15b12).

  <a id="reading-method-capi_614f9db691f15b12"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L15003)

  **Call shape [`glmc_ivec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L15003):**

  ```lm2
  math.linear\cglm\glmc_ivec4_clamp(input_v input_minVal input_maxVal)
  ```

  **C implementation:** [ivec4.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-193)

  Source: [ivec4.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-138) · [LMX adapter: math.lm2:14996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14996) · [ivec4.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-193)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_eb127e570c3cdf3e).

  <a id="reading-method-capi_eb127e570c3cdf3e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec4_copy`](../../docs/core_catalog/bindings/math.lm2#L11337)

  **Call shape [`glmc_ivec4_copy`](../../docs/core_catalog/bindings/math.lm2#L11337):**

  ```lm2
  math.linear\cglm\glmc_ivec4_copy(input_a input_dest)
  ```

  **C implementation:** [ivec4.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-19)

  Source: [ivec4.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-22) · [LMX adapter: math.lm2:11332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11332) · [ivec4.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4c90df8eb8f464b1).

  <a id="reading-method-capi_4c90df8eb8f464b1"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec4_distance`](../../docs/core_catalog/bindings/math.lm2#L11354)

  **Call shape [`glmc_ivec4_distance`](../../docs/core_catalog/bindings/math.lm2#L11354):**

  ```lm2
  math.linear\cglm\glmc_ivec4_distance(input_a input_b)
  ```

  **C implementation:** [ivec4.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-175)

  Source: [ivec4.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-126) · [LMX adapter: math.lm2:11348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11348) · [ivec4.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-175)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4522a13add486dbb).

  <a id="reading-method-capi_4522a13add486dbb"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L11372)

  **Call shape [`glmc_ivec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L11372):**

  ```lm2
  math.linear\cglm\glmc_ivec4_distance2(input_a input_b)
  ```

  **C implementation:** [ivec4.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-169)

  Source: [ivec4.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-122) · [LMX adapter: math.lm2:11366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11366) · [ivec4.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-169)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fad8944a682d792d).

  <a id="reading-method-capi_fad8944a682d792d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L11131)

  **Call shape [`glmc_ivec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L11131):**

  ```lm2
  math.linear\cglm\glmc_ivec4_maxadd(input_a input_b input_dest)
  ```

  **C implementation:** [ivec4.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-109)

  Source: [ivec4.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-82) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11104) · [ivec4.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-109)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a6e1dd664e13fcd0).

  <a id="reading-method-capi_a6e1dd664e13fcd0"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L11138)

  **Call shape [`glmc_ivec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L11138):**

  ```lm2
  math.linear\cglm\glmc_ivec4_maxsub(input_a input_b input_dest)
  ```

  **C implementation:** [ivec4.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-157)

  Source: [ivec4.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-114) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11104) · [ivec4.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-157)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f7817c3c703aa7ef).

  <a id="reading-method-capi_f7817c3c703aa7ef"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L11145)

  **Call shape [`glmc_ivec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L11145):**

  ```lm2
  math.linear\cglm\glmc_ivec4_maxv(input_a input_b input_dest)
  ```

  **C implementation:** [ivec4.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-181)

  Source: [ivec4.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-130) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11104) · [ivec4.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-181)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c49201ae03a05c30).

  <a id="reading-method-capi_c49201ae03a05c30"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L11152)

  **Call shape [`glmc_ivec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L11152):**

  ```lm2
  math.linear\cglm\glmc_ivec4_minadd(input_a input_b input_dest)
  ```

  **C implementation:** [ivec4.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-115)

  Source: [ivec4.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-86) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11104) · [ivec4.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-115)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_418497449a5a38d2).

  <a id="reading-method-capi_418497449a5a38d2"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L11159)

  **Call shape [`glmc_ivec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L11159):**

  ```lm2
  math.linear\cglm\glmc_ivec4_minsub(input_a input_b input_dest)
  ```

  **C implementation:** [ivec4.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-163)

  Source: [ivec4.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-118) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11104) · [ivec4.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-163)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_864f2d962c6beb8d).

  <a id="reading-method-capi_864f2d962c6beb8d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec4_minv`](../../docs/core_catalog/bindings/math.lm2#L11166)

  **Call shape [`glmc_ivec4_minv`](../../docs/core_catalog/bindings/math.lm2#L11166):**

  ```lm2
  math.linear\cglm\glmc_ivec4_minv(input_a input_b input_dest)
  ```

  **C implementation:** [ivec4.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-187)

  Source: [ivec4.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-134) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11104) · [ivec4.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-187)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3565a6ad25ad59ff).

  <a id="reading-method-capi_3565a6ad25ad59ff"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec4_mul`](../../docs/core_catalog/bindings/math.lm2#L11173)

  **Call shape [`glmc_ivec4_mul`](../../docs/core_catalog/bindings/math.lm2#L11173):**

  ```lm2
  math.linear\cglm\glmc_ivec4_mul(input_a input_b input_dest)
  ```

  **C implementation:** [ivec4.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-61)

  Source: [ivec4.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-50) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11104) · [ivec4.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-61)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4cade4ea3c759903).

  <a id="reading-method-capi_4cade4ea3c759903"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L11180)

  **Call shape [`glmc_ivec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L11180):**

  ```lm2
  math.linear\cglm\glmc_ivec4_muladd(input_a input_b input_dest)
  ```

  **C implementation:** [ivec4.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-97)

  Source: [ivec4.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-74) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11104) · [ivec4.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-97)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_88dbfe435a6f20b4).

  <a id="reading-method-capi_88dbfe435a6f20b4"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L15038)

  **Call shape [`glmc_ivec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L15038):**

  ```lm2
  math.linear\cglm\glmc_ivec4_muladds(input_a input_s input_dest)
  ```

  **C implementation:** [ivec4.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-103)

  Source: [ivec4.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-78) · [LMX adapter: math.lm2:15016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15016) · [ivec4.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-103)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_87cfb58129fc5239).

  <a id="reading-method-capi_87cfb58129fc5239"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L11187)

  **Call shape [`glmc_ivec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L11187):**

  ```lm2
  math.linear\cglm\glmc_ivec4_mulsub(input_a input_b input_dest)
  ```

  **C implementation:** [ivec4.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-145)

  Source: [ivec4.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-106) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11104) · [ivec4.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-145)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b4936d8c663a8328).

  <a id="reading-method-capi_b4936d8c663a8328"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L15045)

  **Call shape [`glmc_ivec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L15045):**

  ```lm2
  math.linear\cglm\glmc_ivec4_mulsubs(input_a input_s input_dest)
  ```

  **C implementation:** [ivec4.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-151)

  Source: [ivec4.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-110) · [LMX adapter: math.lm2:15016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15016) · [ivec4.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-151)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3e8a5cdbbd0d1469).

  <a id="reading-method-capi_3e8a5cdbbd0d1469"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec4_one`](../../docs/core_catalog/bindings/math.lm2#L11404)

  **Call shape [`glmc_ivec4_one`](../../docs/core_catalog/bindings/math.lm2#L11404):**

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

  Source: [ivec4.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-30) · [LMX adapter: math.lm2:11400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11400) · [ivec4.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a16091969862dda3).

  <a id="reading-method-capi_a16091969862dda3"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec4_scale`](../../docs/core_catalog/bindings/math.lm2#L15126)

  **Call shape [`glmc_ivec4_scale`](../../docs/core_catalog/bindings/math.lm2#L15126):**

  ```lm2
  math.linear\cglm\glmc_ivec4_scale(input_v input_s input_dest)
  ```

  **C implementation:** [ivec4.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-67)

  Source: [ivec4.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-54) · [LMX adapter: math.lm2:15111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15111) · [ivec4.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-67)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d813951daf31790a).

  <a id="reading-method-capi_d813951daf31790a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec4_sub`](../../docs/core_catalog/bindings/math.lm2#L11194)

  **Call shape [`glmc_ivec4_sub`](../../docs/core_catalog/bindings/math.lm2#L11194):**

  ```lm2
  math.linear\cglm\glmc_ivec4_sub(input_a input_b input_dest)
  ```

  **C implementation:** [ivec4.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-49)

  Source: [ivec4.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-42) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11104) · [ivec4.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_81348f32155f6576).

  <a id="reading-method-capi_81348f32155f6576"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L11201)

  **Call shape [`glmc_ivec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L11201):**

  ```lm2
  math.linear\cglm\glmc_ivec4_subadd(input_a input_b input_dest)
  ```

  **C implementation:** [ivec4.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-85)

  Source: [ivec4.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-66) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11104) · [ivec4.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-85)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f9d3640db81003a9).

  <a id="reading-method-capi_f9d3640db81003a9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec4_subadds`](../../docs/core_catalog/bindings/math.lm2#L15052)

  **Call shape [`glmc_ivec4_subadds`](../../docs/core_catalog/bindings/math.lm2#L15052):**

  ```lm2
  math.linear\cglm\glmc_ivec4_subadds(input_a input_s input_dest)
  ```

  **C implementation:** [ivec4.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-91)

  Source: [ivec4.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-70) · [LMX adapter: math.lm2:15016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15016) · [ivec4.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-91)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0a4e60a0e34b8751).

  <a id="reading-method-capi_0a4e60a0e34b8751"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec4_subs`](../../docs/core_catalog/bindings/math.lm2#L15133)

  **Call shape [`glmc_ivec4_subs`](../../docs/core_catalog/bindings/math.lm2#L15133):**

  ```lm2
  math.linear\cglm\glmc_ivec4_subs(input_v input_s input_dest)
  ```

  **C implementation:** [ivec4.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-55)

  Source: [ivec4.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-46) · [LMX adapter: math.lm2:15111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15111) · [ivec4.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-55)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b640f0726a4b9a1d).

  <a id="reading-method-capi_b640f0726a4b9a1d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L11208)

  **Call shape [`glmc_ivec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L11208):**

  ```lm2
  math.linear\cglm\glmc_ivec4_subsub(input_a input_b input_dest)
  ```

  **C implementation:** [ivec4.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-121)

  Source: [ivec4.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-90) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11104) · [ivec4.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-121)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a75214a68e984407).

  <a id="reading-method-capi_a75214a68e984407"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec4_subsubs`](../../docs/core_catalog/bindings/math.lm2#L15059)

  **Call shape [`glmc_ivec4_subsubs`](../../docs/core_catalog/bindings/math.lm2#L15059):**

  ```lm2
  math.linear\cglm\glmc_ivec4_subsubs(input_a input_s input_dest)
  ```

  **C implementation:** [ivec4.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-127)

  Source: [ivec4.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-94) · [LMX adapter: math.lm2:15016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15016) · [ivec4.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-127)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_344bf07e22e40624).

  <a id="reading-method-capi_344bf07e22e40624"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ivec4_zero`](../../docs/core_catalog/bindings/math.lm2#L11409)

  **Call shape [`glmc_ivec4_zero`](../../docs/core_catalog/bindings/math.lm2#L11409):**

  ```lm2
  math.linear\cglm\glmc_ivec4_zero(input_v)
  ```

  **C implementation:** [ivec4.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-25)

  Source: [ivec4.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=en#line-26) · [LMX adapter: math.lm2:11400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11400) · [ivec4.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0ec3518ba1f6d458).

  <a id="reading-method-capi_0ec3518ba1f6d458"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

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

- [`math.linear\glmc_perlin_vec2`](../../docs/core_catalog/bindings/math.lm2#L24659)

  **Call shape [`glmc_perlin_vec2`](../../docs/core_catalog/bindings/math.lm2#L24659):**

  ```lm2
  math.linear\cglm\glmc_perlin_vec2(input_point)
  ```

  **C implementation:** [noise.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fnoise.c&lang=en#line-25)

  Source: [noise.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fnoise.h&lang=en#line-26) · [LMX adapter: math.lm2:24654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24654) · [noise.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fnoise.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f81ffb214847ae2b).

  <a id="reading-method-capi_f81ffb214847ae2b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2`](../../docs/core_catalog/bindings/math.lm2#L13926)

  **Call shape [`glmc_vec2`](../../docs/core_catalog/bindings/math.lm2#L13926):**

  ```lm2
  math.linear\cglm\glmc_vec2(input_v input_dest)
  ```

  **C implementation:** [vec2.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-13)

  Source: [vec2.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-18) · [LMX adapter: math.lm2:13920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13920) · [vec2.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0c34cc367c21567f).

  <a id="reading-method-capi_0c34cc367c21567f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_abs`](../../docs/core_catalog/bindings/math.lm2#L24675)

  **Call shape [`glmc_vec2_abs`](../../docs/core_catalog/bindings/math.lm2#L24675):**

  ```lm2
  math.linear\cglm\glmc_vec2_abs(input_v input_dest)
  ```

  **C implementation:** [vec2.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-272)

  Source: [vec2.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-190) · [LMX adapter: math.lm2:24670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24670) · [vec2.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-272)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2a05319e13d68044).

  <a id="reading-method-capi_2a05319e13d68044"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_add`](../../docs/core_catalog/bindings/math.lm2#L24221)

  **Call shape [`glmc_vec2_add`](../../docs/core_catalog/bindings/math.lm2#L24221):**

  ```lm2
  math.linear\cglm\glmc_vec2_add(input_a input_b input_dest)
  ```

  **C implementation:** [vec2.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-79)

  Source: [vec2.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-62) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24215) · [vec2.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-79)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2fd38ae187f5663e).

  <a id="reading-method-capi_2fd38ae187f5663e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L24228)

  **Call shape [`glmc_vec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L24228):**

  ```lm2
  math.linear\cglm\glmc_vec2_addadd(input_a input_b input_dest)
  ```

  **C implementation:** [vec2.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-133)

  Source: [vec2.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-98) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24215) · [vec2.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-133)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a5e92c438a92e0d4).

  <a id="reading-method-capi_a5e92c438a92e0d4"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_adds`](../../docs/core_catalog/bindings/math.lm2#L19585)

  **Call shape [`glmc_vec2_adds`](../../docs/core_catalog/bindings/math.lm2#L19585):**

  ```lm2
  math.linear\cglm\glmc_vec2_adds(input_v input_s input_dest)
  ```

  **C implementation:** [vec2.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-85)

  Source: [vec2.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-66) · [LMX adapter: math.lm2:19577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19577) · [vec2.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-85)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_74bbd3a26d4a44a1).

  <a id="reading-method-capi_74bbd3a26d4a44a1"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L24235)

  **Call shape [`glmc_vec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L24235):**

  ```lm2
  math.linear\cglm\glmc_vec2_addsub(input_a input_b input_dest)
  ```

  **C implementation:** [vec2.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-175)

  Source: [vec2.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-126) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24215) · [vec2.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-175)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3913b4c3806e8efa).

  <a id="reading-method-capi_3913b4c3806e8efa"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_center`](../../docs/core_catalog/bindings/math.lm2#L24242)

  **Call shape [`glmc_vec2_center`](../../docs/core_catalog/bindings/math.lm2#L24242):**

  ```lm2
  math.linear\cglm\glmc_vec2_center(input_a input_b input_dest)
  ```

  **C implementation:** [vec2.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-236)

  Source: [vec2.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-166) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24215) · [vec2.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-236)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e211504239fccafd).

  <a id="reading-method-capi_e211504239fccafd"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L19489)

  **Call shape [`glmc_vec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L19489):**

  ```lm2
  math.linear\cglm\glmc_vec2_clamp(input_v input_minval input_maxval)
  ```

  **C implementation:** [vec2.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-266)

  Source: [vec2.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-186) · [LMX adapter: math.lm2:19482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19482) · [vec2.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-266)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2f7cd18e464e63f4).

  <a id="reading-method-capi_2f7cd18e464e63f4"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_complex_conjugate`](../../docs/core_catalog/bindings/math.lm2#L24508)

  **Call shape [`glmc_vec2_complex_conjugate`](../../docs/core_catalog/bindings/math.lm2#L24508):**

  ```lm2
  math.linear\cglm\glmc_vec2_complex_conjugate(input_a input_dest)
  ```

  **C implementation:** [vec2.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-338)

  Source: [vec2.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-234) · [LMX adapter: math.lm2:24503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24503) · [vec2.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-338)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1a225652db4f68d2).

  <a id="reading-method-capi_1a225652db4f68d2"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_complex_div`](../../docs/core_catalog/bindings/math.lm2#L24249)

  **Call shape [`glmc_vec2_complex_div`](../../docs/core_catalog/bindings/math.lm2#L24249):**

  ```lm2
  math.linear\cglm\glmc_vec2_complex_div(input_a input_b input_dest)
  ```

  **C implementation:** [vec2.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-332)

  Source: [vec2.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-230) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24215) · [vec2.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-332)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4518f75d83fb3edf).

  <a id="reading-method-capi_4518f75d83fb3edf"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_complex_mul`](../../docs/core_catalog/bindings/math.lm2#L24256)

  **Call shape [`glmc_vec2_complex_mul`](../../docs/core_catalog/bindings/math.lm2#L24256):**

  ```lm2
  math.linear\cglm\glmc_vec2_complex_mul(input_a input_b input_dest)
  ```

  **C implementation:** [vec2.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-326)

  Source: [vec2.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-226) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24215) · [vec2.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-326)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2852f235d3b70fd6).

  <a id="reading-method-capi_2852f235d3b70fd6"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_copy`](../../docs/core_catalog/bindings/math.lm2#L24514)

  **Call shape [`glmc_vec2_copy`](../../docs/core_catalog/bindings/math.lm2#L24514):**

  ```lm2
  math.linear\cglm\glmc_vec2_copy(input_a input_dest)
  ```

  **C implementation:** [vec2.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-37)

  Source: [vec2.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-34) · [LMX adapter: math.lm2:24503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24503) · [vec2.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fc16b3e07fc39a9b).

  <a id="reading-method-capi_fc16b3e07fc39a9b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_cross`](../../docs/core_catalog/bindings/math.lm2#L24556)

  **Call shape [`glmc_vec2_cross`](../../docs/core_catalog/bindings/math.lm2#L24556):**

  ```lm2
  math.linear\cglm\glmc_vec2_cross(input_a input_b)
  ```

  **C implementation:** [vec2.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-61)

  Source: [vec2.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-50) · [LMX adapter: math.lm2:24550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24550) · [vec2.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-61)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_121f0363d438f6f3).

  <a id="reading-method-capi_121f0363d438f6f3"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_distance`](../../docs/core_catalog/bindings/math.lm2#L24562)

  **Call shape [`glmc_vec2_distance`](../../docs/core_catalog/bindings/math.lm2#L24562):**

  ```lm2
  math.linear\cglm\glmc_vec2_distance(input_a input_b)
  ```

  **C implementation:** [vec2.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-248)

  Source: [vec2.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-174) · [LMX adapter: math.lm2:24550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24550) · [vec2.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-248)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6882403304de91a8).

  <a id="reading-method-capi_6882403304de91a8"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L24568)

  **Call shape [`glmc_vec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L24568):**

  ```lm2
  math.linear\cglm\glmc_vec2_distance2(input_a input_b)
  ```

  **C implementation:** [vec2.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-242)

  Source: [vec2.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-170) · [LMX adapter: math.lm2:24550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24550) · [vec2.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-242)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_759c65595ad584f8).

  <a id="reading-method-capi_759c65595ad584f8"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_div`](../../docs/core_catalog/bindings/math.lm2#L24263)

  **Call shape [`glmc_vec2_div`](../../docs/core_catalog/bindings/math.lm2#L24263):**

  ```lm2
  math.linear\cglm\glmc_vec2_div(input_a input_b input_dest)
  ```

  **C implementation:** [vec2.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-121)

  Source: [vec2.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-90) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24215) · [vec2.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-121)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3c36fcda683ce77f).

  <a id="reading-method-capi_3c36fcda683ce77f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_divs`](../../docs/core_catalog/bindings/math.lm2#L19592)

  **Call shape [`glmc_vec2_divs`](../../docs/core_catalog/bindings/math.lm2#L19592):**

  ```lm2
  math.linear\cglm\glmc_vec2_divs(input_v input_s input_dest)
  ```

  **C implementation:** [vec2.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-127)

  Source: [vec2.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-94) · [LMX adapter: math.lm2:19577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19577) · [vec2.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-127)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_97b8af3e6854c6c1).

  <a id="reading-method-capi_97b8af3e6854c6c1"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_dot`](../../docs/core_catalog/bindings/math.lm2#L24574)

  **Call shape [`glmc_vec2_dot`](../../docs/core_catalog/bindings/math.lm2#L24574):**

  ```lm2
  math.linear\cglm\glmc_vec2_dot(input_a input_b)
  ```

  **C implementation:** [vec2.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-55)

  Source: [vec2.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-46) · [LMX adapter: math.lm2:24550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24550) · [vec2.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-55)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4a3acce88a41dbd1).

  <a id="reading-method-capi_4a3acce88a41dbd1"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_eq`](../../docs/core_catalog/bindings/math.lm2#L19460)

  **Call shape [`glmc_vec2_eq`](../../docs/core_catalog/bindings/math.lm2#L19460):**

  ```lm2
  math.linear\cglm\glmc_vec2_eq(input_v input_val)
  ```

  <a id="worked-capi_7e47bcd0f6d7fcf0"></a>
  **LMX example · `glmc_vec2_eq`**

  Record the answer from `glmc_vec2_eq` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool math.linear\cglm\glmc_vec2_eq(v val)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [vec2.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-25)

  Source: [vec2.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-26) · [LMX adapter: math.lm2:19453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19453) · [vec2.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7e47bcd0f6d7fcf0).

  <a id="reading-method-capi_7e47bcd0f6d7fcf0"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L24616)

  **Call shape [`glmc_vec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L24616):**

  ```lm2
  math.linear\cglm\glmc_vec2_eqv(input_a input_b)
  ```

  **C implementation:** [vec2.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-31)

  Source: [vec2.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-30) · [LMX adapter: math.lm2:24610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24610) · [vec2.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8d2c5dedc608d6b0).

  <a id="reading-method-capi_8d2c5dedc608d6b0"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_fill`](../../docs/core_catalog/bindings/math.lm2#L19470)

  **Call shape [`glmc_vec2_fill`](../../docs/core_catalog/bindings/math.lm2#L19470):**

  ```lm2
  math.linear\cglm\glmc_vec2_fill(input_v input_val)
  ```

  **C implementation:** [vec2.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-19)

  Source: [vec2.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-22) · [LMX adapter: math.lm2:19464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19464) · [vec2.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f8b21a25ccfacd10).

  <a id="reading-method-capi_f8b21a25ccfacd10"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_floor`](../../docs/core_catalog/bindings/math.lm2#L24681)

  **Call shape [`glmc_vec2_floor`](../../docs/core_catalog/bindings/math.lm2#L24681):**

  ```lm2
  math.linear\cglm\glmc_vec2_floor(input_v input_dest)
  ```

  **C implementation:** [vec2.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-284)

  Source: [vec2.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-198) · [LMX adapter: math.lm2:24670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24670) · [vec2.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-284)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_02490a3f4aaa6185).

  <a id="reading-method-capi_02490a3f4aaa6185"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_fract`](../../docs/core_catalog/bindings/math.lm2#L24687)

  **Call shape [`glmc_vec2_fract`](../../docs/core_catalog/bindings/math.lm2#L24687):**

  ```lm2
  math.linear\cglm\glmc_vec2_fract(input_v input_dest)
  ```

  **C implementation:** [vec2.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-278)

  Source: [vec2.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-194) · [LMX adapter: math.lm2:24670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24670) · [vec2.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-278)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9cf4a89d71ad2b1b).

  <a id="reading-method-capi_9cf4a89d71ad2b1b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_lerp`](../../docs/core_catalog/bindings/math.lm2#L19726)

  **Call shape [`glmc_vec2_lerp`](../../docs/core_catalog/bindings/math.lm2#L19726):**

  ```lm2
  math.linear\cglm\glmc_vec2_lerp(input_from input_to input_t input_dest)
  ```

  **C implementation:** [vec2.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-320)

  Source: [vec2.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-210) · [LMX adapter: math.lm2:19717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19717) · [vec2.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-320)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_79c08a76d785325a).

  <a id="reading-method-capi_79c08a76d785325a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_make`](../../docs/core_catalog/bindings/math.lm2#L12972)

  **Call shape [`glmc_vec2_make`](../../docs/core_catalog/bindings/math.lm2#L12972):**

  ```lm2
  math.linear\cglm\glmc_vec2_make(input_src input_dest)
  ```

  **C implementation:** [vec2.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-344)

  Source: [vec2.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-238) · [LMX adapter: math.lm2:12966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12966) · [vec2.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-344)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4e00c95d7519d9de).

  <a id="reading-method-capi_4e00c95d7519d9de"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L24270)

  **Call shape [`glmc_vec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L24270):**

  ```lm2
  math.linear\cglm\glmc_vec2_maxadd(input_a input_b input_dest)
  ```

  **C implementation:** [vec2.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-157)

  Source: [vec2.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-114) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24215) · [vec2.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-157)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_177a3b6e1ec05b6d).

  <a id="reading-method-capi_177a3b6e1ec05b6d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L24277)

  **Call shape [`glmc_vec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L24277):**

  ```lm2
  math.linear\cglm\glmc_vec2_maxsub(input_a input_b input_dest)
  ```

  **C implementation:** [vec2.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-193)

  Source: [vec2.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-138) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24215) · [vec2.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-193)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3103f2df07b1c82a).

  <a id="reading-method-capi_3103f2df07b1c82a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L24284)

  **Call shape [`glmc_vec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L24284):**

  ```lm2
  math.linear\cglm\glmc_vec2_maxv(input_a input_b input_dest)
  ```

  **C implementation:** [vec2.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-254)

  Source: [vec2.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-178) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24215) · [vec2.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-254)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dcad1a3e98cce583).

  <a id="reading-method-capi_dcad1a3e98cce583"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L24291)

  **Call shape [`glmc_vec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L24291):**

  ```lm2
  math.linear\cglm\glmc_vec2_minadd(input_a input_b input_dest)
  ```

  **C implementation:** [vec2.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-163)

  Source: [vec2.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-118) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24215) · [vec2.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-163)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_13246bbd7b6fcaae).

  <a id="reading-method-capi_13246bbd7b6fcaae"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L24298)

  **Call shape [`glmc_vec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L24298):**

  ```lm2
  math.linear\cglm\glmc_vec2_minsub(input_a input_b input_dest)
  ```

  **C implementation:** [vec2.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-199)

  Source: [vec2.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-142) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24215) · [vec2.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-199)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f131d32f6c00ef39).

  <a id="reading-method-capi_f131d32f6c00ef39"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_minv`](../../docs/core_catalog/bindings/math.lm2#L24305)

  **Call shape [`glmc_vec2_minv`](../../docs/core_catalog/bindings/math.lm2#L24305):**

  ```lm2
  math.linear\cglm\glmc_vec2_minv(input_a input_b input_dest)
  ```

  **C implementation:** [vec2.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-260)

  Source: [vec2.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-182) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24215) · [vec2.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-260)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8a4a4987e816e0e6).

  <a id="reading-method-capi_8a4a4987e816e0e6"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_mods`](../../docs/core_catalog/bindings/math.lm2#L19599)

  **Call shape [`glmc_vec2_mods`](../../docs/core_catalog/bindings/math.lm2#L19599):**

  ```lm2
  math.linear\cglm\glmc_vec2_mods(input_v input_s input_dest)
  ```

  **C implementation:** [vec2.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-290)

  Source: [vec2.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-202) · [LMX adapter: math.lm2:19577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19577) · [vec2.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-290)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8d8644d7ef1471dc).

  <a id="reading-method-capi_8d8644d7ef1471dc"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_mul`](../../docs/core_catalog/bindings/math.lm2#L24312)

  **Call shape [`glmc_vec2_mul`](../../docs/core_catalog/bindings/math.lm2#L24312):**

  ```lm2
  math.linear\cglm\glmc_vec2_mul(input_a input_b input_dest)
  ```

  **C implementation:** [vec2.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-103)

  Source: [vec2.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-78) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24215) · [vec2.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-103)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_45dc4ffd4678f7dc).

  <a id="reading-method-capi_45dc4ffd4678f7dc"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L24319)

  **Call shape [`glmc_vec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L24319):**

  ```lm2
  math.linear\cglm\glmc_vec2_muladd(input_a input_b input_dest)
  ```

  **C implementation:** [vec2.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-145)

  Source: [vec2.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-106) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24215) · [vec2.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-145)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e58b9179cc872d1b).

  <a id="reading-method-capi_e58b9179cc872d1b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L19510)

  **Call shape [`glmc_vec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L19510):**

  ```lm2
  math.linear\cglm\glmc_vec2_muladds(input_a input_s input_dest)
  ```

  **C implementation:** [vec2.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-151)

  Source: [vec2.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-110) · [LMX adapter: math.lm2:19502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19502) · [vec2.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-151)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_285e016cadf3f276).

  <a id="reading-method-capi_285e016cadf3f276"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L24326)

  **Call shape [`glmc_vec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L24326):**

  ```lm2
  math.linear\cglm\glmc_vec2_mulsub(input_a input_b input_dest)
  ```

  **C implementation:** [vec2.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-181)

  Source: [vec2.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-130) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24215) · [vec2.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-181)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4292f767c8ad20c0).

  <a id="reading-method-capi_4292f767c8ad20c0"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L19517)

  **Call shape [`glmc_vec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L19517):**

  ```lm2
  math.linear\cglm\glmc_vec2_mulsubs(input_a input_s input_dest)
  ```

  **C implementation:** [vec2.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-187)

  Source: [vec2.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-134) · [LMX adapter: math.lm2:19502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19502) · [vec2.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-187)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5d9fb0cb38fab667).

  <a id="reading-method-capi_5d9fb0cb38fab667"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_negate`](../../docs/core_catalog/bindings/math.lm2#L24835)

  **Call shape [`glmc_vec2_negate`](../../docs/core_catalog/bindings/math.lm2#L24835):**

  ```lm2
  math.linear\cglm\glmc_vec2_negate(input_v)
  ```

  **C implementation:** [vec2.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-212)

  Source: [vec2.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-150) · [LMX adapter: math.lm2:24831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24831) · [vec2.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-212)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3e07caee11c52755).

  <a id="reading-method-capi_3e07caee11c52755"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_negate_to`](../../docs/core_catalog/bindings/math.lm2#L24693)

  **Call shape [`glmc_vec2_negate_to`](../../docs/core_catalog/bindings/math.lm2#L24693):**

  ```lm2
  math.linear\cglm\glmc_vec2_negate_to(input_v input_dest)
  ```

  **C implementation:** [vec2.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-206)

  Source: [vec2.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-146) · [LMX adapter: math.lm2:24670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24670) · [vec2.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-206)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e7ff280480b619ec).

  <a id="reading-method-capi_e7ff280480b619ec"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L24803)

  **Call shape [`glmc_vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L24803):**

  ```lm2
  math.linear\cglm\glmc_vec2_norm(input_v)
  ```

  **C implementation:** [vec2.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-73)

  Source: [vec2.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-58) · [LMX adapter: math.lm2:24798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24798) · [vec2.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-73)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bf04c6fccce28728).

  <a id="reading-method-capi_bf04c6fccce28728"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_norm2`](../../docs/core_catalog/bindings/math.lm2#L24808)

  **Call shape [`glmc_vec2_norm2`](../../docs/core_catalog/bindings/math.lm2#L24808):**

  ```lm2
  math.linear\cglm\glmc_vec2_norm2(input_v)
  ```

  **C implementation:** [vec2.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-67)

  Source: [vec2.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-54) · [LMX adapter: math.lm2:24798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24798) · [vec2.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-67)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5a6a39aea6a47222).

  <a id="reading-method-capi_5a6a39aea6a47222"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_normalize`](../../docs/core_catalog/bindings/math.lm2#L24840)

  **Call shape [`glmc_vec2_normalize`](../../docs/core_catalog/bindings/math.lm2#L24840):**

  ```lm2
  math.linear\cglm\glmc_vec2_normalize(input_v)
  ```

  **C implementation:** [vec2.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-218)

  Source: [vec2.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-154) · [LMX adapter: math.lm2:24831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24831) · [vec2.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-218)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6896f2647298d69e).

  <a id="reading-method-capi_6896f2647298d69e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L24699)

  **Call shape [`glmc_vec2_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L24699):**

  ```lm2
  math.linear\cglm\glmc_vec2_normalize_to(input_v input_dest)
  ```

  **C implementation:** [vec2.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-224)

  Source: [vec2.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-158) · [LMX adapter: math.lm2:24670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24670) · [vec2.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-224)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_465f3aab8b91a80a).

  <a id="reading-method-capi_465f3aab8b91a80a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_one`](../../docs/core_catalog/bindings/math.lm2#L24845)

  **Call shape [`glmc_vec2_one`](../../docs/core_catalog/bindings/math.lm2#L24845):**

  ```lm2
  math.linear\cglm\glmc_vec2_one(input_v)
  ```

  **C implementation:** [vec2.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-49)

  Source: [vec2.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-42) · [LMX adapter: math.lm2:24831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24831) · [vec2.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fbe942fb33385d46).

  <a id="reading-method-capi_fbe942fb33385d46"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_reflect`](../../docs/core_catalog/bindings/math.lm2#L24758)

  **Call shape [`glmc_vec2_reflect`](../../docs/core_catalog/bindings/math.lm2#L24758):**

  ```lm2
  math.linear\cglm\glmc_vec2_reflect(input_v input_n input_dest)
  ```

  **C implementation:** [vec2.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-350)

  Source: [vec2.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-242) · [LMX adapter: math.lm2:24752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24752) · [vec2.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-350)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c1f4c9bc1889cd59).

  <a id="reading-method-capi_c1f4c9bc1889cd59"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_refract`](../../docs/core_catalog/bindings/math.lm2#L19765)

  **Call shape [`glmc_vec2_refract`](../../docs/core_catalog/bindings/math.lm2#L19765):**

  ```lm2
  math.linear\cglm\glmc_vec2_refract(input_v input_n input_eta input_dest)
  ```

  **C implementation:** [vec2.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-356)

  Source: [vec2.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-246) · [LMX adapter: math.lm2:19755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19755) · [vec2.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-356)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_41fc7240a42f49c9).

  <a id="reading-method-capi_41fc7240a42f49c9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_rotate`](../../docs/core_catalog/bindings/math.lm2#L19565)

  **Call shape [`glmc_vec2_rotate`](../../docs/core_catalog/bindings/math.lm2#L19565):**

  ```lm2
  math.linear\cglm\glmc_vec2_rotate(input_v input_angle input_dest)
  ```

  **C implementation:** [vec2.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-230)

  Source: [vec2.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-162) · [LMX adapter: math.lm2:19557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19557) · [vec2.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-230)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2527410e40a329fd).

  <a id="reading-method-capi_2527410e40a329fd"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L19606)

  **Call shape [`glmc_vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L19606):**

  ```lm2
  math.linear\cglm\glmc_vec2_scale(input_v input_s input_dest)
  ```

  **C implementation:** [vec2.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-109)

  Source: [vec2.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-82) · [LMX adapter: math.lm2:19577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19577) · [vec2.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-109)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a9f22638e04e7272).

  <a id="reading-method-capi_a9f22638e04e7272"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_scale_as`](../../docs/core_catalog/bindings/math.lm2#L19613)

  **Call shape [`glmc_vec2_scale_as`](../../docs/core_catalog/bindings/math.lm2#L19613):**

  ```lm2
  math.linear\cglm\glmc_vec2_scale_as(input_v input_s input_dest)
  ```

  **C implementation:** [vec2.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-115)

  Source: [vec2.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-86) · [LMX adapter: math.lm2:19577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19577) · [vec2.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-115)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bcdc3f07846052a6).

  <a id="reading-method-capi_bcdc3f07846052a6"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_step`](../../docs/core_catalog/bindings/math.lm2#L24642)

  **Call shape [`glmc_vec2_step`](../../docs/core_catalog/bindings/math.lm2#L24642):**

  ```lm2
  math.linear\cglm\glmc_vec2_step(input_edge input_x input_dest)
  ```

  **C implementation:** [vec2.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-296)

  Source: [vec2.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-214) · [LMX adapter: math.lm2:24636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24636) · [vec2.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-296)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_28b6b0ccbd1b62b8).

  <a id="reading-method-capi_28b6b0ccbd1b62b8"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_stepr`](../../docs/core_catalog/bindings/math.lm2#L19545)

  **Call shape [`glmc_vec2_stepr`](../../docs/core_catalog/bindings/math.lm2#L19545):**

  ```lm2
  math.linear\cglm\glmc_vec2_stepr(input_edge input_x input_dest)
  ```

  **C implementation:** [vec2.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-308)

  Source: [vec2.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-222) · [LMX adapter: math.lm2:19537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19537) · [vec2.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-308)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_52753903f860bfbf).

  <a id="reading-method-capi_52753903f860bfbf"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_steps`](../../docs/core_catalog/bindings/math.lm2#L13945)

  **Call shape [`glmc_vec2_steps`](../../docs/core_catalog/bindings/math.lm2#L13945):**

  ```lm2
  math.linear\cglm\glmc_vec2_steps(input_edge input_x input_dest)
  ```

  **C implementation:** [vec2.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-302)

  Source: [vec2.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-218) · [LMX adapter: math.lm2:13938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13938) · [vec2.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-302)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_da6384c760edf75e).

  <a id="reading-method-capi_da6384c760edf75e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L24333)

  **Call shape [`glmc_vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L24333):**

  ```lm2
  math.linear\cglm\glmc_vec2_sub(input_a input_b input_dest)
  ```

  **C implementation:** [vec2.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-91)

  Source: [vec2.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-70) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24215) · [vec2.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-91)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e9fcfda3e5ce8299).

  <a id="reading-method-capi_e9fcfda3e5ce8299"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L24340)

  **Call shape [`glmc_vec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L24340):**

  ```lm2
  math.linear\cglm\glmc_vec2_subadd(input_a input_b input_dest)
  ```

  **C implementation:** [vec2.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-139)

  Source: [vec2.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-102) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24215) · [vec2.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-139)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5548eb5a1184f7d7).

  <a id="reading-method-capi_5548eb5a1184f7d7"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_subs`](../../docs/core_catalog/bindings/math.lm2#L19620)

  **Call shape [`glmc_vec2_subs`](../../docs/core_catalog/bindings/math.lm2#L19620):**

  ```lm2
  math.linear\cglm\glmc_vec2_subs(input_v input_s input_dest)
  ```

  **C implementation:** [vec2.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-97)

  Source: [vec2.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-74) · [LMX adapter: math.lm2:19577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19577) · [vec2.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-97)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6f026e57d76d087d).

  <a id="reading-method-capi_6f026e57d76d087d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L24347)

  **Call shape [`glmc_vec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L24347):**

  ```lm2
  math.linear\cglm\glmc_vec2_subsub(input_a input_b input_dest)
  ```

  **C implementation:** [vec2.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-169)

  Source: [vec2.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-122) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24215) · [vec2.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-169)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4a32e44ac1a8c59f).

  <a id="reading-method-capi_4a32e44ac1a8c59f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_swap`](../../docs/core_catalog/bindings/math.lm2#L24625)

  **Call shape [`glmc_vec2_swap`](../../docs/core_catalog/bindings/math.lm2#L24625):**

  ```lm2
  math.linear\cglm\glmc_vec2_swap(input_a input_b)
  ```

  **C implementation:** [vec2.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-362)

  Source: [vec2.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-250) · [LMX adapter: math.lm2:24620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24620) · [vec2.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-362)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e2d3be265221bb1f).

  <a id="reading-method-capi_e2d3be265221bb1f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_swizzle`](../../docs/core_catalog/bindings/math.lm2#L19681)

  **Call shape [`glmc_vec2_swizzle`](../../docs/core_catalog/bindings/math.lm2#L19681):**

  ```lm2
  math.linear\cglm\glmc_vec2_swizzle(input_v input_mask input_dest)
  ```

  **C implementation:** [vec2.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-314)

  Source: [vec2.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-206) · [LMX adapter: math.lm2:19673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19673) · [vec2.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-314)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8fefd0d0a0efe700).

  <a id="reading-method-capi_8fefd0d0a0efe700"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec2_zero`](../../docs/core_catalog/bindings/math.lm2#L24850)

  **Call shape [`glmc_vec2_zero`](../../docs/core_catalog/bindings/math.lm2#L24850):**

  ```lm2
  math.linear\cglm\glmc_vec2_zero(input_v)
  ```

  **C implementation:** [vec2.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-43)

  Source: [vec2.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=en#line-38) · [LMX adapter: math.lm2:24831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24831) · [vec2.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ce1bba3600930208).

  <a id="reading-method-capi_ce1bba3600930208"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

<a id="family-v3"></a>
### Three-component vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v`, `src` | Input 3-component vectors (`vec3`). Array forms of `normalize` and `clamp` modify the vector in place; `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |
| `from`, `to`, `t` | Interpolation endpoints and parameter `t`; `edge`, `edge0`, `edge1` specify `step`/`smoothstep` thresholds. |
| `n`, `eta` | For reflection, `n` is the normal; for refraction, `eta` is the refractive-index ratio. `angle` is in radians and `axis` specifies the rotation axis. |

- [`math.linear\glmc_perlin_vec3`](../../docs/core_catalog/bindings/math.lm2#L25923)

  **Call shape [`glmc_perlin_vec3`](../../docs/core_catalog/bindings/math.lm2#L25923):**

  ```lm2
  math.linear\cglm\glmc_perlin_vec3(input_point)
  ```

  **C implementation:** [noise.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fnoise.c&lang=en#line-19)

  Source: [noise.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fnoise.h&lang=en#line-22) · [LMX adapter: math.lm2:25918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25918) · [noise.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fnoise.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6642a6691b4c2a2d).

  <a id="reading-method-capi_6642a6691b4c2a2d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3`](../../docs/core_catalog/bindings/math.lm2#L22893)

  DEPRECATED! use _copy, _ucopy versions

  **Call shape [`glmc_vec3`](../../docs/core_catalog/bindings/math.lm2#L22893):**

  ```lm2
  math.linear\cglm\glmc_vec3(input_v4 input_dest)
  ```

  **C implementation:** [vec3.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-13)

  Source: [vec3.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-16) · [LMX adapter: math.lm2:22886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22886) · [vec3.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-26) · [LMX adapter: math.lm2:22886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22886)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ac327a0b915f1933).

  <a id="reading-method-capi_ac327a0b915f1933"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_abs`](../../docs/core_catalog/bindings/math.lm2#L25949)

  **Call shape [`glmc_vec3_abs`](../../docs/core_catalog/bindings/math.lm2#L25949):**

  ```lm2
  math.linear\cglm\glmc_vec3_abs(input_v input_dest)
  ```

  **C implementation:** [vec3.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-435)

  Source: [vec3.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-320) · [LMX adapter: math.lm2:25944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25944) · [vec3.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-435)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_65d1c8d20041d55f).

  <a id="reading-method-capi_65d1c8d20041d55f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_add`](../../docs/core_catalog/bindings/math.lm2#L25410)

  **Call shape [`glmc_vec3_add`](../../docs/core_catalog/bindings/math.lm2#L25410):**

  ```lm2
  math.linear\cglm\glmc_vec3_add(input_a input_b input_dest)
  ```

  **C implementation:** [vec3.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-91)

  Source: [vec3.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-78) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25404) · [vec3.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-91)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0d847aae4f1daf17).

  <a id="reading-method-capi_0d847aae4f1daf17"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L25417)

  **Call shape [`glmc_vec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L25417):**

  ```lm2
  math.linear\cglm\glmc_vec3_addadd(input_a input_b input_dest)
  ```

  **C implementation:** [vec3.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-145)

  Source: [vec3.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-114) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25404) · [vec3.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-145)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3ae07b7a47dc64ac).

  <a id="reading-method-capi_3ae07b7a47dc64ac"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_adds`](../../docs/core_catalog/bindings/math.lm2#L20581)

  **Call shape [`glmc_vec3_adds`](../../docs/core_catalog/bindings/math.lm2#L20581):**

  ```lm2
  math.linear\cglm\glmc_vec3_adds(input_v input_s input_dest)
  ```

  **C implementation:** [vec3.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-97)

  Source: [vec3.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-82) · [LMX adapter: math.lm2:20573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20573) · [vec3.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-97)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3e63b18f88d71543).

  <a id="reading-method-capi_3e63b18f88d71543"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L25424)

  **Call shape [`glmc_vec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L25424):**

  ```lm2
  math.linear\cglm\glmc_vec3_addsub(input_a input_b input_dest)
  ```

  **C implementation:** [vec3.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-187)

  Source: [vec3.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-142) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25404) · [vec3.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-187)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_151bb76620a6e032).

  <a id="reading-method-capi_151bb76620a6e032"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_angle`](../../docs/core_catalog/bindings/math.lm2#L25748)

  **Call shape [`glmc_vec3_angle`](../../docs/core_catalog/bindings/math.lm2#L25748):**

  ```lm2
  math.linear\cglm\glmc_vec3_angle(input_a input_b)
  ```

  **C implementation:** [vec3.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-229)

  Source: [vec3.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-170) · [LMX adapter: math.lm2:25734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25734) · [vec3.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-229)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6749051c4c1c305f).

  <a id="reading-method-capi_6749051c4c1c305f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_broadcast`](../../docs/core_catalog/bindings/math.lm2#L13978)

  **Call shape [`glmc_vec3_broadcast`](../../docs/core_catalog/bindings/math.lm2#L13978):**

  ```lm2
  math.linear\cglm\glmc_vec3_broadcast(input_val input_d)
  ```

  **C implementation:** [vec3.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-357)

  Source: [vec3.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-268) · [LMX adapter: math.lm2:13972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13972) · [vec3.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-357)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1499a4d0efe2aac4).

  <a id="reading-method-capi_1499a4d0efe2aac4"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_center`](../../docs/core_catalog/bindings/math.lm2#L25431)

  **Call shape [`glmc_vec3_center`](../../docs/core_catalog/bindings/math.lm2#L25431):**

  ```lm2
  math.linear\cglm\glmc_vec3_center(input_a input_b input_dest)
  ```

  **C implementation:** [vec3.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-259)

  Source: [vec3.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-190) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25404) · [vec3.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-259)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_10707de985e714e2).

  <a id="reading-method-capi_10707de985e714e2"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L20478)

  **Call shape [`glmc_vec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L20478):**

  ```lm2
  math.linear\cglm\glmc_vec3_clamp(input_v input_minVal input_maxVal)
  ```

  **C implementation:** [vec3.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-289)

  Source: [vec3.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-210) · [LMX adapter: math.lm2:20471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20471) · [vec3.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-289)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_43c023c0de2f1eef).

  <a id="reading-method-capi_43c023c0de2f1eef"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_copy`](../../docs/core_catalog/bindings/math.lm2#L25705)

  **Call shape [`glmc_vec3_copy`](../../docs/core_catalog/bindings/math.lm2#L25705):**

  ```lm2
  math.linear\cglm\glmc_vec3_copy(input_a input_dest)
  ```

  **C implementation:** [vec3.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-19)

  Source: [vec3.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-30) · [LMX adapter: math.lm2:25700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25700) · [vec3.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_096ede779d6b6e99).

  <a id="reading-method-capi_096ede779d6b6e99"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_cross`](../../docs/core_catalog/bindings/math.lm2#L25438)

  **Call shape [`glmc_vec3_cross`](../../docs/core_catalog/bindings/math.lm2#L25438):**

  ```lm2
  math.linear\cglm\glmc_vec3_cross(input_a input_b input_dest)
  ```

  **C implementation:** [vec3.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-43)

  Source: [vec3.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-46) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25404) · [vec3.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_705c7076bc863a23).

  <a id="reading-method-capi_705c7076bc863a23"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_crossn`](../../docs/core_catalog/bindings/math.lm2#L25445)

  **Call shape [`glmc_vec3_crossn`](../../docs/core_catalog/bindings/math.lm2#L25445):**

  ```lm2
  math.linear\cglm\glmc_vec3_crossn(input_a input_b input_dest)
  ```

  **C implementation:** [vec3.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-49)

  Source: [vec3.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-50) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25404) · [vec3.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_73db2624c40f0eb5).

  <a id="reading-method-capi_73db2624c40f0eb5"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_distance`](../../docs/core_catalog/bindings/math.lm2#L25754)

  **Call shape [`glmc_vec3_distance`](../../docs/core_catalog/bindings/math.lm2#L25754):**

  ```lm2
  math.linear\cglm\glmc_vec3_distance(input_a input_b)
  ```

  **C implementation:** [vec3.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-265)

  Source: [vec3.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-198) · [LMX adapter: math.lm2:25734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25734) · [vec3.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-265)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e5ff0d162e217b91).

  <a id="reading-method-capi_e5ff0d162e217b91"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L25760)

  **Call shape [`glmc_vec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L25760):**

  ```lm2
  math.linear\cglm\glmc_vec3_distance2(input_a input_b)
  ```

  **C implementation:** [vec3.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-271)

  Source: [vec3.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-194) · [LMX adapter: math.lm2:25734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25734) · [vec3.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-271)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3145226fd4929151).

  <a id="reading-method-capi_3145226fd4929151"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_div`](../../docs/core_catalog/bindings/math.lm2#L25452)

  **Call shape [`glmc_vec3_div`](../../docs/core_catalog/bindings/math.lm2#L25452):**

  ```lm2
  math.linear\cglm\glmc_vec3_div(input_a input_b input_dest)
  ```

  **C implementation:** [vec3.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-133)

  Source: [vec3.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-106) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25404) · [vec3.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-133)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_36ebd3ce53563a94).

  <a id="reading-method-capi_36ebd3ce53563a94"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_divs`](../../docs/core_catalog/bindings/math.lm2#L20499)

  **Call shape [`glmc_vec3_divs`](../../docs/core_catalog/bindings/math.lm2#L20499):**

  ```lm2
  math.linear\cglm\glmc_vec3_divs(input_a input_s input_dest)
  ```

  **C implementation:** [vec3.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-139)

  Source: [vec3.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-110) · [LMX adapter: math.lm2:20491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20491) · [vec3.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-139)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_659ab190f4f39d1b).

  <a id="reading-method-capi_659ab190f4f39d1b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_dot`](../../docs/core_catalog/bindings/math.lm2#L25766)

  **Call shape [`glmc_vec3_dot`](../../docs/core_catalog/bindings/math.lm2#L25766):**

  ```lm2
  math.linear\cglm\glmc_vec3_dot(input_a input_b)
  ```

  **C implementation:** [vec3.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-37)

  Source: [vec3.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-42) · [LMX adapter: math.lm2:25734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25734) · [vec3.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e856fe4de6ce11ca).

  <a id="reading-method-capi_e856fe4de6ce11ca"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_eq`](../../docs/core_catalog/bindings/math.lm2#L20443)

  **Call shape [`glmc_vec3_eq`](../../docs/core_catalog/bindings/math.lm2#L20443):**

  ```lm2
  math.linear\cglm\glmc_vec3_eq(input_v input_val)
  ```

  **C implementation:** [vec3.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-369)

  Source: [vec3.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-276) · [LMX adapter: math.lm2:20436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20436) · [vec3.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-369)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a05000f42cdedbee).

  <a id="reading-method-capi_a05000f42cdedbee"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_eq_all`](../../docs/core_catalog/bindings/math.lm2#L26198)

  **Call shape [`glmc_vec3_eq_all`](../../docs/core_catalog/bindings/math.lm2#L26198):**

  ```lm2
  math.linear\cglm\glmc_vec3_eq_all(input_v)
  ```

  **C implementation:** [vec3.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-381)

  Source: [vec3.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-284) · [LMX adapter: math.lm2:26193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26193) · [vec3.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bb2862a738924bc3).

  <a id="reading-method-capi_bb2862a738924bc3"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L20449)

  **Call shape [`glmc_vec3_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L20449):**

  ```lm2
  math.linear\cglm\glmc_vec3_eq_eps(input_v input_val)
  ```

  **C implementation:** [vec3.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-375)

  Source: [vec3.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-280) · [LMX adapter: math.lm2:20436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20436) · [vec3.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-375)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b63c3491eb4de765).

  <a id="reading-method-capi_b63c3491eb4de765"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L25808)

  **Call shape [`glmc_vec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L25808):**

  ```lm2
  math.linear\cglm\glmc_vec3_eqv(input_a input_b)
  ```

  **C implementation:** [vec3.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-387)

  Source: [vec3.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-288) · [LMX adapter: math.lm2:25802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25802) · [vec3.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-387)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_efd2148980cdf431).

  <a id="reading-method-capi_efd2148980cdf431"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L25814)

  **Call shape [`glmc_vec3_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L25814):**

  ```lm2
  math.linear\cglm\glmc_vec3_eqv_eps(input_a input_b)
  ```

  **C implementation:** [vec3.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-393)

  Source: [vec3.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-292) · [LMX adapter: math.lm2:25802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25802) · [vec3.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-393)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d12eb7c12a9af85f).

  <a id="reading-method-capi_d12eb7c12a9af85f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_faceforward`](../../docs/core_catalog/bindings/math.lm2#L25905)

  **Call shape [`glmc_vec3_faceforward`](../../docs/core_catalog/bindings/math.lm2#L25905):**

  ```lm2
  math.linear\cglm\glmc_vec3_faceforward(input_n input_v input_nref input_dest)
  ```

  **C implementation:** [vec3.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-489)

  Source: [vec3.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-356) · [LMX adapter: math.lm2:25898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25898) · [vec3.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-489)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cfce1f564a87ada9).

  <a id="reading-method-capi_cfce1f564a87ada9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_fill`](../../docs/core_catalog/bindings/math.lm2#L20459)

  **Call shape [`glmc_vec3_fill`](../../docs/core_catalog/bindings/math.lm2#L20459):**

  ```lm2
  math.linear\cglm\glmc_vec3_fill(input_v input_val)
  ```

  **C implementation:** [vec3.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-363)

  Source: [vec3.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-272) · [LMX adapter: math.lm2:20453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20453) · [vec3.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-363)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d5eddaa5c909ebef).

  <a id="reading-method-capi_d5eddaa5c909ebef"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_floor`](../../docs/core_catalog/bindings/math.lm2#L25955)

  **Call shape [`glmc_vec3_floor`](../../docs/core_catalog/bindings/math.lm2#L25955):**

  ```lm2
  math.linear\cglm\glmc_vec3_floor(input_v input_dest)
  ```

  **C implementation:** [vec3.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-447)

  Source: [vec3.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-328) · [LMX adapter: math.lm2:25944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25944) · [vec3.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-447)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4edc31563e7f30c8).

  <a id="reading-method-capi_4edc31563e7f30c8"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_fract`](../../docs/core_catalog/bindings/math.lm2#L25961)

  **Call shape [`glmc_vec3_fract`](../../docs/core_catalog/bindings/math.lm2#L25961):**

  ```lm2
  math.linear\cglm\glmc_vec3_fract(input_v input_dest)
  ```

  **C implementation:** [vec3.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-441)

  Source: [vec3.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-324) · [LMX adapter: math.lm2:25944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25944) · [vec3.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-441)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8b2aa2f90b48038b).

  <a id="reading-method-capi_8b2aa2f90b48038b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_hadd`](../../docs/core_catalog/bindings/math.lm2#L26109)

  **Call shape [`glmc_vec3_hadd`](../../docs/core_catalog/bindings/math.lm2#L26109):**

  ```lm2
  math.linear\cglm\glmc_vec3_hadd(input_v)
  ```

  **C implementation:** [vec3.c:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-471)

  Source: [vec3.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-344) · [LMX adapter: math.lm2:26104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26104) · [vec3.c:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-471)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_de5e15eed9795671).

  <a id="reading-method-capi_de5e15eed9795671"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_isinf`](../../docs/core_catalog/bindings/math.lm2#L26203)

  **Call shape [`glmc_vec3_isinf`](../../docs/core_catalog/bindings/math.lm2#L26203):**

  ```lm2
  math.linear\cglm\glmc_vec3_isinf(input_v)
  ```

  **C implementation:** [vec3.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-417)

  Source: [vec3.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-308) · [LMX adapter: math.lm2:26193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26193) · [vec3.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-417)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ddcd44c1147808d1).

  <a id="reading-method-capi_ddcd44c1147808d1"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_isnan`](../../docs/core_catalog/bindings/math.lm2#L26208)

  **Call shape [`glmc_vec3_isnan`](../../docs/core_catalog/bindings/math.lm2#L26208):**

  ```lm2
  math.linear\cglm\glmc_vec3_isnan(input_v)
  ```

  **C implementation:** [vec3.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-411)

  Source: [vec3.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-304) · [LMX adapter: math.lm2:26193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26193) · [vec3.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-411)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0a5718397d897000).

  <a id="reading-method-capi_0a5718397d897000"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_isvalid`](../../docs/core_catalog/bindings/math.lm2#L26213)

  **Call shape [`glmc_vec3_isvalid`](../../docs/core_catalog/bindings/math.lm2#L26213):**

  ```lm2
  math.linear\cglm\glmc_vec3_isvalid(input_v)
  ```

  <a id="worked-capi_ee6db4513f138ded"></a>
  **LMX example · `glmc_vec3_isvalid`**

  Record the answer from `glmc_vec3_isvalid` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool math.linear\cglm\glmc_vec3_isvalid(v)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [vec3.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-423)

  Source: [vec3.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-312) · [LMX adapter: math.lm2:26193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26193) · [vec3.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-423)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ee6db4513f138ded).

  <a id="reading-method-capi_ee6db4513f138ded"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_lerp`](../../docs/core_catalog/bindings/math.lm2#L21043)

  **Call shape [`glmc_vec3_lerp`](../../docs/core_catalog/bindings/math.lm2#L21043):**

  ```lm2
  math.linear\cglm\glmc_vec3_lerp(input_from input_to input_t input_dest)
  ```

  **C implementation:** [vec3.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-301)

  Source: [vec3.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-218) · [LMX adapter: math.lm2:21034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21034) · [vec3.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-301)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5a10f41f9ee9214c).

  <a id="reading-method-capi_5a10f41f9ee9214c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_lerpc`](../../docs/core_catalog/bindings/math.lm2#L21051)

  **Call shape [`glmc_vec3_lerpc`](../../docs/core_catalog/bindings/math.lm2#L21051):**

  ```lm2
  math.linear\cglm\glmc_vec3_lerpc(input_from input_to input_t input_dest)
  ```

  **C implementation:** [vec3.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-307)

  Source: [vec3.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-222) · [LMX adapter: math.lm2:21034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21034) · [vec3.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-307)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2c7cc8a72d4d7d21).

  <a id="reading-method-capi_2c7cc8a72d4d7d21"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_make`](../../docs/core_catalog/bindings/math.lm2#L12990)

  **Call shape [`glmc_vec3_make`](../../docs/core_catalog/bindings/math.lm2#L12990):**

  ```lm2
  math.linear\cglm\glmc_vec3_make(input_src input_dest)
  ```

  **C implementation:** [vec3.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-483)

  Source: [vec3.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-352) · [LMX adapter: math.lm2:12984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12984) · [vec3.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-483)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_99281e33b951065a).

  <a id="reading-method-capi_99281e33b951065a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_max`](../../docs/core_catalog/bindings/math.lm2#L26114)

  **Call shape [`glmc_vec3_max`](../../docs/core_catalog/bindings/math.lm2#L26114):**

  ```lm2
  math.linear\cglm\glmc_vec3_max(input_v)
  ```

  **C implementation:** [vec3.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-399)

  Source: [vec3.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-296) · [LMX adapter: math.lm2:26104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26104) · [vec3.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-399)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_899390e1f47e17f8).

  <a id="reading-method-capi_899390e1f47e17f8"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L25459)

  **Call shape [`glmc_vec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L25459):**

  ```lm2
  math.linear\cglm\glmc_vec3_maxadd(input_a input_b input_dest)
  ```

  **C implementation:** [vec3.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-169)

  Source: [vec3.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-130) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25404) · [vec3.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-169)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_50cd869042e146a7).

  <a id="reading-method-capi_50cd869042e146a7"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L25466)

  **Call shape [`glmc_vec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L25466):**

  ```lm2
  math.linear\cglm\glmc_vec3_maxsub(input_a input_b input_dest)
  ```

  **C implementation:** [vec3.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-205)

  Source: [vec3.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-154) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25404) · [vec3.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-205)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ce64f7e0fcd171f4).

  <a id="reading-method-capi_ce64f7e0fcd171f4"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L25473)

  **Call shape [`glmc_vec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L25473):**

  ```lm2
  math.linear\cglm\glmc_vec3_maxv(input_a input_b input_dest)
  ```

  **C implementation:** [vec3.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-277)

  Source: [vec3.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-202) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25404) · [vec3.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-277)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_99fd04d46528114d).

  <a id="reading-method-capi_99fd04d46528114d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_min`](../../docs/core_catalog/bindings/math.lm2#L26119)

  **Call shape [`glmc_vec3_min`](../../docs/core_catalog/bindings/math.lm2#L26119):**

  ```lm2
  math.linear\cglm\glmc_vec3_min(input_v)
  ```

  **C implementation:** [vec3.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-405)

  Source: [vec3.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-300) · [LMX adapter: math.lm2:26104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26104) · [vec3.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-405)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_66fa91a33fbef240).

  <a id="reading-method-capi_66fa91a33fbef240"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L25480)

  **Call shape [`glmc_vec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L25480):**

  ```lm2
  math.linear\cglm\glmc_vec3_minadd(input_a input_b input_dest)
  ```

  **C implementation:** [vec3.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-175)

  Source: [vec3.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-134) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25404) · [vec3.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-175)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5e0075439ee60c37).

  <a id="reading-method-capi_5e0075439ee60c37"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L25487)

  **Call shape [`glmc_vec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L25487):**

  ```lm2
  math.linear\cglm\glmc_vec3_minsub(input_a input_b input_dest)
  ```

  **C implementation:** [vec3.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-211)

  Source: [vec3.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-158) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25404) · [vec3.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-211)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_026aa77dc64fd561).

  <a id="reading-method-capi_026aa77dc64fd561"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_minv`](../../docs/core_catalog/bindings/math.lm2#L25494)

  **Call shape [`glmc_vec3_minv`](../../docs/core_catalog/bindings/math.lm2#L25494):**

  ```lm2
  math.linear\cglm\glmc_vec3_minv(input_a input_b input_dest)
  ```

  **C implementation:** [vec3.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-283)

  Source: [vec3.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-206) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25404) · [vec3.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-283)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f7d602630bbd844a).

  <a id="reading-method-capi_f7d602630bbd844a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_mix`](../../docs/core_catalog/bindings/math.lm2#L21059)

  **Call shape [`glmc_vec3_mix`](../../docs/core_catalog/bindings/math.lm2#L21059):**

  ```lm2
  math.linear\cglm\glmc_vec3_mix(input_from input_to input_t input_dest)
  ```

  **Implementation in header:** [vec3.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-226) · [LMX adapter: math.lm2:21034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21034)

  Source: [vec3.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-226) · [LMX adapter: math.lm2:21034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21034) · [vec3.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-226) · [LMX adapter: math.lm2:21034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21034)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_274f88a16b9ec0ec).

  <a id="reading-method-capi_274f88a16b9ec0ec"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_mixc`](../../docs/core_catalog/bindings/math.lm2#L21067)

  **Call shape [`glmc_vec3_mixc`](../../docs/core_catalog/bindings/math.lm2#L21067):**

  ```lm2
  math.linear\cglm\glmc_vec3_mixc(input_from input_to input_t input_dest)
  ```

  **Implementation in header:** [vec3.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-232) · [LMX adapter: math.lm2:21034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21034)

  Source: [vec3.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-232) · [LMX adapter: math.lm2:21034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21034) · [vec3.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-232) · [LMX adapter: math.lm2:21034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21034)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_38a29847a60fbaca).

  <a id="reading-method-capi_38a29847a60fbaca"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_mods`](../../docs/core_catalog/bindings/math.lm2#L20588)

  **Call shape [`glmc_vec3_mods`](../../docs/core_catalog/bindings/math.lm2#L20588):**

  ```lm2
  math.linear\cglm\glmc_vec3_mods(input_v input_s input_dest)
  ```

  **C implementation:** [vec3.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-453)

  Source: [vec3.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-332) · [LMX adapter: math.lm2:20573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20573) · [vec3.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-453)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c74f4a231dfe89ad).

  <a id="reading-method-capi_c74f4a231dfe89ad"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_mul`](../../docs/core_catalog/bindings/math.lm2#L25848)

  **Call shape [`glmc_vec3_mul`](../../docs/core_catalog/bindings/math.lm2#L25848):**

  ```lm2
  math.linear\cglm\glmc_vec3_mul(input_a input_b input_d)
  ```

  **C implementation:** [vec3.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-115)

  Source: [vec3.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-94) · [LMX adapter: math.lm2:25834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25834) · [vec3.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-115)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f33f5c31007f92a9).

  <a id="reading-method-capi_f33f5c31007f92a9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L25501)

  **Call shape [`glmc_vec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L25501):**

  ```lm2
  math.linear\cglm\glmc_vec3_muladd(input_a input_b input_dest)
  ```

  **C implementation:** [vec3.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-157)

  Source: [vec3.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-122) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25404) · [vec3.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-157)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_25825a4de19e31f0).

  <a id="reading-method-capi_25825a4de19e31f0"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L20506)

  **Call shape [`glmc_vec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L20506):**

  ```lm2
  math.linear\cglm\glmc_vec3_muladds(input_a input_s input_dest)
  ```

  **C implementation:** [vec3.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-163)

  Source: [vec3.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-126) · [LMX adapter: math.lm2:20491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20491) · [vec3.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-163)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6ae4a7127413f7aa).

  <a id="reading-method-capi_6ae4a7127413f7aa"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L25508)

  **Call shape [`glmc_vec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L25508):**

  ```lm2
  math.linear\cglm\glmc_vec3_mulsub(input_a input_b input_dest)
  ```

  **C implementation:** [vec3.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-193)

  Source: [vec3.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-146) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25404) · [vec3.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-193)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c5480164ca865ad0).

  <a id="reading-method-capi_c5480164ca865ad0"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L20513)

  **Call shape [`glmc_vec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L20513):**

  ```lm2
  math.linear\cglm\glmc_vec3_mulsubs(input_a input_s input_dest)
  ```

  **C implementation:** [vec3.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-199)

  Source: [vec3.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-150) · [LMX adapter: math.lm2:20491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20491) · [vec3.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-199)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1e94d1c9a2cae24d).

  <a id="reading-method-capi_1e94d1c9a2cae24d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_mulv`](../../docs/core_catalog/bindings/math.lm2#L25856)

  ext

  **Call shape [`glmc_vec3_mulv`](../../docs/core_catalog/bindings/math.lm2#L25856):**

  ```lm2
  math.linear\cglm\glmc_vec3_mulv(input_a input_b input_d)
  ```

  **C implementation:** [vec3.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-351)

  Source: [vec3.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-347) · [vec3.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-260) · [LMX adapter: math.lm2:25834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25834)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_53f6d801774f8f3a).

  <a id="reading-method-capi_53f6d801774f8f3a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_negate`](../../docs/core_catalog/bindings/math.lm2#L26232)

  **Call shape [`glmc_vec3_negate`](../../docs/core_catalog/bindings/math.lm2#L26232):**

  ```lm2
  math.linear\cglm\glmc_vec3_negate(input_v)
  ```

  **C implementation:** [vec3.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-217)

  Source: [vec3.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-162) · [LMX adapter: math.lm2:26228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26228) · [vec3.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-217)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_38673d1cc6ce16ce).

  <a id="reading-method-capi_38673d1cc6ce16ce"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_negate_to`](../../docs/core_catalog/bindings/math.lm2#L25967)

  **Call shape [`glmc_vec3_negate_to`](../../docs/core_catalog/bindings/math.lm2#L25967):**

  ```lm2
  math.linear\cglm\glmc_vec3_negate_to(input_v input_dest)
  ```

  **C implementation:** [vec3.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-223)

  Source: [vec3.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-166) · [LMX adapter: math.lm2:25944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25944) · [vec3.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-223)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5bc4d6afe337f37c).

  <a id="reading-method-capi_5bc4d6afe337f37c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_norm`](../../docs/core_catalog/bindings/math.lm2#L26124)

  **Call shape [`glmc_vec3_norm`](../../docs/core_catalog/bindings/math.lm2#L26124):**

  ```lm2
  math.linear\cglm\glmc_vec3_norm(input_v)
  ```

  **C implementation:** [vec3.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-55)

  Source: [vec3.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-54) · [LMX adapter: math.lm2:26104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26104) · [vec3.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-55)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ee6435e0ba3646f0).

  <a id="reading-method-capi_ee6435e0ba3646f0"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L26129)

  **Call shape [`glmc_vec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L26129):**

  ```lm2
  math.linear\cglm\glmc_vec3_norm2(input_v)
  ```

  **C implementation:** [vec3.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-73)

  Source: [vec3.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-58) · [LMX adapter: math.lm2:26104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26104) · [vec3.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-73)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_49b6e4a532c46af1).

  <a id="reading-method-capi_49b6e4a532c46af1"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L26134)

  **Call shape [`glmc_vec3_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L26134):**

  ```lm2
  math.linear\cglm\glmc_vec3_norm_inf(input_v)
  ```

  **C implementation:** [vec3.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-85)

  Source: [vec3.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-66) · [LMX adapter: math.lm2:26104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26104) · [vec3.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-85)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c7e90001bc13e89e).

  <a id="reading-method-capi_c7e90001bc13e89e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_norm_one`](../../docs/core_catalog/bindings/math.lm2#L26139)

  **Call shape [`glmc_vec3_norm_one`](../../docs/core_catalog/bindings/math.lm2#L26139):**

  ```lm2
  math.linear\cglm\glmc_vec3_norm_one(input_v)
  ```

  **C implementation:** [vec3.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-79)

  Source: [vec3.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-62) · [LMX adapter: math.lm2:26104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26104) · [vec3.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-79)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_da5fdb761d6397c2).

  <a id="reading-method-capi_da5fdb761d6397c2"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_normalize`](../../docs/core_catalog/bindings/math.lm2#L26237)

  **Call shape [`glmc_vec3_normalize`](../../docs/core_catalog/bindings/math.lm2#L26237):**

  ```lm2
  math.linear\cglm\glmc_vec3_normalize(input_v)
  ```

  **C implementation:** [vec3.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-67)

  Source: [vec3.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-74) · [LMX adapter: math.lm2:26228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26228) · [vec3.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-67)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_758e646e198dfb6f).

  <a id="reading-method-capi_758e646e198dfb6f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L25973)

  **Call shape [`glmc_vec3_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L25973):**

  ```lm2
  math.linear\cglm\glmc_vec3_normalize_to(input_v input_dest)
  ```

  **C implementation:** [vec3.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-61)

  Source: [vec3.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-70) · [LMX adapter: math.lm2:25944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25944) · [vec3.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-61)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b2beb2155d684ae5).

  <a id="reading-method-capi_b2beb2155d684ae5"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_one`](../../docs/core_catalog/bindings/math.lm2#L26242)

  **Call shape [`glmc_vec3_one`](../../docs/core_catalog/bindings/math.lm2#L26242):**

  ```lm2
  math.linear\cglm\glmc_vec3_one(input_v)
  ```

  **C implementation:** [vec3.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-31)

  Source: [vec3.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-38) · [LMX adapter: math.lm2:26228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26228) · [vec3.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_949d7899a270f382).

  <a id="reading-method-capi_949d7899a270f382"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_ortho`](../../docs/core_catalog/bindings/math.lm2#L25979)

  **Call shape [`glmc_vec3_ortho`](../../docs/core_catalog/bindings/math.lm2#L25979):**

  ```lm2
  math.linear\cglm\glmc_vec3_ortho(input_v input_dest)
  ```

  **C implementation:** [vec3.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-295)

  Source: [vec3.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-214) · [LMX adapter: math.lm2:25944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25944) · [vec3.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-295)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_744e61acb02b38df).

  <a id="reading-method-capi_744e61acb02b38df"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_print`](../../docs/core_catalog/bindings/math.lm2#L20406)

  **Call shape [`glmc_vec3_print`](../../docs/core_catalog/bindings/math.lm2#L20406):**

  ```lm2
  math.linear\cglm\glmc_vec3_print(input_vec input_ostream)
  ```

  **C implementation:** [io.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fio.c&lang=en#line-36)

  Source: [io.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fio.h&lang=en#line-35) · [LMX adapter: math.lm2:20400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20400) · [io.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fio.h&lang=en#line-35) · [LMX adapter: math.lm2:20400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20400)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f32bc75ded7dd989).

  <a id="reading-method-capi_f32bc75ded7dd989"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_proj`](../../docs/core_catalog/bindings/math.lm2#L25515)

  **Call shape [`glmc_vec3_proj`](../../docs/core_catalog/bindings/math.lm2#L25515):**

  ```lm2
  math.linear\cglm\glmc_vec3_proj(input_a input_b input_dest)
  ```

  **C implementation:** [vec3.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-253)

  Source: [vec3.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-186) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25404) · [vec3.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-253)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5e084cfb0bf0027a).

  <a id="reading-method-capi_5e084cfb0bf0027a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_reflect`](../../docs/core_catalog/bindings/math.lm2#L26064)

  **Call shape [`glmc_vec3_reflect`](../../docs/core_catalog/bindings/math.lm2#L26064):**

  ```lm2
  math.linear\cglm\glmc_vec3_reflect(input_v input_n input_dest)
  ```

  **C implementation:** [vec3.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-495)

  Source: [vec3.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-360) · [LMX adapter: math.lm2:26058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26058) · [vec3.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-495)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_70c67ec459b62d8d).

  <a id="reading-method-capi_70c67ec459b62d8d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_refract`](../../docs/core_catalog/bindings/math.lm2#L21189)

  **Call shape [`glmc_vec3_refract`](../../docs/core_catalog/bindings/math.lm2#L21189):**

  ```lm2
  math.linear\cglm\glmc_vec3_refract(input_v input_n input_eta input_dest)
  ```

  **C implementation:** [vec3.c:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-501)

  Source: [vec3.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-364) · [LMX adapter: math.lm2:21179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21179) · [vec3.c:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-501)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5ff8b5f35f486afa).

  <a id="reading-method-capi_5ff8b5f35f486afa"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
