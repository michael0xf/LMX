# Vectors — 2

Vectors — the cglm library.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\linear`.

Vector operations are grouped by component count. `dot` returns a scalar; three-dimensional `cross` returns a cross product, while its two-dimensional form returns `a₀b₁ − a₁b₀`. The `glm_`, `glmc_` and `glms_` variants provide different forms of the same interface families.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lm2) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L7752) | Vectors, matrices, quaternions and graphics transforms. |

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

- [`math\linear\vec4_eqv`](../../docs/core_catalog/bindings/math.lm2#L14374)

  check if vector is equal to another (without epsilon)

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_eqv(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4-ext.h:120](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L120) · [vec4-ext.h:128](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L128)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e85e45c274ddafde).

- [`math\linear\vec4_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L14381)

  check if vector is equal to another (with epsilon)

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_eqv_eps(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4-ext.h:135](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L135) · [vec4-ext.h:143](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L143)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_121239f273ddf13f).

- [`math\linear\vec4_fill`](../../docs/core_catalog/bindings/math.lm2#L25723)

  fill a vector with specified value

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_fill(v := input_v; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4-ext.h:61](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L61) · [vec4-ext.h:69](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_454b935604582d28).

- [`math\linear\vec4_floor`](../../docs/core_catalog/bindings/math.lm2#L14693)

  floor of each vector item

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_floor(v := input_v; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4-ext.h:297](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L297) · [vec4-ext.h:305](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L305)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9401df4e2d3f8f9d).

- [`math\linear\vec4_fract`](../../docs/core_catalog/bindings/math.lm2#L14700)

  fractional part of each vector item

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_fract(v := input_v; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4-ext.h:282](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L282) · [vec4-ext.h:290](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L290)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cd718f10daa520ff).

- [`math\linear\vec4_hadd`](../../docs/core_catalog/bindings/math.lm2#L14864)

  vector reduction by summation

  **Result:** sum of all vector's elements

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_hadd(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4-ext.h:362](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L362) · [vec4-ext.h:371](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L371)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_af6d08ea0335af7a).

- [`math\linear\vec4_isinf`](../../docs/core_catalog/bindings/math.lm2#L14771)

  check if one of items is INFINITY you should only use this in DEBUG mode or very critical asserts

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_isinf(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4-ext.h:201](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L201) · [vec4-ext.h:209](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L209)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_129e41b448fcdd17).

- [`math\linear\vec4_isnan`](../../docs/core_catalog/bindings/math.lm2#L14777)

  check if one of items is NaN (not a number) you should only use this in DEBUG mode or very critical asserts

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_isnan(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4-ext.h:184](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L184) · [vec4-ext.h:192](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L192)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1045af68755fee5f).

- [`math\linear\vec4_isvalid`](../../docs/core_catalog/bindings/math.lm2#L14783)

  check if all items are valid number you should only use this in DEBUG mode or very critical asserts

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_isvalid(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4-ext.h:218](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L218) · [vec4-ext.h:226](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L226)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3e7d18025546e4c1).

- [`math\linear\vec4_lerp`](../../docs/core_catalog/bindings/math.lm2#L25592)

  linear interpolation between two vectors

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_lerp(from := input_from; to := input_to; t := input_t; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:1081](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1081) · [vec4.h:1093](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1093)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_42e50574366d6300).

- [`math\linear\vec4_lerpc`](../../docs/core_catalog/bindings/math.lm2#L25601)

  linear interpolation between two vectors (clamped)

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_lerpc(from := input_from; to := input_to; t := input_t; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:1103](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1103) · [vec4.h:1115](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1115)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_04cd58b65b677ab1).

- [`math\linear\vec4_make`](../../docs/core_catalog/bindings/math.lm2#L18261)

  Create four dimensional vector from pointer

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_make(src := input_src; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:1280](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1280) · [vec4.h:1288](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1288)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2d1dd70b8116d0e6).

- [`math\linear\vec4_max`](../../docs/core_catalog/bindings/math.lm2#L14870)

  max value of vector

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_max(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4-ext.h:150](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L150) · [vec4-ext.h:157](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L157)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_09c883d26b87b80d).

- [`math\linear\vec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L14274)

  add max of two vectors to result/dest

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_maxadd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:645](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L645) · [vec4.h:656](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L656)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ad1a2edbcbc59935).

- [`math\linear\vec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L14282)

  sub max of two vectors to dest

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_maxsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:811](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L811) · [vec4.h:822](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L822)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2a9b674a2bb8d415).

- [`math\linear\vec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L14290)

  max values of vectors

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_maxv(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:1014](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1014) · [vec4.h:1023](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1023)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6675bbd332a6ff9b).

- [`math\linear\vec4_min`](../../docs/core_catalog/bindings/math.lm2#L14876)

  min value of vector

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_min(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4-ext.h:167](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L167) · [vec4-ext.h:174](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L174)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c0652f940cf62854).

- [`math\linear\vec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L14298)

  add min of two vectors to result/dest

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_minadd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:674](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L674) · [vec4.h:685](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L685)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_453253034fb39a2d).

- [`math\linear\vec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L14306)

  sub min of two vectors to dest

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_minsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:840](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L840) · [vec4.h:851](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L851)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_95f2dc3a1bd9b3d8).

- [`math\linear\vec4_minv`](../../docs/core_catalog/bindings/math.lm2#L14314)

  min values of vectors

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_minv(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:1034](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1034) · [vec4.h:1043](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1043)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f642ebf71d0f25fd).

- [`math\linear\vec4_mix`](../../docs/core_catalog/bindings/math.lm2#L25610)

  linear interpolation between two vectors

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_mix(from := input_from; to := input_to; t := input_t; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:1119](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1119) · [vec4.h:1131](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1131)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b7d4c6adeb60bfc7).

- [`math\linear\vec4_mixc`](../../docs/core_catalog/bindings/math.lm2#L25619)

  linear interpolation between two vectors (clamped)

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_mixc(from := input_from; to := input_to; t := input_t; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:1135](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1135) · [vec4.h:1147](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1147)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fa5a62de4fe61e7d).

- [`math\linear\vec4_mods`](../../docs/core_catalog/bindings/math.lm2#L25850)

  mod of each vector item, result is written to dest (dest = v % s)

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_mods(v := input_v; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4-ext.h:312](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L312) · [vec4-ext.h:321](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L321)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3697d63819b2b8e9).

- [`math\linear\vec4_mul`](../../docs/core_catalog/bindings/math.lm2#L14322)

  multiply two vectors (component-wise multiplication)

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_mul(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:431](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L431) · [vec4.h:440](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L440)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_25ea1786e5a06c0b).

- [`math\linear\vec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L14330)

  mul two vectors and add result to dest

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_muladd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:601](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L601) · [vec4.h:612](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L612)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d67f07ba41c9215c).

- [`math\linear\vec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L25751)

  mul vector with scalar and add result to sum

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_muladds(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:623](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L623) · [vec4.h:634](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L634)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_158cbbff180ecd8a).

- [`math\linear\vec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L14338)

  mul two vectors and sub result to dest

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_mulsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:767](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L767) · [vec4.h:778](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L778)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0829eb392e0886b0).

