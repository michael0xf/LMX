# Vectors — 3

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


<a id="family-v3"></a>
### Three-component vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v` | Input 3-component vectors (`vec3`). Array forms of `normalize` and `clamp` modify the vector in place; `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |
| `from`, `to`, `t`, `edge`, `edge0`, `edge1` | Interpolation endpoints and parameter `t`; `edge`, `edge0`, `edge1` specify `step`/`smoothstep` thresholds. |
| `angle`, `axis` | For reflection, `n` is the normal; for refraction, `eta` is the refractive-index ratio. `angle` is in radians and `axis` specifies the rotation axis. |
| `mask` | `pack`/`unpack` converts `len` vectors between array and structure representations into `dst`; `mask` selects components for `swizzle`. |

- [`math\linear\glmc_vec3_rotate`](../../docs/core_catalog/bindings/math.lm2#L24809)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_rotate(v := input_v; angle := input_angle; axis := input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:174](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L174)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_964137407eab76a3).

- [`math\linear\glmc_vec3_rotate_m3`](../../docs/core_catalog/bindings/math.lm2#L19627)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_rotate_m3(m := input_m; v := input_v; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:182](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L182)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fcc05bff28d8dd8b).

- [`math\linear\glmc_vec3_rotate_m4`](../../docs/core_catalog/bindings/math.lm2#L21106)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_rotate_m4(m := input_m; v := input_v; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:178](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L178)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4ed622c3e0088806).

- [`math\linear\glmc_vec3_scale`](../../docs/core_catalog/bindings/math.lm2#L24843)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_scale(v := input_v; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:98](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L98)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_735e8dfb2745dae5).

- [`math\linear\glmc_vec3_scale_as`](../../docs/core_catalog/bindings/math.lm2#L24850)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_scale_as(v := input_v; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:102](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_81497592774d5bec).

- [`math\linear\glmc_vec3_sign`](../../docs/core_catalog/bindings/math.lm2#L13062)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_sign(v := input_v; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:316](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L316)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2436e875cd71af0b).

- [`math\linear\glmc_vec3_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L24375)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_smoothinterp(from := input_from; to := input_to; t := input_t; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:250](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L250)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_09a80e002ee4a5cb).

- [`math\linear\glmc_vec3_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L24383)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_smoothinterpc(from := input_from; to := input_to; t := input_t; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:254](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L254)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8d95072ebc15df79).

- [`math\linear\glmc_vec3_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L12938)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_smoothstep(edge0 := input_edge0; edge1 := input_edge1; x := input_x; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:246](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L246)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f31c9550d7777fd0).

- [`math\linear\glmc_vec3_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L27099)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_smoothstep_uni(edge0 := input_edge0; edge1 := input_edge1; x := input_x; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:242](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L242)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8407edb77b5b75b9).

- [`math\linear\glmc_vec3_sqrt`](../../docs/core_catalog/bindings/math.lm2#L13068)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_sqrt(v := input_v; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:348](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L348)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_76d5ac459b8ffab1).

- [`math\linear\glmc_vec3_step`](../../docs/core_catalog/bindings/math.lm2#L12959)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_step(edge := input_edge; x := input_x; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:238](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L238)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_344bf0c75fc12e4c).

- [`math\linear\glmc_vec3_stepr`](../../docs/core_catalog/bindings/math.lm2#L24789)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_stepr(edge := input_edge; x := input_x; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:340](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L340)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1042a9970e967c1e).

- [`math\linear\glmc_vec3_steps`](../../docs/core_catalog/bindings/math.lm2#L26885)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_steps(edge := input_edge; x := input_x; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:336](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L336)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a7612204faf84174).

- [`math\linear\glmc_vec3_sub`](../../docs/core_catalog/bindings/math.lm2#L12583)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_sub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:86](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_288b7c39893b1cf3).

- [`math\linear\glmc_vec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L12590)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_subadd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:118](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_87f2481e73a86c33).

- [`math\linear\glmc_vec3_subs`](../../docs/core_catalog/bindings/math.lm2#L24857)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_subs(v := input_v; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:90](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_965923029aaf254d).

- [`math\linear\glmc_vec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L12597)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_subsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:138](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8ef0175dd6b3adee).

- [`math\linear\glmc_vec3_swap`](../../docs/core_catalog/bindings/math.lm2#L12889)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_swap(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:368](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L368)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1ce9085f46df01ef).

- [`math\linear\glmc_vec3_swizzle`](../../docs/core_catalog/bindings/math.lm2#L24961)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_swizzle(v := input_v; mask := input_mask; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:258](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L258)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c6be6c68a339fe57).

- [`math\linear\glmc_vec3_zero`](../../docs/core_catalog/bindings/math.lm2#L13326)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec3_zero(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9ba35fcde2634a75).

- [`math\linear\glms_cross`](../../docs/core_catalog/bindings/math.lm2#L13446)

  vec3 cross product

  **Result:** destination

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_cross(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:1001](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L1001) · [vec3.h:1012](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L1012)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_171dfead5822f570).

- [`math\linear\glms_dot`](../../docs/core_catalog/bindings/math.lm2#L13547)

  vec3 dot product

  **Result:** dot product

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_dot(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:1018](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L1018) · [vec3.h:1029](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L1029)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_30ae0ea4f7fa0edb).

- [`math\linear\glms_normalize`](../../docs/core_catalog/bindings/math.lm2#L13975)

  normalize vec3 and store result in same vec

  **Result:** normalized vector

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_normalize(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:1033](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L1033) · [vec3.h:1043](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L1043)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b91dd39bad6795c8).

- [`math\linear\glms_perlin_vec3`](../../docs/core_catalog/bindings/math.lm2#L13954)

  Classic perlin noise

  **Result:** perlin noise value

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_perlin_vec3(point := input_point)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [noise.h:33](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/noise.h#L33) · [noise.h:41](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/noise.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a4b46fc31a5dac65).

- [`math\linear\glms_vec3`](../../docs/core_catalog/bindings/math.lm2#L15253)

  init vec3 using vec4

  **Result:** destination

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec3(v4 := input_v4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3.h:113](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L113) · [vec3.h:121](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ee95f5079bdaa764).

- [`math\linear\glms_vec3_`](../../docs/core_catalog/bindings/math.lm2#L7760)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec3_(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [applesimd.h:118](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/applesimd.h#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_eb0e0e52f27d13e2).

- [`math\linear\glms_vec3_abs`](../../docs/core_catalog/bindings/math.lm2#L13980)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec3_abs(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec3-ext.h:217](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3-ext.h#L217)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_457aef206fa9b61d).

<a id="family-v4"></a>
### Four-component vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v`, `src` | Input 4-component vectors (`vec4`). Array forms of `normalize` and `clamp` modify the vector in place; `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |
| `from`, `to`, `t`, `edge`, `edge0`, `edge1` | Interpolation endpoints and parameter `t`; `edge`, `edge0`, `edge1` specify `step`/`smoothstep` thresholds. |
| `n`, `eta` | For reflection, `n` is the normal; for refraction, `eta` is the refractive-index ratio. `angle` is in radians and `axis` specifies the rotation axis. |
| `mask` | `pack`/`unpack` converts `len` vectors between array and structure representations into `dst`; `mask` selects components for `swizzle`. |

- [`math\linear\glmc_vec4`](../../docs/core_catalog/bindings/math.lm2#L24919)

  DEPRECATED! use _copy, _ucopy versions

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4(v3 := input_v3; last := input_last; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:16](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L16) · [vec4.h:27](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7abc67b1d9d5bdfe).

- [`math\linear\glmc_vec4_abs`](../../docs/core_catalog/bindings/math.lm2#L14624)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_abs(v := input_v; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:297](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L297)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b7a370573d7036a3).

- [`math\linear\glmc_vec4_add`](../../docs/core_catalog/bindings/math.lm2#L14136)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_add(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:79](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L79)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_eb8f1c253eceeb05).

- [`math\linear\glmc_vec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L14143)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_addadd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:115](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L115)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_70b7c1060c9be319).

- [`math\linear\glmc_vec4_adds`](../../docs/core_catalog/bindings/math.lm2#L25791)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_adds(v := input_v; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:83](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a7bcb48e265017aa).

- [`math\linear\glmc_vec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L14150)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_addsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:143](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L143)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0612415b6a0c0534).

- [`math\linear\glmc_vec4_broadcast`](../../docs/core_catalog/bindings/math.lm2#L26959)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_broadcast(val := input_val; d := input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:245](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L245)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4a681f264ac3ddfe).

- [`math\linear\glmc_vec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L25887)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_clamp(v := input_v; minVal := input_minVal; maxVal := input_maxVal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:187](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L187)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_093785655921f3c1).

- [`math\linear\glmc_vec4_copy`](../../docs/core_catalog/bindings/math.lm2#L14630)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_copy(v := input_v; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:43](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bf94e7c58306287c).

- [`math\linear\glmc_vec4_copy3`](../../docs/core_catalog/bindings/math.lm2#L25528)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_copy3(v := input_v; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:39](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2a3a672e6225e5b1).

- [`math\linear\glmc_vec4_cubic`](../../docs/core_catalog/bindings/math.lm2#L26942)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_cubic(s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:231](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L231)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_28ce63fe2b4eb443).

- [`math\linear\glmc_vec4_distance`](../../docs/core_catalog/bindings/math.lm2#L14409)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_distance(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:171](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L171)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6b8660890fe1ebab).

- [`math\linear\glmc_vec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L14415)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_distance2(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:175](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_654da458de57a833).

- [`math\linear\glmc_vec4_div`](../../docs/core_catalog/bindings/math.lm2#L14157)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_div(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:107](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_872bf3768b6ef37a).

- [`math\linear\glmc_vec4_divs`](../../docs/core_catalog/bindings/math.lm2#L25798)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_divs(v := input_v; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:111](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L111)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1c63d790a8e8c865).

- [`math\linear\glmc_vec4_dot`](../../docs/core_catalog/bindings/math.lm2#L14421)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_dot(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:51](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_47a0e10dffdf4d3f).

- [`math\linear\glmc_vec4_eq`](../../docs/core_catalog/bindings/math.lm2#L25700)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_eq(v := input_v; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:253](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L253)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9247743fad1448da).

- [`math\linear\glmc_vec4_eq_all`](../../docs/core_catalog/bindings/math.lm2#L14792)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_eq_all(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:261](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L261)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_df679d6c7ca2af79).

- [`math\linear\glmc_vec4_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L25706)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_eq_eps(v := input_v; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:257](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L257)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_de05b05dd4737db1).

- [`math\linear\glmc_vec4_eqv`](../../docs/core_catalog/bindings/math.lm2#L14392)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_eqv(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:265](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L265)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_753ce1edf96f2be2).

- [`math\linear\glmc_vec4_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L14398)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_eqv_eps(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:269](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L269)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3c0d13c571132bfa).

- [`math\linear\glmc_vec4_fill`](../../docs/core_catalog/bindings/math.lm2#L25716)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_fill(v := input_v; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:249](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L249)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7ac50038683f8e7b).

- [`math\linear\glmc_vec4_floor`](../../docs/core_catalog/bindings/math.lm2#L14636)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_floor(v := input_v; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:305](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L305)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7ef7e7102f70738d).

- [`math\linear\glmc_vec4_fract`](../../docs/core_catalog/bindings/math.lm2#L14642)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_fract(v := input_v; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:301](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L301)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d05777e907140571).

- [`math\linear\glmc_vec4_hadd`](../../docs/core_catalog/bindings/math.lm2#L14827)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_hadd(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:321](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L321)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_383f8d715e9ae223).

- [`math\linear\glmc_vec4_isinf`](../../docs/core_catalog/bindings/math.lm2#L14797)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_isinf(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:285](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L285)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8e084092172a529c).

- [`math\linear\glmc_vec4_isnan`](../../docs/core_catalog/bindings/math.lm2#L14802)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_isnan(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:281](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L281)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e57b22321bd2fbda).

- [`math\linear\glmc_vec4_isvalid`](../../docs/core_catalog/bindings/math.lm2#L14807)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_isvalid(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:289](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L289)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d60e330e61617168).

- [`math\linear\glmc_vec4_lerp`](../../docs/core_catalog/bindings/math.lm2#L25543)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_lerp(from := input_from; to := input_to; t := input_t; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:191](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L191)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a5761f866583cb62).

- [`math\linear\glmc_vec4_lerpc`](../../docs/core_catalog/bindings/math.lm2#L25551)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_lerpc(from := input_from; to := input_to; t := input_t; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:195](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L195)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3580faa2788ad989).

- [`math\linear\glmc_vec4_make`](../../docs/core_catalog/bindings/math.lm2#L18254)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_make(src := input_src; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:329](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L329)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_da30287bc14efbf0).

- [`math\linear\glmc_vec4_max`](../../docs/core_catalog/bindings/math.lm2#L14832)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_max(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:273](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L273)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_35c9f5a8e265324c).

- [`math\linear\glmc_vec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L14164)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_maxadd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:131](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dedafefc066bc40f).

- [`math\linear\glmc_vec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L14171)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_maxsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:155](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L155)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_89511c50fdec2535).

- [`math\linear\glmc_vec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L14178)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_maxv(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:179](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L179)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_28ff990343845ef3).

- [`math\linear\glmc_vec4_min`](../../docs/core_catalog/bindings/math.lm2#L14837)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_min(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:277](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L277)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e9b62fdebe0beda5).

- [`math\linear\glmc_vec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L14185)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_minadd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:135](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3beffdc7eb6e4e12).

- [`math\linear\glmc_vec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L14192)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_minsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:159](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L159)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4b9d64131fcd64f3).

- [`math\linear\glmc_vec4_minv`](../../docs/core_catalog/bindings/math.lm2#L14199)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_minv(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:183](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L183)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_13293f96e3f00005).

- [`math\linear\glmc_vec4_mix`](../../docs/core_catalog/bindings/math.lm2#L25559)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_mix(from := input_from; to := input_to; t := input_t; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:199](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L199)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0e7755162fbe26d7).

- [`math\linear\glmc_vec4_mixc`](../../docs/core_catalog/bindings/math.lm2#L25567)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_mixc(from := input_from; to := input_to; t := input_t; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:205](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L205)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9daeeaef6d273018).

- [`math\linear\glmc_vec4_mods`](../../docs/core_catalog/bindings/math.lm2#L25805)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_mods(v := input_v; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:309](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L309)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ec50f2ab641d64cb).

- [`math\linear\glmc_vec4_mul`](../../docs/core_catalog/bindings/math.lm2#L14474)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_mul(a := input_a; b := input_b; d := input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:95](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ff313e58121f2b77).

- [`math\linear\glmc_vec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L14206)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_muladd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:123](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L123)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fa1221f6b1a4a580).

- [`math\linear\glmc_vec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L25736)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_muladds(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:127](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fe7346e73a5dd8d9).

- [`math\linear\glmc_vec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L14213)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_mulsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:147](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L147)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7170537208da2085).

- [`math\linear\glmc_vec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L25743)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_mulsubs(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:151](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ee3531dbdafa897f).

- [`math\linear\glmc_vec4_mulv`](../../docs/core_catalog/bindings/math.lm2#L14482)

  ext

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_mulv(a := input_a; b := input_b; d := input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.c:311](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/src/vec4.c#L311) · [vec4.h:237](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L237)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7b3d811911805cba).

- [`math\linear\glmc_vec4_negate`](../../docs/core_catalog/bindings/math.lm2#L14915)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_negate(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:163](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L163)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_062589d4f16cfa65).

- [`math\linear\glmc_vec4_negate_to`](../../docs/core_catalog/bindings/math.lm2#L14648)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_negate_to(v := input_v; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:167](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L167)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c1d342b731dd817d).

- [`math\linear\glmc_vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L14842)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_norm(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:55](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8bf9eddad400e29a).

- [`math\linear\glmc_vec4_norm2`](../../docs/core_catalog/bindings/math.lm2#L14847)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_norm2(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:59](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_185c16506eb04bec).

- [`math\linear\glmc_vec4_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L14852)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_norm_inf(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:67](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fd6c26a8b2f52a89).

- [`math\linear\glmc_vec4_norm_one`](../../docs/core_catalog/bindings/math.lm2#L14857)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_norm_one(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:63](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5c95d9efc60a1e33).

- [`math\linear\glmc_vec4_normalize`](../../docs/core_catalog/bindings/math.lm2#L14920)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_normalize(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:75](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e2bd0d138650146d).

- [`math\linear\glmc_vec4_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L14654)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_normalize_to(v := input_v; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:71](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bd7bb17ff8a315d9).

- [`math\linear\glmc_vec4_one`](../../docs/core_catalog/bindings/math.lm2#L14925)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_one(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:35](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_10a25949cc0b395b).

- [`math\linear\glmc_vec4_print`](../../docs/core_catalog/bindings/math.lm2#L25416)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_print(vec := input_vec; ostream := input_ostream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [io.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/io.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_01817173fa9dc0d3).

- [`math\linear\glmc_vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L14747)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_reflect(v := input_v; n := input_n; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:333](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L333)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5a065f13e1bd52d5).

- [`math\linear\glmc_vec4_refract`](../../docs/core_catalog/bindings/math.lm2#L25669)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_refract(v := input_v; n := input_n; eta := input_eta; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:337](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L337)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_579c21bfb3b70999).

- [`math\linear\glmc_vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L25812)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_scale(v := input_v; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:99](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4e2ab882f79caca6).

- [`math\linear\glmc_vec4_scale_as`](../../docs/core_catalog/bindings/math.lm2#L25819)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_scale_as(v := input_v; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:103](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L103)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e1686c00d6674e51).

- [`math\linear\glmc_vec4_sign`](../../docs/core_catalog/bindings/math.lm2#L14660)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_sign(v := input_v; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:293](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L293)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_97709c87fb4bc107).

- [`math\linear\glmc_vec4_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L25575)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_smoothinterp(from := input_from; to := input_to; t := input_t; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:223](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L223)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a4b49599ccaa9800).

- [`math\linear\glmc_vec4_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L25583)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_smoothinterpc(from := input_from; to := input_to; t := input_t; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:227](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L227)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_20561a6fb5eb230f).

- [`math\linear\glmc_vec4_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L14496)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_smoothstep(edge0 := input_edge0; edge1 := input_edge1; x := input_x; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:219](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L219)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1641ef5cb9b02d10).

- [`math\linear\glmc_vec4_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L27137)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_smoothstep_uni(edge0 := input_edge0; edge1 := input_edge1; x := input_x; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:215](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L215)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d50d945646880e16).

- [`math\linear\glmc_vec4_sqrt`](../../docs/core_catalog/bindings/math.lm2#L14666)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_sqrt(v := input_v; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:325](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L325)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b810d97b29be37d3).

- [`math\linear\glmc_vec4_step`](../../docs/core_catalog/bindings/math.lm2#L14517)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_step(edge := input_edge; x := input_x; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:211](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L211)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4657ec759c1b2d8b).

- [`math\linear\glmc_vec4_stepr`](../../docs/core_catalog/bindings/math.lm2#L25771)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_stepr(edge := input_edge; x := input_x; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:317](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L317)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a55f284599e472cf).

- [`math\linear\glmc_vec4_steps`](../../docs/core_catalog/bindings/math.lm2#L26979)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_steps(edge := input_edge; x := input_x; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:313](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L313)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_31b299ade369b05f).

- [`math\linear\glmc_vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L14220)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_sub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:87](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_06647fe36487f62e).

- [`math\linear\glmc_vec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L14227)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_subadd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:119](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L119)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a0e3bd7d530605da).

- [`math\linear\glmc_vec4_subs`](../../docs/core_catalog/bindings/math.lm2#L25826)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_subs(v := input_v; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:91](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_263acc641d3bf3ca).

- [`math\linear\glmc_vec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L14234)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_subsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:139](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L139)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cab26d2e4f219397).

- [`math\linear\glmc_vec4_swap`](../../docs/core_catalog/bindings/math.lm2#L14455)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_swap(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:341](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L341)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_821563afe1916533).

- [`math\linear\glmc_vec4_swizzle`](../../docs/core_catalog/bindings/math.lm2#L25908)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_swizzle(v := input_v; mask := input_mask; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:235](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L235)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_490d4bc32a314fc3).

- [`math\linear\glmc_vec4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L14672)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_ucopy(v := input_v; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:47](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a0ebfb9678c0f564).

- [`math\linear\glmc_vec4_zero`](../../docs/core_catalog/bindings/math.lm2#L14930)

  **Call shape:**

  ```lm2
  math\linear\cglm\glmc_vec4_zero(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec4.h:31](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0f72216fc6f39b60).

- [`math\linear\glms_perlin_vec4`](../../docs/core_catalog/bindings/math.lm2#L15158)

  Classic perlin noise

  **Result:** perlin noise value

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_perlin_vec4(point := input_point)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [noise.h:21](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/noise.h#L21) · [noise.h:29](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/noise.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_47e0082feda965bf).

- [`math\linear\glms_plane_normalize`](../../docs/core_catalog/bindings/math.lm2#L15147)

  normalizes a plane

  **Result:** normalized plane

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_plane_normalize(plane := input_plane)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [plane.h:27](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/plane.h#L27) · [plane.h:35](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/plane.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d4960171311af15a).

<a id="family-iv2"></a>
### Two-component integer vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v`, `src` | Input vectors of 2 integer components (`ivec2`); array `clamp` modifies it in place, while `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |
| `dst`, `len` | `pack`/`unpack` converts `len` vectors between array and structure representations into `dst`; `mask` selects components for `swizzle`. |

- [`math\linear\glms_ivec2`](../../docs/core_catalog/bindings/math.lm2#L9540)

  init ivec2 using ivec3 or ivec4

  **Result:** destination

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec2(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:74](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L74) · [ivec2.h:82](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_813038b6eb65600d).

- [`math\linear\glms_ivec2_`](../../docs/core_catalog/bindings/math.lm2#L11396)

  pack an array of ivec2 into an array of ivec2s

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec2_(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:88](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L88) · [ivec2.h:97](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_438349d0c6cb00f8).

- [`math\linear\glms_ivec2_abs`](../../docs/core_catalog/bindings/math.lm2#L8398)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec2_abs(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:702](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L702)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_80ad61ca3ee96454).

- [`math\linear\glms_ivec2_add`](../../docs/core_catalog/bindings/math.lm2#L8308)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec2_add(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:187](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L187)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_56ec08dd59e2946b).

- [`math\linear\glms_ivec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L8234)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec2_addadd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:325](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L325)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1a6020b99d6f3833).

- [`math\linear\glms_ivec2_addadds`](../../docs/core_catalog/bindings/math.lm2#L17085)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec2_addadds(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:342](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L342)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ec51f6bc7a165ca5).

- [`math\linear\glms_ivec2_adds`](../../docs/core_catalog/bindings/math.lm2#L17053)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec2_adds(v := input_v; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:202](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L202)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2ec57a150c8401d9).

- [`math\linear\glms_ivec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L8241)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec2_addsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:495](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L495)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5857271aa4084c5e).

- [`math\linear\glms_ivec2_addsubs`](../../docs/core_catalog/bindings/math.lm2#L17092)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec2_addsubs(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:512](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L512)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1097ab0ae85b3c2b).

- [`math\linear\glms_ivec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L17134)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec2_clamp(v := input_v; minVal := input_minVal; maxVal := input_maxVal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:689](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L689)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9af7ebd3e4a4442b).

- [`math\linear\glms_ivec2_cross`](../../docs/core_catalog/bindings/math.lm2#L8377)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec2_cross(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:174](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L174)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bede2ee9c3fc43b2).

- [`math\linear\glms_ivec2_distance`](../../docs/core_catalog/bindings/math.lm2#L8366)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec2_distance(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:607](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L607)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b72871360feb2e70).

- [`math\linear\glms_ivec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L8383)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec2_distance2(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:594](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L594)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e2c6ef968e5a03f9).

- [`math\linear\glms_ivec2_div`](../../docs/core_catalog/bindings/math.lm2#L8314)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec2_div(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:277](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L277)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dd3dafd4f19f5b2c).

- [`math\linear\glms_ivec2_divs`](../../docs/core_catalog/bindings/math.lm2#L17059)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec2_divs(v := input_v; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:292](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L292)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6ed968fd0e2b526d).

- [`math\linear\glms_ivec2_dot`](../../docs/core_catalog/bindings/math.lm2#L8389)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec2_dot(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:158](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L158)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f0ebe09f10f19729).

- [`math\linear\glms_ivec2_eq`](../../docs/core_catalog/bindings/math.lm2#L17042)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec2_eq(v := input_v; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:633](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L633)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_42fef36fe882a07a).

- [`math\linear\glms_ivec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L8355)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec2_eqv(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:645](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L645)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1b74f1f7b61daa4b).

- [`math\linear\glms_ivec2_fill`](../../docs/core_catalog/bindings/math.lm2#L16776)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec2_fill(val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:619](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L619)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_25e9cd32caf94178).

- [`math\linear\glms_ivec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L8248)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec2_maxadd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:427](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L427)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_87d4bd8eba2bde78).

- [`math\linear\glms_ivec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L8255)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec2_maxsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:563](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L563)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b5efd8d7508cd50d).

- [`math\linear\glms_ivec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L8320)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec2_maxv(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:658](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L658)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9933cc105e534c89).

- [`math\linear\glms_ivec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L8262)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec2_minadd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:444](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L444)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e6041d2b90cf8799).

- [`math\linear\glms_ivec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L8269)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec2_minsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:580](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L580)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_64e615ff072a4287).

- [`math\linear\glms_ivec2_minv`](../../docs/core_catalog/bindings/math.lm2#L8326)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec2_minv(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:673](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L673)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1f7dc9b1bc8014b4).

- [`math\linear\glms_ivec2_mod`](../../docs/core_catalog/bindings/math.lm2#L8332)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec2_mod(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:307](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L307)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2f18fe755afcf5de).

- [`math\linear\glms_ivec2_mul`](../../docs/core_catalog/bindings/math.lm2#L8338)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec2_mul(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:247](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L247)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d653bb9bead227d7).

- [`math\linear\glms_ivec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L8276)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec2_muladd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:393](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L393)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_554701327206b5ca).

- [`math\linear\glms_ivec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L17099)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec2_muladds(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:410](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L410)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_344f8d81e329f6fd).

- [`math\linear\glms_ivec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L8283)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec2_mulsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:529](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L529)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_35990844016726f0).

- [`math\linear\glms_ivec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L17106)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec2_mulsubs(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:546](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L546)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8c51273c80bbc65f).

- [`math\linear\glms_ivec2_one`](../../docs/core_catalog/bindings/math.lm2#L27639)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec2_one()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [ivec2.h:142](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L142)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d213acac722be01f).

- [`math\linear\glms_ivec2_pack`](../../docs/core_catalog/bindings/math.lm2#L17873)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec2_pack(dst := input_dst; src := input_src; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:97](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c70859e2783ae367).

- [`math\linear\glms_ivec2_print`](../../docs/core_catalog/bindings/math.lm2#L17030)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec2_print(vec := input_vec; ostream := input_ostream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [io.h:84](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/io.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0605bcb56a5f5514).

- [`math\linear\glms_ivec2_scale`](../../docs/core_catalog/bindings/math.lm2#L17065)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec2_scale(v := input_v; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:262](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L262)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d4e2ae255f58110e).

- [`math\linear\glms_ivec2_sub`](../../docs/core_catalog/bindings/math.lm2#L8344)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec2_sub(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:217](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L217)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c08ae1e3b47f41d8).

- [`math\linear\glms_ivec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L8290)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec2_subadd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:359](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L359)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ee932213ebff2538).

- [`math\linear\glms_ivec2_subadds`](../../docs/core_catalog/bindings/math.lm2#L17113)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec2_subadds(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:376](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b232892dcb172a24).

- [`math\linear\glms_ivec2_subs`](../../docs/core_catalog/bindings/math.lm2#L17071)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec2_subs(v := input_v; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:232](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L232)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dccaf2880f1b2e79).

- [`math\linear\glms_ivec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L8297)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec2_subsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:461](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L461)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_28e0babb24f63b57).

- [`math\linear\glms_ivec2_subsubs`](../../docs/core_catalog/bindings/math.lm2#L17120)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec2_subsubs(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:478](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L478)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4fe30fc36881df5c).

- [`math\linear\glms_ivec2_unpack`](../../docs/core_catalog/bindings/math.lm2#L17860)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec2_unpack(dst := input_dst; src := input_src; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec2.h:114](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8544584ac4ec0cfa).

- [`math\linear\glms_ivec2_zero`](../../docs/core_catalog/bindings/math.lm2#L27644)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec2_zero()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [ivec2.h:129](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L129)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e98b27b83d933802).

<a id="family-iv3"></a>
### Three-component integer vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v`, `src` | Input vectors of 3 integer components (`ivec3`); array `clamp` modifies it in place, while `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |
| `dst`, `len` | `pack`/`unpack` converts `len` vectors between array and structure representations into `dst`; `mask` selects components for `swizzle`. |

- [`math\linear\glms_ivec3`](../../docs/core_catalog/bindings/math.lm2#L9489)

  init ivec3 using ivec4

  **Result:** destination

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec3(v4 := input_v4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:74](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L74) · [ivec3.h:82](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ccc0ce92f63c0623).

- [`math\linear\glms_ivec3_`](../../docs/core_catalog/bindings/math.lm2#L11402)

  pack an array of ivec3 into an array of ivec3s

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec3_(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:88](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L88) · [ivec3.h:97](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8de817da840f6000).

- [`math\linear\glms_ivec3_abs`](../../docs/core_catalog/bindings/math.lm2#L8993)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec3_abs(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:719](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L719)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_504ae1572969a5f4).

- [`math\linear\glms_ivec3_add`](../../docs/core_catalog/bindings/math.lm2#L8909)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec3_add(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:202](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L202)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_63eb0a3163da92bb).

- [`math\linear\glms_ivec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L8835)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec3_addadd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:342](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L342)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6e224b8a6c612d92).

- [`math\linear\glms_ivec3_addadds`](../../docs/core_catalog/bindings/math.lm2#L17468)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec3_addadds(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:359](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L359)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6e21e9df2e29dc43).

- [`math\linear\glms_ivec3_adds`](../../docs/core_catalog/bindings/math.lm2#L17436)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec3_adds(v := input_v; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:217](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L217)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_68a2e7bdbaeb90b7).

- [`math\linear\glms_ivec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L8842)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec3_addsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:512](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L512)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0df256a5b224574a).

- [`math\linear\glms_ivec3_addsubs`](../../docs/core_catalog/bindings/math.lm2#L17475)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec3_addsubs(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:529](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L529)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_60f1214e5fd89ef8).

- [`math\linear\glms_ivec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L17517)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec3_clamp(v := input_v; minVal := input_minVal; maxVal := input_maxVal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:706](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L706)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dbe01074bbeb0b9c).

- [`math\linear\glms_ivec3_distance`](../../docs/core_catalog/bindings/math.lm2#L8967)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec3_distance(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:624](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L624)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ec3a17f8aef0550b).

- [`math\linear\glms_ivec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L8978)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec3_distance2(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:611](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L611)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_574749e61a2a09e2).

- [`math\linear\glms_ivec3_div`](../../docs/core_catalog/bindings/math.lm2#L8915)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec3_div(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:292](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L292)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b9396b5089d9d1c8).

- [`math\linear\glms_ivec3_divs`](../../docs/core_catalog/bindings/math.lm2#L17442)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec3_divs(v := input_v; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:307](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L307)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ebfa8d3e8ac5656a).

- [`math\linear\glms_ivec3_dot`](../../docs/core_catalog/bindings/math.lm2#L8984)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec3_dot(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:158](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L158)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e68deeff8750fa8a).

- [`math\linear\glms_ivec3_eq`](../../docs/core_catalog/bindings/math.lm2#L17425)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec3_eq(v := input_v; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:650](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L650)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e94ec4ca15ddee30).

- [`math\linear\glms_ivec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L8956)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec3_eqv(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:662](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L662)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_55e0dd213851bef7).

- [`math\linear\glms_ivec3_fill`](../../docs/core_catalog/bindings/math.lm2#L16785)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec3_fill(val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:636](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L636)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4156aa026a09644a).

- [`math\linear\glms_ivec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L8849)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec3_maxadd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:444](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L444)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fe77667afb46db98).

- [`math\linear\glms_ivec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L8856)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec3_maxsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:580](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L580)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_53ecfd876df7d6c6).

- [`math\linear\glms_ivec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L8921)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec3_maxv(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:675](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L675)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c608326292be055a).

- [`math\linear\glms_ivec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L8863)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec3_minadd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:461](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L461)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_20e43de99aad01d4).

- [`math\linear\glms_ivec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L8870)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec3_minsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:597](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L597)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_87b2c09680dfc722).

- [`math\linear\glms_ivec3_minv`](../../docs/core_catalog/bindings/math.lm2#L8927)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec3_minv(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:690](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L690)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b1df7cc5f98cc18e).

- [`math\linear\glms_ivec3_mod`](../../docs/core_catalog/bindings/math.lm2#L8933)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec3_mod(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:324](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L324)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4c33ea2ef8d69271).

- [`math\linear\glms_ivec3_mul`](../../docs/core_catalog/bindings/math.lm2#L8939)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec3_mul(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:262](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L262)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9b4db4a4e8e286c3).

- [`math\linear\glms_ivec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L8877)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec3_muladd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:410](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L410)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_549fe0de1d5dd782).

- [`math\linear\glms_ivec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L17482)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec3_muladds(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:427](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L427)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_83b9734749f3b4e4).

- [`math\linear\glms_ivec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L8884)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec3_mulsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:546](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L546)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9683c50655de9592).

- [`math\linear\glms_ivec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L17489)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec3_mulsubs(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:563](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L563)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_34ee37956730fc0f).

- [`math\linear\glms_ivec3_norm`](../../docs/core_catalog/bindings/math.lm2#L9002)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec3_norm(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:189](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L189)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6d32a0a5ae6fcebc).

- [`math\linear\glms_ivec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L9007)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec3_norm2(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:175](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e3839883fc4909a7).

- [`math\linear\glms_ivec3_one`](../../docs/core_catalog/bindings/math.lm2#L27652)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec3_one()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [ivec3.h:142](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L142)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1cd6f9987d7fd5d7).

- [`math\linear\glms_ivec3_pack`](../../docs/core_catalog/bindings/math.lm2#L17899)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec3_pack(dst := input_dst; src := input_src; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:97](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_31ba2fd71c28ed02).

- [`math\linear\glms_ivec3_print`](../../docs/core_catalog/bindings/math.lm2#L17400)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec3_print(vec := input_vec; ostream := input_ostream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [io.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/io.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d8ddb5be0ac3c7cf).

- [`math\linear\glms_ivec3_scale`](../../docs/core_catalog/bindings/math.lm2#L17448)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec3_scale(v := input_v; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:277](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L277)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_54eb9903a5581250).

- [`math\linear\glms_ivec3_sub`](../../docs/core_catalog/bindings/math.lm2#L8945)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec3_sub(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:232](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L232)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4d3055d4f7d7ad99).

- [`math\linear\glms_ivec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L8891)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec3_subadd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:376](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_04590704e13869b5).

- [`math\linear\glms_ivec3_subadds`](../../docs/core_catalog/bindings/math.lm2#L17496)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec3_subadds(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:393](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L393)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_24c6ee2bba2e17c1).

- [`math\linear\glms_ivec3_subs`](../../docs/core_catalog/bindings/math.lm2#L17454)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec3_subs(v := input_v; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:247](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L247)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e7421cc0064257d7).

- [`math\linear\glms_ivec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L8898)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec3_subsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:478](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L478)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_16d277ba3bbc26f5).

- [`math\linear\glms_ivec3_subsubs`](../../docs/core_catalog/bindings/math.lm2#L17503)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec3_subsubs(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:495](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L495)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f51b3a4eb14fe1fd).

- [`math\linear\glms_ivec3_unpack`](../../docs/core_catalog/bindings/math.lm2#L17886)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec3_unpack(dst := input_dst; src := input_src; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec3.h:114](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_375ef378f51dbb9c).

- [`math\linear\glms_ivec3_zero`](../../docs/core_catalog/bindings/math.lm2#L27657)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec3_zero()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [ivec3.h:129](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L129)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_17443aa362ded5c2).

<a id="family-iv4"></a>
### Four-component integer vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v`, `src` | Input vectors of 4 integer components (`ivec4`); array `clamp` modifies it in place, while `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |
| `dst`, `len` | `pack`/`unpack` converts `len` vectors between array and structure representations into `dst`; `mask` selects components for `swizzle`. |

- [`math\linear\glms_ivec4`](../../docs/core_catalog/bindings/math.lm2#L17414)

  init ivec4 using ivec3

  **Result:** destination

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec4(v3 := input_v3; last := input_last)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:66](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L66) · [ivec4.h:75](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b6e7fd51febd3329).

- [`math\linear\glms_ivec4_`](../../docs/core_catalog/bindings/math.lm2#L11408)

  pack an array of ivec4 into an array of ivec4s

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec4_(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:81](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L81) · [ivec4.h:90](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bb5145c17ad5307d).

- [`math\linear\glms_ivec4_abs`](../../docs/core_catalog/bindings/math.lm2#L9478)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec4_abs(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:582](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L582)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2c7bd45b9b324170).

- [`math\linear\glms_ivec4_add`](../../docs/core_catalog/bindings/math.lm2#L9423)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec4_add(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:150](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L150)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e5702213a24b1ce2).

- [`math\linear\glms_ivec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L9349)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec4_addadd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:243](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L243)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f690030ceddc690b).

- [`math\linear\glms_ivec4_addadds`](../../docs/core_catalog/bindings/math.lm2#L17762)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec4_addadds(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:260](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L260)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2c2d5edf65dcde89).

- [`math\linear\glms_ivec4_adds`](../../docs/core_catalog/bindings/math.lm2#L17736)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec4_adds(v := input_v; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:165](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_716106faa6929ea5).

- [`math\linear\glms_ivec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L9356)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec4_addsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:413](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L413)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_786bbd368522c6c5).

- [`math\linear\glms_ivec4_addsubs`](../../docs/core_catalog/bindings/math.lm2#L17769)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec4_addsubs(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:430](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L430)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_be12bedecf0a3c47).

- [`math\linear\glms_ivec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L17811)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec4_clamp(v := input_v; minVal := input_minVal; maxVal := input_maxVal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:569](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L569)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9968aeb1b59c423b).

- [`math\linear\glms_ivec4_distance`](../../docs/core_catalog/bindings/math.lm2#L9458)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec4_distance(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:525](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L525)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7578ed40e2e2bdb5).

- [`math\linear\glms_ivec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L9469)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec4_distance2(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:512](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L512)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a82c8f2ca133bf75).

- [`math\linear\glms_ivec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L9363)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec4_maxadd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:345](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L345)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9a9904c301a412de).

- [`math\linear\glms_ivec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L9370)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec4_maxsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:481](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L481)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_badebb3422fc47e7).

- [`math\linear\glms_ivec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L9429)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec4_maxv(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:538](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L538)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6eed71288f0307d4).

- [`math\linear\glms_ivec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L9377)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec4_minadd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:362](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L362)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3637e7448c3f0b69).

- [`math\linear\glms_ivec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L9384)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec4_minsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:498](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L498)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1ca6aedbbed4095b).

- [`math\linear\glms_ivec4_minv`](../../docs/core_catalog/bindings/math.lm2#L9435)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec4_minv(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:553](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L553)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b514b53f019ca002).

- [`math\linear\glms_ivec4_mul`](../../docs/core_catalog/bindings/math.lm2#L9441)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec4_mul(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:210](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L210)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b8a7f2fc4ec93f09).

- [`math\linear\glms_ivec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L9391)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec4_muladd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:311](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L311)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0a7f404ba499fa82).

- [`math\linear\glms_ivec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L17776)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec4_muladds(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:328](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L328)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7698f12dd6b31dce).

- [`math\linear\glms_ivec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L9398)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec4_mulsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:447](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L447)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7adb909e89c13471).

- [`math\linear\glms_ivec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L17783)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec4_mulsubs(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:464](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L464)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_98948854cad31388).

- [`math\linear\glms_ivec4_one`](../../docs/core_catalog/bindings/math.lm2#L27665)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec4_one()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [ivec4.h:135](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9de8ca8d56c67faf).

- [`math\linear\glms_ivec4_pack`](../../docs/core_catalog/bindings/math.lm2#L17925)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec4_pack(dst := input_dst; src := input_src; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:90](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d199febb71634391).

- [`math\linear\glms_ivec4_print`](../../docs/core_catalog/bindings/math.lm2#L17724)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec4_print(vec := input_vec; ostream := input_ostream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [io.h:56](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/io.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_80afe3662856579e).

- [`math\linear\glms_ivec4_scale`](../../docs/core_catalog/bindings/math.lm2#L17742)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec4_scale(v := input_v; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:225](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L225)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_04b2526c38b12994).

- [`math\linear\glms_ivec4_sub`](../../docs/core_catalog/bindings/math.lm2#L9447)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec4_sub(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:180](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L180)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_53c278f0f54416ae).

- [`math\linear\glms_ivec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L9405)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec4_subadd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:277](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L277)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c39dd3244c8af110).

- [`math\linear\glms_ivec4_subadds`](../../docs/core_catalog/bindings/math.lm2#L17790)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec4_subadds(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:294](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L294)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_70d38c807958e3d2).

- [`math\linear\glms_ivec4_subs`](../../docs/core_catalog/bindings/math.lm2#L17748)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec4_subs(v := input_v; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:195](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L195)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_12917d86a2211145).

- [`math\linear\glms_ivec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L9412)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec4_subsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:379](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L379)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_99f9b24c5df7b1e9).

- [`math\linear\glms_ivec4_subsubs`](../../docs/core_catalog/bindings/math.lm2#L17797)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec4_subsubs(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:396](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L396)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f22d54d2be3d6ff0).

- [`math\linear\glms_ivec4_unpack`](../../docs/core_catalog/bindings/math.lm2#L17912)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec4_unpack(dst := input_dst; src := input_src; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ivec4.h:107](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_be7645672f5c410c).

- [`math\linear\glms_ivec4_zero`](../../docs/core_catalog/bindings/math.lm2#L27670)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_ivec4_zero()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [ivec4.h:122](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a1d19ee99e4ea579).

<a id="family-v2"></a>
### Two-component vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v`, `src` | Input 2-component vectors (`vec2`). Array forms of `normalize` and `clamp` modify the vector in place; `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |
| `from`, `to`, `t`, `edge` | Interpolation endpoints and parameter `t`; `edge`, `edge0`, `edge1` specify `step`/`smoothstep` thresholds. |
| `n`, `eta`, `angle` | For reflection, `n` is the normal; for refraction, `eta` is the refractive-index ratio. `angle` is in radians and `axis` specifies the rotation axis. |
| `dst`, `len` | `pack`/`unpack` converts `len` vectors between array and structure representations into `dst`; `mask` selects components for `swizzle`. |

- [`math\linear\glms_perlin_vec2`](../../docs/core_catalog/bindings/math.lm2#L12340)

  Classic perlin noise

  **Result:** perlin noise value

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_perlin_vec2(point := input_point)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [noise.h:45](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/noise.h#L45) · [noise.h:53](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/noise.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e7688779b84e8705).

- [`math\linear\glms_vec2`](../../docs/core_catalog/bindings/math.lm2#L14031)

  init vec2 using vec2

  **Result:** destination

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2(v3 := input_v3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:77](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L77) · [vec2.h:85](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_66f80bdb67c7950a).

- [`math\linear\glms_vec2_`](../../docs/core_catalog/bindings/math.lm2#L7799)

  fill a vector with specified value

  **Result:** dest

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2-ext.h:46](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L46) · [vec2-ext.h:54](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b9ad6f4297e968b4).

- [`math\linear\glms_vec2_abs`](../../docs/core_catalog/bindings/math.lm2#L12349)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_abs(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2-ext.h:201](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L201)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9bf7b55cc4bf30d9).

- [`math\linear\glms_vec2_add`](../../docs/core_catalog/bindings/math.lm2#L12236)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_add(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:220](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L220)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c63262bdfbd2df91).

- [`math\linear\glms_vec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L12137)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_addadd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:357](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L357)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_29a3ca306e53fa43).

- [`math\linear\glms_vec2_adds`](../../docs/core_catalog/bindings/math.lm2#L23414)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_adds(a := input_a; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:235](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L235)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b8e07de14a0ca3a6).

- [`math\linear\glms_vec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L12144)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_addsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:469](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L469)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2853a040e2749551).

- [`math\linear\glms_vec2_center`](../../docs/core_catalog/bindings/math.lm2#L12242)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_center(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:588](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L588)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_451211045032c1ad).

- [`math\linear\glms_vec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L23523)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_clamp(v := input_v; minVal := input_minVal; maxVal := input_maxVal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:660](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L660)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e7262b6b427ae35a).

- [`math\linear\glms_vec2_complex_conjugate`](../../docs/core_catalog/bindings/math.lm2#L12225)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_complex_conjugate(a := input_a; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2-ext.h:332](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L332)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_446a4b0a596caadd).

- [`math\linear\glms_vec2_complex_div`](../../docs/core_catalog/bindings/math.lm2#L12151)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_complex_div(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2-ext.h:319](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L319)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8b0cc0768307d6b9).

- [`math\linear\glms_vec2_complex_mul`](../../docs/core_catalog/bindings/math.lm2#L12158)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_complex_mul(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2-ext.h:305](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L305)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2da922a1aed3167f).

- [`math\linear\glms_vec2_cross`](../../docs/core_catalog/bindings/math.lm2#L12300)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_cross(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:177](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L177)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7a389e2953773a8c).

- [`math\linear\glms_vec2_distance`](../../docs/core_catalog/bindings/math.lm2#L12306)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_distance(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:603](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L603)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_240adb1a3f987b6f).

- [`math\linear\glms_vec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L12312)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_distance2(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:616](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L616)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e35a79950647b5dd).

- [`math\linear\glms_vec2_div`](../../docs/core_catalog/bindings/math.lm2#L12248)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_div(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:325](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L325)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a8c4a8ee6c5dacd4).

- [`math\linear\glms_vec2_divs`](../../docs/core_catalog/bindings/math.lm2#L23420)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_divs(a := input_a; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:340](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L340)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_15916f463889a6ac).

- [`math\linear\glms_vec2_dot`](../../docs/core_catalog/bindings/math.lm2#L12318)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_dot(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:161](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2e98ac174b5f65d8).

- [`math\linear\glms_vec2_eq`](../../docs/core_catalog/bindings/math.lm2#L23459)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_eq(v := input_v; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2-ext.h:68](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dbd4f2cf5c5395e3).

- [`math\linear\glms_vec2_eq_all`](../../docs/core_catalog/bindings/math.lm2#L12388)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_eq_all(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2-ext.h:91](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_844a65f983593474).

- [`math\linear\glms_vec2_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L23465)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_eq_eps(v := input_v; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2-ext.h:80](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0f8df5c981747252).

- [`math\linear\glms_vec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L12283)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_eqv(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2-ext.h:103](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L103)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e4be5fd895d588db).

- [`math\linear\glms_vec2_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L12289)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_eqv_eps(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2-ext.h:115](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L115)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8998b675f55f7c13).

- [`math\linear\glms_vec2_fill`](../../docs/core_catalog/bindings/math.lm2#L16682)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_fill(val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2-ext.h:54](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b0aed6727f075498).

- [`math\linear\glms_vec2_floor`](../../docs/core_catalog/bindings/math.lm2#L12354)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_floor(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2-ext.h:229](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L229)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_970663e5033b7e5d).

- [`math\linear\glms_vec2_fract`](../../docs/core_catalog/bindings/math.lm2#L12359)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_fract(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2-ext.h:215](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L215)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_65452a45c072f512).

- [`math\linear\glms_vec2_isinf`](../../docs/core_catalog/bindings/math.lm2#L12393)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_isinf(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2-ext.h:161](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dcaa5e3aaceaef76).

- [`math\linear\glms_vec2_isnan`](../../docs/core_catalog/bindings/math.lm2#L12398)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_isnan(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2-ext.h:149](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L149)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d6664421e77b8d10).

- [`math\linear\glms_vec2_isvalid`](../../docs/core_catalog/bindings/math.lm2#L12404)

  check if all items are valid number you should only use this in DEBUG mode or very critical asserts

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_isvalid(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2-ext.h:165](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L165) · [vec2-ext.h:173](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L173)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2f298bb0f68aa142).

- [`math\linear\glms_vec2_lerp`](../../docs/core_catalog/bindings/math.lm2#L23386)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_lerp(from := input_from; to := input_to; t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:677](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L677)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5f68f9bfab7dc3f3).

- [`math\linear\glms_vec2_make`](../../docs/core_catalog/bindings/math.lm2#L9631)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_make(src := input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:706](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L706)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6d3d3f18eb7d7962).

- [`math\linear\glms_vec2_max`](../../docs/core_catalog/bindings/math.lm2#L12431)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_max(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2-ext.h:126](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_02f65dd15da76318).

- [`math\linear\glms_vec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L12165)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_maxadd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:421](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L421)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_96c19d69469293d3).

- [`math\linear\glms_vec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L12172)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_maxsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:517](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L517)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2c00c4a50addf0df).

- [`math\linear\glms_vec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L12254)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_maxv(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:629](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L629)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dd2e188c3e1da98d).

- [`math\linear\glms_vec2_min`](../../docs/core_catalog/bindings/math.lm2#L12437)

  min value of vector

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_min(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2-ext.h:130](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L130) · [vec2-ext.h:137](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L137)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1867a13ee3c830ec).

- [`math\linear\glms_vec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L12179)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_minadd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:437](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L437)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c09e6bb505ad1b81).

- [`math\linear\glms_vec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L12186)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_minsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:533](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L533)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_379835b20a6816f4).

- [`math\linear\glms_vec2_minv`](../../docs/core_catalog/bindings/math.lm2#L12260)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_minv(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:644](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L644)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4c04734d61a2e5ab).

- [`math\linear\glms_vec2_mods`](../../docs/core_catalog/bindings/math.lm2#L23476)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_mods(v := input_v; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2-ext.h:244](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L244)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d6085eb278378135).

- [`math\linear\glms_vec2_mul`](../../docs/core_catalog/bindings/math.lm2#L12266)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_mul(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:280](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L280)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9b2e5e684a940b83).

- [`math\linear\glms_vec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L12193)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_muladd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:389](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L389)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2a9e871aa1eb0468).

- [`math\linear\glms_vec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L23502)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_muladds(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:405](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L405)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a2cf06b9cdde0a3e).

- [`math\linear\glms_vec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L12200)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_mulsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:485](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L485)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0ebe9c94a3203416).

- [`math\linear\glms_vec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L23509)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_mulsubs(a := input_a; s := input_s; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:501](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L501)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fb2718ce7d4af2bc).

- [`math\linear\glms_vec2_negate`](../../docs/core_catalog/bindings/math.lm2#L12364)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_negate(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:546](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L546)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7579391013c6b047).

- [`math\linear\glms_vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L12442)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_norm(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:207](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L207)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_43d031813649a84e).

- [`math\linear\glms_vec2_norm2`](../../docs/core_catalog/bindings/math.lm2#L12447)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_norm2(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:194](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L194)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5ddda5006cd3f2be).

- [`math\linear\glms_vec2_normalize`](../../docs/core_catalog/bindings/math.lm2#L12369)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_normalize(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:559](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L559)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d0738e2cd1deaeed).

- [`math\linear\glms_vec2_one`](../../docs/core_catalog/bindings/math.lm2#L27765)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_one()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [vec2.h:145](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0b0143f4f2bbd4b6).

- [`math\linear\glms_vec2_pack`](../../docs/core_catalog/bindings/math.lm2#L18404)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_pack(dst := input_dst; src := input_src; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:100](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_af6f4bf1c2fa4fd7).

- [`math\linear\glms_vec2_print`](../../docs/core_catalog/bindings/math.lm2#L23342)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_print(vec := input_vec; ostream := input_ostream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [io.h:77](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/io.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bce2e49332aeb36b).

- [`math\linear\glms_vec2_reflect`](../../docs/core_catalog/bindings/math.lm2#L12458)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_reflect(v := input_v; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:721](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L721)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_150ee855018e3350).

- [`math\linear\glms_vec2_refract`](../../docs/core_catalog/bindings/math.lm2#L23402)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_refract(v := input_v; n := input_n; eta := input_eta; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:743](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L743)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6bc7bfbeff5edf80).

- [`math\linear\glms_vec2_rotate`](../../docs/core_catalog/bindings/math.lm2#L23448)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_rotate(v := input_v; angle := input_angle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:573](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L573)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_52b82817fa5f76cc).

- [`math\linear\glms_vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L23482)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_scale(v := input_v; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:295](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L295)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bc9ecc484b4667f8).

- [`math\linear\glms_vec2_scale_as`](../../docs/core_catalog/bindings/math.lm2#L23488)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_scale_as(v := input_v; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:310](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L310)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c824c0b0a84a2f1e).

- [`math\linear\glms_vec2_sign`](../../docs/core_catalog/bindings/math.lm2#L12374)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_sign(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2-ext.h:187](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L187)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9aa3cd0b583f7371).

- [`math\linear\glms_vec2_sqrt`](../../docs/core_catalog/bindings/math.lm2#L12379)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_sqrt(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2-ext.h:290](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L290)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c307186d531311fc).

- [`math\linear\glms_vec2_step`](../../docs/core_catalog/bindings/math.lm2#L12329)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_step(edge := input_edge; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:692](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L692)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_12317491c1846fe6).

- [`math\linear\glms_vec2_stepr`](../../docs/core_catalog/bindings/math.lm2#L23437)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_stepr(edge := input_edge; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2-ext.h:276](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L276)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6a73e2f9c73a89bd).

- [`math\linear\glms_vec2_steps`](../../docs/core_catalog/bindings/math.lm2#L26854)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_steps(edge := input_edge; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2-ext.h:260](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L260)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_81c0d7cb70619b4f).

- [`math\linear\glms_vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L12272)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_sub(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:250](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L250)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_319fbc87d2f7c946).

- [`math\linear\glms_vec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L12207)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_subadd(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:373](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L373)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_19a4351380e847c0).

- [`math\linear\glms_vec2_subs`](../../docs/core_catalog/bindings/math.lm2#L23426)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_subs(a := input_a; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:265](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L265)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2b5851bf44a68274).

- [`math\linear\glms_vec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L12214)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_subsub(a := input_a; b := input_b; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:453](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L453)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b845c40ba807418d).

- [`math\linear\glms_vec2_unpack`](../../docs/core_catalog/bindings/math.lm2#L18391)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_unpack(dst := input_dst; src := input_src; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [vec2.h:117](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L117)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_25b0be152f3f7409).

- [`math\linear\glms_vec2_zero`](../../docs/core_catalog/bindings/math.lm2#L27770)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_vec2_zero()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [vec2.h:132](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L132)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_16ea3c649ce85359).

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