- [`math\linear\vec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L25759)

  mul vector with scalar and sub result to dest

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_mulsubs(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:789](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L789) · [vec4.h:800](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L800)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_92503056ae32de16).

- [`math\linear\vec4_negate`](../../docs/core_catalog/bindings/math.lm2#L14936)

  flip sign of all vec4 members

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_negate(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:892](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L892) · [vec4.h:899](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L899)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_27bc2b7b1104c6f1).

- [`math\linear\vec4_negate_to`](../../docs/core_catalog/bindings/math.lm2#L14707)

  negate vector components and store result in dest

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_negate_to(v := input_v; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:869](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L869) · [vec4.h:877](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L877)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d6589afde10d421a).

- [`math\linear\vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L14883)

  euclidean norm (magnitude), also called L2 norm this will give magnitude of vector in euclidean space

  **Result:** norm

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_norm(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:266](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L266) · [vec4.h:276](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L276)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1c7547c4682374f5).

- [`math\linear\vec4_norm2`](../../docs/core_catalog/bindings/math.lm2#L14890)

  norm * norm (magnitude) of vec

  **Result:** norm * norm

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_norm2(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:249](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L249) · [vec4.h:262](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L262)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_556d5c255978f221).

- [`math\linear\vec4_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L14898)

  infinity norm of vec4 Also known as Maximum norm. Infinity Norm is the largest magnitude among each element of a vector. It is calculated as the maximum of the absolute values of the vector components.

  **Result:** infinity norm

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_norm_inf(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:310](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L310) · [vec4.h:325](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L325)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cec5369ab4aa4c69).

- [`math\linear\vec4_norm_one`](../../docs/core_catalog/bindings/math.lm2#L14907)

  L1 norm of vec4 Also known as Manhattan Distance or Taxicab norm. L1 Norm is the sum of the magnitudes of the vectors in a space. It is calculated as the sum of the absolute values of the vector components. In this norm, all the components of the vector are weighted equally.

  **Result:** L1 norm

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_norm_one(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:284](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L284) · [vec4.h:300](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L300)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_507db8d61e288fb0).

- [`math\linear\vec4_normalize`](../../docs/core_catalog/bindings/math.lm2#L14942)

  normalize vec4 and store result in same vec

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_normalize(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:955](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L955) · [vec4.h:962](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L962)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8b3c6c186ef6e5cb).

- [`math\linear\vec4_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L14714)

  normalize vec4 to dest

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_normalize_to(v := input_v; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:903](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L903) · [vec4.h:911](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L911)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8f689255c8e66827).

- [`math\linear\vec4_one`](../../docs/core_catalog/bindings/math.lm2#L14948)

  make vector one

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_one(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:209](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L209) · [vec4.h:216](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L216)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3526bb425a89146b).

- [`math\linear\vec4_print`](../../docs/core_catalog/bindings/math.lm2#L25422)

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_print(vec := input_vec; ostream := input_ostream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [io.h:247](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/io.h#L247)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_213d7970c35d4abd).

- [`math\linear\vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L14755)

  reflection vector using an incident ray and a surface normal

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_reflect(v := input_v; n := input_n; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:1293](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1293) · [vec4.h:1302](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1302)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_03cbc4b6fb0cb31e).

- [`math\linear\vec4_refract`](../../docs/core_catalog/bindings/math.lm2#L25654)

  computes refraction vector for an incident vector and a surface normal.

  **Result:** true if refraction occurs; false if total internal reflection occurs.

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_refract(v := input_v; n := input_n; eta := input_eta; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:1312](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1312) · [vec4.h:1332](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1332)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_15432721a9c0564f).

- [`math\linear\vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L25858)

  multiply/scale vec4 vector with scalar: result = v * s

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_scale(v := input_v; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:455](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L455) · [vec4.h:464](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L464)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_acad670a8e7e44eb).

- [`math\linear\vec4_scale_as`](../../docs/core_catalog/bindings/math.lm2#L25866)

  make vec4 vector scale as specified: result = unit(v) * s

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_scale_as(v := input_v; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:479](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L479) · [vec4.h:488](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L488)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2815f1e7de448575).

- [`math\linear\vec4_sign`](../../docs/core_catalog/bindings/math.lm2#L14721)

  get sign of 32 bit float as +1, -1, 0

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_sign(v := input_v; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4-ext.h:230](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L230) · [vec4-ext.h:239](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L239)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_26742df5a68de69e).

- [`math\linear\vec4_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L25628)

  smooth Hermite interpolation between two vectors

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_smoothinterp(from := input_from; to := input_to; t := input_t; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:1201](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1201) · [vec4.h:1213](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1213)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8db61fcf4a684edd).

- [`math\linear\vec4_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L25637)

  smooth Hermite interpolation between two vectors (clamped)

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_smoothinterpc(from := input_from; to := input_to; t := input_t; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:1223](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1223) · [vec4.h:1235](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1235)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f3a97a86906f1235).

- [`math\linear\vec4_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L14505)

  threshold function with a smooth transition

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_smoothstep(edge0 := input_edge0; edge1 := input_edge1; x := input_x; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:1184](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1184) · [vec4.h:1194](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1194)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d8d8eb8821ea7cc5).

- [`math\linear\vec4_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L27146)

  threshold function with a smooth transition (unidimensional)

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_smoothstep_uni(edge0 := input_edge0; edge1 := input_edge1; x := input_x; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:1167](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1167) · [vec4.h:1177](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1177)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4ae5709fef1f8a99).

- [`math\linear\vec4_sqrt`](../../docs/core_catalog/bindings/math.lm2#L14728)

  square root of each vector item

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_sqrt(v := input_v; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4-ext.h:381](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L381) · [vec4-ext.h:389](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L389)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_25fe0f3a8fbcf180).

- [`math\linear\vec4_step`](../../docs/core_catalog/bindings/math.lm2#L14525)

  threshold function

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_step(edge := input_edge; x := input_x; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:1151](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1151) · [vec4.h:1160](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1160)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0aba096689fa1d3f).

- [`math\linear\vec4_stepr`](../../docs/core_catalog/bindings/math.lm2#L25779)

  threshold a value with *vector* as the threshold condition is: (x < edge[i]) ? 0.0 : 1.0

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_stepr(edge := input_edge; x := input_x; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4-ext.h:345](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L345) · [vec4-ext.h:355](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L355)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_00086266c34fba62).

- [`math\linear\vec4_steps`](../../docs/core_catalog/bindings/math.lm2#L26987)

  threshold each vector item with scalar condition is: (x[i] < edge) ? 0.0 : 1.0

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_steps(edge := input_edge; x := input_x; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4-ext.h:328](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L328) · [vec4-ext.h:338](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4-ext.h#L338)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c547d7aae9ca29b0).

- [`math\linear\vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L14346)

  subtract b vector from a vector store result in dest (d = a - b)

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_sub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:383](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L383) · [vec4.h:392](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L392)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9f64275acf8cf35d).

- [`math\linear\vec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L14354)

  sub two vectors and add result to dest

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_subadd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:569](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L569) · [vec4.h:580](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L580)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c7c0bf2998044b3d).

- [`math\linear\vec4_subs`](../../docs/core_catalog/bindings/math.lm2#L25874)

  subtract scalar from v vector store result in dest (d = v - vec(s))

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_subs(v := input_v; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:407](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L407) · [vec4.h:416](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L416)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a615d1b565231f65).

- [`math\linear\vec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L14362)

  sub two vectors and sub result to dest

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_subsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:703](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L703) · [vec4.h:714](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L714)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bca7479d6fbdce94).

- [`math\linear\vec4_swap`](../../docs/core_catalog/bindings/math.lm2#L14462)

  swap two vectors

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_swap(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:1349](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1349) · [vec4.h:1354](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1354)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6bd45db12f4c5259).

- [`math\linear\vec4_swizzle`](../../docs/core_catalog/bindings/math.lm2#L25916)

  swizzle vector components

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_swizzle(v := input_v; mask := input_mask; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:1258](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1258) · [vec4.h:1269](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L1269)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b46e50c38b3c0999).

- [`math\linear\vec4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L14735)

  copy all members of [a] to [dest]

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_ucopy(v := input_v; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:165](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L165) · [vec4.h:175](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d70f2a573a4bef10).

- [`math\linear\vec4_zero`](../../docs/core_catalog/bindings/math.lm2#L14954)

  make vector zero

  **Call shape:**

  ```lm2
  math\linear\cglm\vec4_zero(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:187](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L187) · [vec4.h:194](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/vec4.h#L194)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ee4c9b60b6f7c059).

- [`math\linear\glmc_perlin_vec4`](../../docs/core_catalog/bindings/math.lm2#L14548)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_perlin_vec4(point := input_point)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [noise.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/noise.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e69031dee91cbd60).

- [`math\linear\glmc_plane_normalize`](../../docs/core_catalog/bindings/math.lm2#L14533)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_plane_normalize(plane := input_plane)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [plane.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/plane.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_645713e6caca3aec).

<a id="family-iv2"></a>
### Two-component integer vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v` | Input vectors of 2 integer components (`ivec2`); array `clamp` modifies it in place, while `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |

- [`math\linear\glmc_ivec2`](../../docs/core_catalog/bindings/math.lm2#L17840)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec2(v := input_v; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3576f0132ca2bb9f).

- [`math\linear\glmc_ivec2_abs`](../../docs/core_catalog/bindings/math.lm2#L8188)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec2_abs(v := input_v; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:174](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L174)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d55e468118e34cff).

- [`math\linear\glmc_ivec2_add`](../../docs/core_catalog/bindings/math.lm2#L7824)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec2_add(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:42](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1ab54451e7562a4b).

- [`math\linear\glmc_ivec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L7831)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec2_addadd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:78](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a528898006187eac).

- [`math\linear\glmc_ivec2_addadds`](../../docs/core_catalog/bindings/math.lm2#L16850)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec2_addadds(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:82](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3a805e16a8dc64e6).

- [`math\linear\glmc_ivec2_adds`](../../docs/core_catalog/bindings/math.lm2#L16945)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec2_adds(v := input_v; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:46](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_babc113dc48b4529).

- [`math\linear\glmc_ivec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L7838)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec2_addsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:118](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e168ed610d12d603).

- [`math\linear\glmc_ivec2_addsubs`](../../docs/core_catalog/bindings/math.lm2#L16857)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec2_addsubs(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:122](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4356fd1aa81b7912).

- [`math\linear\glmc_ivec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L17011)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec2_clamp(v := input_v; minVal := input_minVal; maxVal := input_maxVal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:170](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L170)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dfb8bed2a459d16c).

- [`math\linear\glmc_ivec2_copy`](../../docs/core_catalog/bindings/math.lm2#L8082)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec2_copy(a := input_a; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L22)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2b0452525d1e9530).

- [`math\linear\glmc_ivec2_cross`](../../docs/core_catalog/bindings/math.lm2#L8142)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec2_cross(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fbbb56b82b5ca25a).

- [`math\linear\glmc_ivec2_distance`](../../docs/core_catalog/bindings/math.lm2#L8123)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec2_distance(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:146](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L146)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_71ab03db3c8b656a).

- [`math\linear\glmc_ivec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L8148)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec2_distance2(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:142](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L142)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6a5095be24a74af4).

- [`math\linear\glmc_ivec2_div`](../../docs/core_catalog/bindings/math.lm2#L7845)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec2_div(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:66](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a412f23ffb41bec9).

- [`math\linear\glmc_ivec2_divs`](../../docs/core_catalog/bindings/math.lm2#L16952)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec2_divs(v := input_v; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_43772c6189d0009e).

- [`math\linear\glmc_ivec2_dot`](../../docs/core_catalog/bindings/math.lm2#L8154)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec2_dot(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0a11f7057f3dfaf7).

- [`math\linear\glmc_ivec2_eq`](../../docs/core_catalog/bindings/math.lm2#L16820)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec2_eq(v := input_v; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:154](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L154)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_09a70b963da21ddf).

- [`math\linear\glmc_ivec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L8112)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec2_eqv(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:158](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L158)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7bbb2fd05117b197).

- [`math\linear\glmc_ivec2_fill`](../../docs/core_catalog/bindings/math.lm2#L16830)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec2_fill(v := input_v; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:150](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L150)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5a36c387655fea4b).

- [`math\linear\glmc_ivec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L7852)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec2_maxadd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:102](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ad00ac80fa2464cf).

- [`math\linear\glmc_ivec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L7859)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec2_maxsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:134](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L134)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e753552450b7f593).

- [`math\linear\glmc_ivec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L7866)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec2_maxv(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:162](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L162)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9fd49e79cbcee66b).

- [`math\linear\glmc_ivec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L7873)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec2_minadd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:106](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L106)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_50918c695c74112b).

- [`math\linear\glmc_ivec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L7880)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec2_minsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:138](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d16c6f151bd010fe).

- [`math\linear\glmc_ivec2_minv`](../../docs/core_catalog/bindings/math.lm2#L7887)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec2_minv(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:166](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L166)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_78d3662cb3e7d1e7).

- [`math\linear\glmc_ivec2_mod`](../../docs/core_catalog/bindings/math.lm2#L7894)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec2_mod(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:74](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_687dbca255f7c05c).

- [`math\linear\glmc_ivec2_mul`](../../docs/core_catalog/bindings/math.lm2#L7901)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec2_mul(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8e37b18a27fafa0d).

- [`math\linear\glmc_ivec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L7908)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec2_muladd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:94](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L94)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_44243c0fe9a4bf62).

- [`math\linear\glmc_ivec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L16864)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec2_muladds(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:98](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L98)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3a1d81c3e19af272).

- [`math\linear\glmc_ivec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L7915)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec2_mulsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:126](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c50e93389c9fe350).

- [`math\linear\glmc_ivec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L16871)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec2_mulsubs(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:130](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_04ec580c81e71b6f).

- [`math\linear\glmc_ivec2_one`](../../docs/core_catalog/bindings/math.lm2#L8203)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec2_one(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9df4fda28fc7a112).

- [`math\linear\glmc_ivec2_scale`](../../docs/core_catalog/bindings/math.lm2#L16959)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec2_scale(v := input_v; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:62](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0b31b50be5a24512).

- [`math\linear\glmc_ivec2_sub`](../../docs/core_catalog/bindings/math.lm2#L7922)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec2_sub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:50](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_42c86441f86433d2).

- [`math\linear\glmc_ivec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L7929)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec2_subadd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:86](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b3ef6c71d77fde14).

- [`math\linear\glmc_ivec2_subadds`](../../docs/core_catalog/bindings/math.lm2#L16878)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec2_subadds(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:90](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cf7a6f32eadc4b6f).

- [`math\linear\glmc_ivec2_subs`](../../docs/core_catalog/bindings/math.lm2#L16966)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec2_subs(v := input_v; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:54](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ce9299716175229c).

- [`math\linear\glmc_ivec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L7936)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec2_subsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:110](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dbe9948c65600d0d).

- [`math\linear\glmc_ivec2_subsubs`](../../docs/core_catalog/bindings/math.lm2#L16885)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec2_subsubs(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:114](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_42064c2f8f629c6d).

- [`math\linear\glmc_ivec2_zero`](../../docs/core_catalog/bindings/math.lm2#L8208)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec2_zero(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec2.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_192575bb476ce63d).

<a id="family-iv3"></a>
### Three-component integer vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v` | Input vectors of 3 integer components (`ivec3`); array `clamp` modifies it in place, while `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |

- [`math\linear\glmc_ivec3`](../../docs/core_catalog/bindings/math.lm2#L17528)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec3(v4 := input_v4; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bf30f2aedd91cc91).

- [`math\linear\glmc_ivec3_abs`](../../docs/core_catalog/bindings/math.lm2#L8761)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec3_abs(v := input_v; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:178](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L178)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a19e0878de403715).

- [`math\linear\glmc_ivec3_add`](../../docs/core_catalog/bindings/math.lm2#L8411)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec3_add(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:46](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_975d2b8b0562b89a).

- [`math\linear\glmc_ivec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L8418)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec3_addadd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:82](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fc408b31670c778b).

- [`math\linear\glmc_ivec3_addadds`](../../docs/core_catalog/bindings/math.lm2#L17199)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec3_addadds(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:86](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f88c7af71091c735).

- [`math\linear\glmc_ivec3_adds`](../../docs/core_catalog/bindings/math.lm2#L17294)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec3_adds(v := input_v; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:50](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_89e1308c5787e03d).

- [`math\linear\glmc_ivec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L8425)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec3_addsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:122](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1ff91cd5cbdba079).

- [`math\linear\glmc_ivec3_addsubs`](../../docs/core_catalog/bindings/math.lm2#L17206)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec3_addsubs(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:126](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_857c00745ed7905f).

- [`math\linear\glmc_ivec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L17381)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec3_clamp(v := input_v; minVal := input_minVal; maxVal := input_maxVal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:174](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L174)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b040a82fadc870c9).

- [`math\linear\glmc_ivec3_copy`](../../docs/core_catalog/bindings/math.lm2#L8669)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec3_copy(a := input_a; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L22)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c175f46baf4f098e).

- [`math\linear\glmc_ivec3_distance`](../../docs/core_catalog/bindings/math.lm2#L8710)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec3_distance(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:150](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L150)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_054b03383c263e24).

- [`math\linear\glmc_ivec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L8729)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec3_distance2(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:146](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L146)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_118ece7ee49763d2).

- [`math\linear\glmc_ivec3_div`](../../docs/core_catalog/bindings/math.lm2#L8432)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec3_div(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0ba6b32f5ba50d05).

- [`math\linear\glmc_ivec3_divs`](../../docs/core_catalog/bindings/math.lm2#L17301)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec3_divs(v := input_v; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:74](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9cd8ee1332be8fbf).

- [`math\linear\glmc_ivec3_dot`](../../docs/core_catalog/bindings/math.lm2#L8735)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec3_dot(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_40e3466e2606ff50).

- [`math\linear\glmc_ivec3_eq`](../../docs/core_catalog/bindings/math.lm2#L17169)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec3_eq(v := input_v; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:158](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L158)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ed783f401765a040).

- [`math\linear\glmc_ivec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L8699)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec3_eqv(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:162](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L162)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_93e9306bf3527819).

- [`math\linear\glmc_ivec3_fill`](../../docs/core_catalog/bindings/math.lm2#L17179)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec3_fill(v := input_v; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:154](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L154)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ae7dceca7dc077a7).

- [`math\linear\glmc_ivec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L8439)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec3_maxadd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:106](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L106)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_874ce32cc45400ae).

- [`math\linear\glmc_ivec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L8446)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec3_maxsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:138](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_acf6bc59a1705f02).

- [`math\linear\glmc_ivec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L8453)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec3_maxv(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:166](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L166)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a2fdf2cb61f8d1bb).

- [`math\linear\glmc_ivec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L8460)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec3_minadd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:110](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cdbee92e52260a32).

- [`math\linear\glmc_ivec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L8467)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec3_minsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:142](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L142)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_789cce10f3086f6b).

- [`math\linear\glmc_ivec3_minv`](../../docs/core_catalog/bindings/math.lm2#L8474)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec3_minv(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:170](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L170)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_24281669ad275f8e).

- [`math\linear\glmc_ivec3_mod`](../../docs/core_catalog/bindings/math.lm2#L8481)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec3_mod(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:78](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_66794f4ee0835a7b).

- [`math\linear\glmc_ivec3_mul`](../../docs/core_catalog/bindings/math.lm2#L8488)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec3_mul(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:62](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a77ef5b1d4d26054).

- [`math\linear\glmc_ivec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L8495)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec3_muladd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:98](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L98)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a083294e67d27342).

- [`math\linear\glmc_ivec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L17213)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec3_muladds(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:102](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_40f6e24fa7024c12).

- [`math\linear\glmc_ivec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L8502)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec3_mulsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:130](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_70311950b7bc525b).

- [`math\linear\glmc_ivec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L17220)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec3_mulsubs(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:134](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L134)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_45371c57a0ee03e1).

- [`math\linear\glmc_ivec3_norm`](../../docs/core_catalog/bindings/math.lm2#L8777)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec3_norm(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:42](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_01b2d0f907de55a9).

- [`math\linear\glmc_ivec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L8782)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec3_norm2(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_45dfcf5322541159).

- [`math\linear\glmc_ivec3_one`](../../docs/core_catalog/bindings/math.lm2#L8804)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec3_one(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8ba3350c8dfe2733).

- [`math\linear\glmc_ivec3_scale`](../../docs/core_catalog/bindings/math.lm2#L17308)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec3_scale(v := input_v; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:66](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_020f08b8a04faaa4).

- [`math\linear\glmc_ivec3_sub`](../../docs/core_catalog/bindings/math.lm2#L8509)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec3_sub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:54](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_aba4bd1f70cb5514).

- [`math\linear\glmc_ivec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L8516)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec3_subadd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:90](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_da6a880d0573ae67).

- [`math\linear\glmc_ivec3_subadds`](../../docs/core_catalog/bindings/math.lm2#L17227)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec3_subadds(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:94](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L94)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_735acdab41879243).

- [`math\linear\glmc_ivec3_subs`](../../docs/core_catalog/bindings/math.lm2#L17315)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec3_subs(v := input_v; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b80592886a17545a).

- [`math\linear\glmc_ivec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L8523)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec3_subsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:114](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6b5579cbc35b197a).

- [`math\linear\glmc_ivec3_subsubs`](../../docs/core_catalog/bindings/math.lm2#L17234)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec3_subsubs(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:118](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d56d3ba7fa25ae74).

- [`math\linear\glmc_ivec3_zero`](../../docs/core_catalog/bindings/math.lm2#L8809)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec3_zero(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec3.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8c68680b09ca3b93).

<a id="family-iv4"></a>
### Four-component integer vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v` | Input vectors of 4 integer components (`ivec4`); array `clamp` modifies it in place, while `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |

- [`math\linear\glmc_ivec4`](../../docs/core_catalog/bindings/math.lm2#L17360)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec4(v3 := input_v3; last := input_last; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1d34a2ed0bbdc76d).

- [`math\linear\glmc_ivec4_abs`](../../docs/core_catalog/bindings/math.lm2#L9303)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec4_abs(v := input_v; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:142](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L142)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_882bf0b660bbc1c2).

- [`math\linear\glmc_ivec4_add`](../../docs/core_catalog/bindings/math.lm2#L9020)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec4_add(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2f3b6a62ecedd1ba).

- [`math\linear\glmc_ivec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L9027)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec4_addadd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_030d7f7913440b89).

- [`math\linear\glmc_ivec4_addadds`](../../docs/core_catalog/bindings/math.lm2#L17559)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec4_addadds(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:62](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ef295c9b9b84cd7a).

- [`math\linear\glmc_ivec4_adds`](../../docs/core_catalog/bindings/math.lm2#L17654)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec4_adds(v := input_v; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_153c5f6b365a27bd).

- [`math\linear\glmc_ivec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L9034)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec4_addsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:98](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L98)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2a9ae7217f3ea68f).

- [`math\linear\glmc_ivec4_addsubs`](../../docs/core_catalog/bindings/math.lm2#L17566)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec4_addsubs(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:102](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_614f9db691f15b12).

- [`math\linear\glmc_ivec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L17705)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec4_clamp(v := input_v; minVal := input_minVal; maxVal := input_maxVal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:138](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_eb127e570c3cdf3e).

- [`math\linear\glmc_ivec4_copy`](../../docs/core_catalog/bindings/math.lm2#L9248)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec4_copy(a := input_a; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L22)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4c90df8eb8f464b1).

- [`math\linear\glmc_ivec4_distance`](../../docs/core_catalog/bindings/math.lm2#L9266)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec4_distance(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:126](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4522a13add486dbb).

- [`math\linear\glmc_ivec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L9285)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec4_distance2(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:122](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fad8944a682d792d).

- [`math\linear\glmc_ivec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L9041)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec4_maxadd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:82](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a6e1dd664e13fcd0).

- [`math\linear\glmc_ivec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L9048)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec4_maxsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:114](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f7817c3c703aa7ef).

- [`math\linear\glmc_ivec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L9055)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec4_maxv(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:130](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c49201ae03a05c30).

- [`math\linear\glmc_ivec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L9062)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec4_minadd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:86](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_418497449a5a38d2).

- [`math\linear\glmc_ivec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L9069)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec4_minsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:118](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_864f2d962c6beb8d).

- [`math\linear\glmc_ivec4_minv`](../../docs/core_catalog/bindings/math.lm2#L9076)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec4_minv(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:134](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L134)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3565a6ad25ad59ff).

- [`math\linear\glmc_ivec4_mul`](../../docs/core_catalog/bindings/math.lm2#L9083)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec4_mul(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:50](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4cade4ea3c759903).

- [`math\linear\glmc_ivec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L9090)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec4_muladd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:74](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_88dbfe435a6f20b4).

- [`math\linear\glmc_ivec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L17573)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec4_muladds(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:78](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_87cfb58129fc5239).

- [`math\linear\glmc_ivec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L9097)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec4_mulsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:106](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L106)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b4936d8c663a8328).

- [`math\linear\glmc_ivec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L17580)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec4_mulsubs(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:110](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3e8a5cdbbd0d1469).

- [`math\linear\glmc_ivec4_one`](../../docs/core_catalog/bindings/math.lm2#L9318)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec4_one(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a16091969862dda3).

- [`math\linear\glmc_ivec4_scale`](../../docs/core_catalog/bindings/math.lm2#L17661)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec4_scale(v := input_v; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:54](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d813951daf31790a).

- [`math\linear\glmc_ivec4_sub`](../../docs/core_catalog/bindings/math.lm2#L9104)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec4_sub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:42](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_81348f32155f6576).

- [`math\linear\glmc_ivec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L9111)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec4_subadd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:66](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f9d3640db81003a9).

- [`math\linear\glmc_ivec4_subadds`](../../docs/core_catalog/bindings/math.lm2#L17587)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec4_subadds(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0a4e60a0e34b8751).

- [`math\linear\glmc_ivec4_subs`](../../docs/core_catalog/bindings/math.lm2#L17668)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec4_subs(v := input_v; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:46](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b640f0726a4b9a1d).

- [`math\linear\glmc_ivec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L9118)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec4_subsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:90](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a75214a68e984407).

- [`math\linear\glmc_ivec4_subsubs`](../../docs/core_catalog/bindings/math.lm2#L17594)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec4_subsubs(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:94](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L94)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_344bf07e22e40624).

- [`math\linear\glmc_ivec4_zero`](../../docs/core_catalog/bindings/math.lm2#L9323)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_ivec4_zero(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ivec4.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0ec3518ba1f6d458).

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

- [`math\linear\glmc_perlin_vec2`](../../docs/core_catalog/bindings/math.lm2#L11894)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_perlin_vec2(point := input_point)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [noise.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/noise.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f81ffb214847ae2b).

- [`math\linear\glmc_vec2`](../../docs/core_catalog/bindings/math.lm2#L17822)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2(v := input_v; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0c34cc367c21567f).

- [`math\linear\glmc_vec2_abs`](../../docs/core_catalog/bindings/math.lm2#L11911)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_abs(v := input_v; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:190](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L190)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2a05319e13d68044).

- [`math\linear\glmc_vec2_add`](../../docs/core_catalog/bindings/math.lm2#L11449)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_add(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:62](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2fd38ae187f5663e).

- [`math\linear\glmc_vec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L11456)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_addadd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:98](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L98)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a5e92c438a92e0d4).

- [`math\linear\glmc_vec2_adds`](../../docs/core_catalog/bindings/math.lm2#L23206)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_adds(v := input_v; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:66](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_74bbd3a26d4a44a1).

- [`math\linear\glmc_vec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L11463)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_addsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:126](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3913b4c3806e8efa).

- [`math\linear\glmc_vec2_center`](../../docs/core_catalog/bindings/math.lm2#L11470)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_center(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:166](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L166)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e211504239fccafd).

- [`math\linear\glmc_vec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L23302)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_clamp(v := input_v; minval := input_minval; maxval := input_maxval)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:186](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L186)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2f7cd18e464e63f4).

- [`math\linear\glmc_vec2_complex_conjugate`](../../docs/core_catalog/bindings/math.lm2#L11737)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_complex_conjugate(a := input_a; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:234](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L234)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1a225652db4f68d2).

- [`math\linear\glmc_vec2_complex_div`](../../docs/core_catalog/bindings/math.lm2#L11477)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_complex_div(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:230](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L230)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4518f75d83fb3edf).

- [`math\linear\glmc_vec2_complex_mul`](../../docs/core_catalog/bindings/math.lm2#L11484)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_complex_mul(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:226](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L226)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2852f235d3b70fd6).

- [`math\linear\glmc_vec2_copy`](../../docs/core_catalog/bindings/math.lm2#L11743)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_copy(a := input_a; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fc16b3e07fc39a9b).

- [`math\linear\glmc_vec2_cross`](../../docs/core_catalog/bindings/math.lm2#L11798)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_cross(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:50](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_121f0363d438f6f3).

- [`math\linear\glmc_vec2_distance`](../../docs/core_catalog/bindings/math.lm2#L11804)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_distance(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:174](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L174)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6882403304de91a8).

- [`math\linear\glmc_vec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L11810)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_distance2(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:170](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L170)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_759c65595ad584f8).

- [`math\linear\glmc_vec2_div`](../../docs/core_catalog/bindings/math.lm2#L11491)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_div(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:90](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3c36fcda683ce77f).

- [`math\linear\glmc_vec2_divs`](../../docs/core_catalog/bindings/math.lm2#L23213)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_divs(v := input_v; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:94](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L94)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_97b8af3e6854c6c1).

- [`math\linear\glmc_vec2_dot`](../../docs/core_catalog/bindings/math.lm2#L11816)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_dot(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:46](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4a3acce88a41dbd1).

- [`math\linear\glmc_vec2_eq`](../../docs/core_catalog/bindings/math.lm2#L23101)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_eq(v := input_v; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7e47bcd0f6d7fcf0).

- [`math\linear\glmc_vec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L11787)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_eqv(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8d2c5dedc608d6b0).

- [`math\linear\glmc_vec2_fill`](../../docs/core_catalog/bindings/math.lm2#L23111)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_fill(v := input_v; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L22)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f8b21a25ccfacd10).

- [`math\linear\glmc_vec2_floor`](../../docs/core_catalog/bindings/math.lm2#L11917)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_floor(v := input_v; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:198](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L198)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_02490a3f4aaa6185).

- [`math\linear\glmc_vec2_fract`](../../docs/core_catalog/bindings/math.lm2#L11923)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_fract(v := input_v; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:194](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L194)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9cf4a89d71ad2b1b).

- [`math\linear\glmc_vec2_lerp`](../../docs/core_catalog/bindings/math.lm2#L23029)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_lerp(from := input_from; to := input_to; t := input_t; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:210](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L210)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_79c08a76d785325a).

- [`math\linear\glmc_vec2_make`](../../docs/core_catalog/bindings/math.lm2#L18218)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_make(src := input_src; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:238](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L238)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4e00c95d7519d9de).

- [`math\linear\glmc_vec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L11498)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_maxadd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:114](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_177a3b6e1ec05b6d).

- [`math\linear\glmc_vec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L11505)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_maxsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:138](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3103f2df07b1c82a).

- [`math\linear\glmc_vec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L11512)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_maxv(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:178](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L178)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dcad1a3e98cce583).

- [`math\linear\glmc_vec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L11519)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_minadd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:118](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_13246bbd7b6fcaae).

- [`math\linear\glmc_vec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L11526)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_minsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:142](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L142)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f131d32f6c00ef39).

- [`math\linear\glmc_vec2_minv`](../../docs/core_catalog/bindings/math.lm2#L11533)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_minv(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:182](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L182)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8a4a4987e816e0e6).

- [`math\linear\glmc_vec2_mods`](../../docs/core_catalog/bindings/math.lm2#L23220)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_mods(v := input_v; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:202](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L202)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8d8644d7ef1471dc).

- [`math\linear\glmc_vec2_mul`](../../docs/core_catalog/bindings/math.lm2#L11540)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_mul(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:78](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_45dc4ffd4678f7dc).

- [`math\linear\glmc_vec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L11547)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_muladd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:106](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L106)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e58b9179cc872d1b).

- [`math\linear\glmc_vec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L23131)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_muladds(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:110](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_285e016cadf3f276).

- [`math\linear\glmc_vec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L11554)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_mulsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:130](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4292f767c8ad20c0).

- [`math\linear\glmc_vec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L23138)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_mulsubs(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:134](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L134)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5d9fb0cb38fab667).

- [`math\linear\glmc_vec2_negate`](../../docs/core_catalog/bindings/math.lm2#L12073)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_negate(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:150](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L150)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3e07caee11c52755).

- [`math\linear\glmc_vec2_negate_to`](../../docs/core_catalog/bindings/math.lm2#L11929)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_negate_to(v := input_v; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:146](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L146)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e7ff280480b619ec).

- [`math\linear\glmc_vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L12041)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_norm(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bf04c6fccce28728).

- [`math\linear\glmc_vec2_norm2`](../../docs/core_catalog/bindings/math.lm2#L12046)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_norm2(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:54](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5a6a39aea6a47222).

- [`math\linear\glmc_vec2_normalize`](../../docs/core_catalog/bindings/math.lm2#L12078)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_normalize(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:154](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L154)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6896f2647298d69e).

- [`math\linear\glmc_vec2_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L11935)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_normalize_to(v := input_v; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:158](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L158)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_465f3aab8b91a80a).

- [`math\linear\glmc_vec2_one`](../../docs/core_catalog/bindings/math.lm2#L12083)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_one(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:42](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fbe942fb33385d46).

- [`math\linear\glmc_vec2_reflect`](../../docs/core_catalog/bindings/math.lm2#L11996)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_reflect(v := input_v; n := input_n; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:242](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L242)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c1f4c9bc1889cd59).

- [`math\linear\glmc_vec2_refract`](../../docs/core_catalog/bindings/math.lm2#L23070)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_refract(v := input_v; n := input_n; eta := input_eta; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:246](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L246)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_41fc7240a42f49c9).

- [`math\linear\glmc_vec2_rotate`](../../docs/core_catalog/bindings/math.lm2#L23186)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_rotate(v := input_v; angle := input_angle; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:162](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L162)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2527410e40a329fd).

- [`math\linear\glmc_vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L23227)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_scale(v := input_v; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:82](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a9f22638e04e7272).

- [`math\linear\glmc_vec2_scale_as`](../../docs/core_catalog/bindings/math.lm2#L23234)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_scale_as(v := input_v; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:86](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bcdc3f07846052a6).

- [`math\linear\glmc_vec2_step`](../../docs/core_catalog/bindings/math.lm2#L11877)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_step(edge := input_edge; x := input_x; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:214](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L214)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_28b6b0ccbd1b62b8).

- [`math\linear\glmc_vec2_stepr`](../../docs/core_catalog/bindings/math.lm2#L23166)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_stepr(edge := input_edge; x := input_x; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:222](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L222)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_52753903f860bfbf).

- [`math\linear\glmc_vec2_steps`](../../docs/core_catalog/bindings/math.lm2#L26834)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_steps(edge := input_edge; x := input_x; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:218](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L218)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_da6384c760edf75e).

- [`math\linear\glmc_vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L11561)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_sub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e9fcfda3e5ce8299).

- [`math\linear\glmc_vec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L11568)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_subadd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:102](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5548eb5a1184f7d7).

- [`math\linear\glmc_vec2_subs`](../../docs/core_catalog/bindings/math.lm2#L23241)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_subs(v := input_v; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:74](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6f026e57d76d087d).

- [`math\linear\glmc_vec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L11575)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_subsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:122](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4a32e44ac1a8c59f).

- [`math\linear\glmc_vec2_swap`](../../docs/core_catalog/bindings/math.lm2#L11858)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_swap(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:250](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L250)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e2d3be265221bb1f).

- [`math\linear\glmc_vec2_swizzle`](../../docs/core_catalog/bindings/math.lm2#L23323)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_swizzle(v := input_v; mask := input_mask; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:206](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L206)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8fefd0d0a0efe700).

- [`math\linear\glmc_vec2_zero`](../../docs/core_catalog/bindings/math.lm2#L12088)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec2_zero(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec2.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ce1bba3600930208).

<a id="family-v3"></a>
### Three-component vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v`, `src` | Input 3-component vectors (`vec3`). Array forms of `normalize` and `clamp` modify the vector in place; `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |
| `from`, `to`, `t` | Interpolation endpoints and parameter `t`; `edge`, `edge0`, `edge1` specify `step`/`smoothstep` thresholds. |
| `n`, `eta` | For reflection, `n` is the normal; for refraction, `eta` is the refractive-index ratio. `angle` is in radians and `axis` specifies the rotation axis. |

- [`math\linear\glmc_perlin_vec3`](../../docs/core_catalog/bindings/math.lm2#L12999)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_perlin_vec3(point := input_point)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [noise.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/noise.h#L22)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6642a6691b4c2a2d).

- [`math\linear\glmc_vec3`](../../docs/core_catalog/bindings/math.lm2#L25511)

  DEPRECATED! use _copy, _ucopy versions

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3(v4 := input_v4; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:16](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L16) · [vec3.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ac327a0b915f1933).

- [`math\linear\glmc_vec3_abs`](../../docs/core_catalog/bindings/math.lm2#L13026)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_abs(v := input_v; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:320](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L320)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_65d1c8d20041d55f).

- [`math\linear\glmc_vec3_add`](../../docs/core_catalog/bindings/math.lm2#L12471)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_add(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:78](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0d847aae4f1daf17).

- [`math\linear\glmc_vec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L12478)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_addadd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:114](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3ae07b7a47dc64ac).

- [`math\linear\glmc_vec3_adds`](../../docs/core_catalog/bindings/math.lm2#L24829)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_adds(v := input_v; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:82](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3e63b18f88d71543).

- [`math\linear\glmc_vec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L12485)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_addsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:142](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L142)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_151bb76620a6e032).

- [`math\linear\glmc_vec3_angle`](../../docs/core_catalog/bindings/math.lm2#L12829)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_angle(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:170](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L170)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6749051c4c1c305f).

- [`math\linear\glmc_vec3_broadcast`](../../docs/core_catalog/bindings/math.lm2#L26865)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_broadcast(val := input_val; d := input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:268](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L268)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1499a4d0efe2aac4).

- [`math\linear\glmc_vec3_center`](../../docs/core_catalog/bindings/math.lm2#L12492)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_center(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:190](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L190)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_10707de985e714e2).

- [`math\linear\glmc_vec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L24940)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_clamp(v := input_v; minVal := input_minVal; maxVal := input_maxVal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:210](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L210)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_43c023c0de2f1eef).

- [`math\linear\glmc_vec3_copy`](../../docs/core_catalog/bindings/math.lm2#L12767)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_copy(a := input_a; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_096ede779d6b6e99).

- [`math\linear\glmc_vec3_cross`](../../docs/core_catalog/bindings/math.lm2#L12499)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_cross(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:46](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_705c7076bc863a23).

- [`math\linear\glmc_vec3_crossn`](../../docs/core_catalog/bindings/math.lm2#L12506)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_crossn(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:50](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_73db2624c40f0eb5).

- [`math\linear\glmc_vec3_distance`](../../docs/core_catalog/bindings/math.lm2#L12835)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_distance(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:198](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L198)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e5ff0d162e217b91).

- [`math\linear\glmc_vec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L12841)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_distance2(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:194](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L194)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3145226fd4929151).

- [`math\linear\glmc_vec3_div`](../../docs/core_catalog/bindings/math.lm2#L12513)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_div(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:106](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L106)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_36ebd3ce53563a94).

- [`math\linear\glmc_vec3_divs`](../../docs/core_catalog/bindings/math.lm2#L24747)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_divs(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:110](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_659ab190f4f39d1b).

- [`math\linear\glmc_vec3_dot`](../../docs/core_catalog/bindings/math.lm2#L12847)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_dot(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:42](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e856fe4de6ce11ca).

- [`math\linear\glmc_vec3_eq`](../../docs/core_catalog/bindings/math.lm2#L24711)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_eq(v := input_v; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:276](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L276)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a05000f42cdedbee).

- [`math\linear\glmc_vec3_eq_all`](../../docs/core_catalog/bindings/math.lm2#L13188)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_eq_all(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:284](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L284)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bb2862a738924bc3).

- [`math\linear\glmc_vec3_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L24717)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_eq_eps(v := input_v; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:280](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L280)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b63c3491eb4de765).

- [`math\linear\glmc_vec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L12804)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_eqv(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:288](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L288)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_efd2148980cdf431).

- [`math\linear\glmc_vec3_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L12810)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_eqv_eps(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:292](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L292)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d12eb7c12a9af85f).

- [`math\linear\glmc_vec3_faceforward`](../../docs/core_catalog/bindings/math.lm2#L12981)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_faceforward(n := input_n; v := input_v; nref := input_nref; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:356](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L356)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cfce1f564a87ada9).

- [`math\linear\glmc_vec3_fill`](../../docs/core_catalog/bindings/math.lm2#L24727)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_fill(v := input_v; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:272](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L272)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d5eddaa5c909ebef).

- [`math\linear\glmc_vec3_floor`](../../docs/core_catalog/bindings/math.lm2#L13032)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_floor(v := input_v; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:328](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L328)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4edc31563e7f30c8).

- [`math\linear\glmc_vec3_fract`](../../docs/core_catalog/bindings/math.lm2#L13038)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_fract(v := input_v; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:324](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L324)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8b2aa2f90b48038b).

- [`math\linear\glmc_vec3_hadd`](../../docs/core_catalog/bindings/math.lm2#L13223)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_hadd(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:344](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L344)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_de5e15eed9795671).

- [`math\linear\glmc_vec3_isinf`](../../docs/core_catalog/bindings/math.lm2#L13193)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_isinf(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:308](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L308)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ddcd44c1147808d1).

- [`math\linear\glmc_vec3_isnan`](../../docs/core_catalog/bindings/math.lm2#L13198)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_isnan(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:304](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L304)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0a5718397d897000).

- [`math\linear\glmc_vec3_isvalid`](../../docs/core_catalog/bindings/math.lm2#L13203)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_isvalid(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:312](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L312)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ee6db4513f138ded).

- [`math\linear\glmc_vec3_lerp`](../../docs/core_catalog/bindings/math.lm2#L24343)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_lerp(from := input_from; to := input_to; t := input_t; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:218](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L218)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5a10f41f9ee9214c).

- [`math\linear\glmc_vec3_lerpc`](../../docs/core_catalog/bindings/math.lm2#L24351)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_lerpc(from := input_from; to := input_to; t := input_t; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:222](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L222)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2c7cc8a72d4d7d21).

- [`math\linear\glmc_vec3_make`](../../docs/core_catalog/bindings/math.lm2#L18236)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_make(src := input_src; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:352](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L352)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_99281e33b951065a).

- [`math\linear\glmc_vec3_max`](../../docs/core_catalog/bindings/math.lm2#L13228)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_max(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:296](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L296)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_899390e1f47e17f8).

- [`math\linear\glmc_vec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L12520)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_maxadd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:130](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_50cd869042e146a7).

- [`math\linear\glmc_vec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L12527)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_maxsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:154](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L154)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ce64f7e0fcd171f4).

- [`math\linear\glmc_vec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L12534)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_maxv(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:202](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L202)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_99fd04d46528114d).

- [`math\linear\glmc_vec3_min`](../../docs/core_catalog/bindings/math.lm2#L13233)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_min(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:300](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L300)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_66fa91a33fbef240).

- [`math\linear\glmc_vec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L12541)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_minadd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:134](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L134)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5e0075439ee60c37).

- [`math\linear\glmc_vec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L12548)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_minsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:158](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L158)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_026aa77dc64fd561).

- [`math\linear\glmc_vec3_minv`](../../docs/core_catalog/bindings/math.lm2#L12555)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_minv(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:206](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L206)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f7d602630bbd844a).

- [`math\linear\glmc_vec3_mix`](../../docs/core_catalog/bindings/math.lm2#L24359)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_mix(from := input_from; to := input_to; t := input_t; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:226](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L226)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_274f88a16b9ec0ec).

- [`math\linear\glmc_vec3_mixc`](../../docs/core_catalog/bindings/math.lm2#L24367)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_mixc(from := input_from; to := input_to; t := input_t; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:232](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L232)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_38a29847a60fbaca).

- [`math\linear\glmc_vec3_mods`](../../docs/core_catalog/bindings/math.lm2#L24836)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_mods(v := input_v; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:332](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L332)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c74f4a231dfe89ad).

- [`math\linear\glmc_vec3_mul`](../../docs/core_catalog/bindings/math.lm2#L12916)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_mul(a := input_a; b := input_b; d := input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:94](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L94)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f33f5c31007f92a9).

- [`math\linear\glmc_vec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L12562)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_muladd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:122](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_25825a4de19e31f0).

- [`math\linear\glmc_vec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L24754)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_muladds(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:126](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6ae4a7127413f7aa).

- [`math\linear\glmc_vec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L12569)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_mulsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:146](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L146)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c5480164ca865ad0).

- [`math\linear\glmc_vec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L24761)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_mulsubs(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:150](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L150)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1e94d1c9a2cae24d).

- [`math\linear\glmc_vec3_mulv`](../../docs/core_catalog/bindings/math.lm2#L12924)

  ext

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_mulv(a := input_a; b := input_b; d := input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.c:347](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/src/vec3.c#L347) · [vec3.h:260](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L260)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_53f6d801774f8f3a).

- [`math\linear\glmc_vec3_negate`](../../docs/core_catalog/bindings/math.lm2#L13311)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_negate(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:162](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L162)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_38673d1cc6ce16ce).

- [`math\linear\glmc_vec3_negate_to`](../../docs/core_catalog/bindings/math.lm2#L13044)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_negate_to(v := input_v; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:166](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L166)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5bc4d6afe337f37c).

- [`math\linear\glmc_vec3_norm`](../../docs/core_catalog/bindings/math.lm2#L13238)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_norm(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:54](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ee6435e0ba3646f0).

- [`math\linear\glmc_vec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L13243)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_norm2(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_49b6e4a532c46af1).

- [`math\linear\glmc_vec3_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L13248)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_norm_inf(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:66](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c7e90001bc13e89e).

- [`math\linear\glmc_vec3_norm_one`](../../docs/core_catalog/bindings/math.lm2#L13253)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_norm_one(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:62](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_da5fdb761d6397c2).

- [`math\linear\glmc_vec3_normalize`](../../docs/core_catalog/bindings/math.lm2#L13316)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_normalize(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:74](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_758e646e198dfb6f).

- [`math\linear\glmc_vec3_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L13050)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_normalize_to(v := input_v; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b2beb2155d684ae5).

- [`math\linear\glmc_vec3_one`](../../docs/core_catalog/bindings/math.lm2#L13321)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_one(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_949d7899a270f382).

- [`math\linear\glmc_vec3_ortho`](../../docs/core_catalog/bindings/math.lm2#L13056)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_ortho(v := input_v; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:214](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L214)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_744e61acb02b38df).

- [`math\linear\glmc_vec3_print`](../../docs/core_catalog/bindings/math.lm2#L23560)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_print(vec := input_vec; ostream := input_ostream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [io.h:35](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/io.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f32bc75ded7dd989).

- [`math\linear\glmc_vec3_proj`](../../docs/core_catalog/bindings/math.lm2#L12576)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_proj(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:186](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L186)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5e084cfb0bf0027a).

- [`math\linear\glmc_vec3_reflect`](../../docs/core_catalog/bindings/math.lm2#L13143)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_reflect(v := input_v; n := input_n; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:360](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L360)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_70c67ec459b62d8d).

- [`math\linear\glmc_vec3_refract`](../../docs/core_catalog/bindings/math.lm2#L24492)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_refract(v := input_v; n := input_n; eta := input_eta; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:364](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L364)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5ff8b5f35f486afa).

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
