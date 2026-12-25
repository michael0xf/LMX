# Vectors — 3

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

- [`math.linear\glmc_vec3_rotate`](../../docs/core_catalog/bindings/math.lm2#L20561)

  **Call shape [`glmc_vec3_rotate`](../../docs/core_catalog/bindings/math.lm2#L20561):**

  ```lm2
  math.linear\cglm\glmc_vec3_rotate(input_v input_angle input_axis)
  ```

  **C implementation:** [vec3.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-235)

  Source: [vec3.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-174) · [LMX adapter: math.lm2:20553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20553) · [vec3.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-235)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_964137407eab76a3).

  <a id="reading-method-capi_964137407eab76a3"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_rotate_m3`](../../docs/core_catalog/bindings/math.lm2#L16077)

  **Call shape [`glmc_vec3_rotate_m3`](../../docs/core_catalog/bindings/math.lm2#L16077):**

  ```lm2
  math.linear\cglm\glmc_vec3_rotate_m3(input_m input_v input_dest)
  ```

  **C implementation:** [vec3.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-247)

  Source: [vec3.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-182) · [LMX adapter: math.lm2:16063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16063) · [vec3.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-247)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fcc05bff28d8dd8b).

  <a id="reading-method-capi_fcc05bff28d8dd8b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_rotate_m4`](../../docs/core_catalog/bindings/math.lm2#L17983)

  **Call shape [`glmc_vec3_rotate_m4`](../../docs/core_catalog/bindings/math.lm2#L17983):**

  ```lm2
  math.linear\cglm\glmc_vec3_rotate_m4(input_m input_v input_dest)
  ```

  **C implementation:** [vec3.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-241)

  Source: [vec3.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-178) · [LMX adapter: math.lm2:17976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17976) · [vec3.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-241)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4ed622c3e0088806).

  <a id="reading-method-capi_4ed622c3e0088806"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_scale`](../../docs/core_catalog/bindings/math.lm2#L20595)

  **Call shape [`glmc_vec3_scale`](../../docs/core_catalog/bindings/math.lm2#L20595):**

  ```lm2
  math.linear\cglm\glmc_vec3_scale(input_v input_s input_dest)
  ```

  **C implementation:** [vec3.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-121)

  Source: [vec3.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-98) · [LMX adapter: math.lm2:20573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20573) · [vec3.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-121)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_735e8dfb2745dae5).

  <a id="reading-method-capi_735e8dfb2745dae5"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_scale_as`](../../docs/core_catalog/bindings/math.lm2#L20602)

  **Call shape [`glmc_vec3_scale_as`](../../docs/core_catalog/bindings/math.lm2#L20602):**

  ```lm2
  math.linear\cglm\glmc_vec3_scale_as(input_v input_s input_dest)
  ```

  **C implementation:** [vec3.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-127)

  Source: [vec3.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-102) · [LMX adapter: math.lm2:20573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20573) · [vec3.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-127)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_81497592774d5bec).

  <a id="reading-method-capi_81497592774d5bec"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_sign`](../../docs/core_catalog/bindings/math.lm2#L25985)

  **Call shape [`glmc_vec3_sign`](../../docs/core_catalog/bindings/math.lm2#L25985):**

  ```lm2
  math.linear\cglm\glmc_vec3_sign(input_v input_dest)
  ```

  **C implementation:** [vec3.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-429)

  Source: [vec3.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-316) · [LMX adapter: math.lm2:25944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25944) · [vec3.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-316) · [LMX adapter: math.lm2:25944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25944)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2436e875cd71af0b).

  <a id="reading-method-capi_2436e875cd71af0b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L21075)

  **Call shape [`glmc_vec3_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L21075):**

  ```lm2
  math.linear\cglm\glmc_vec3_smoothinterp(input_from input_to input_t input_dest)
  ```

  **C implementation:** [vec3.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-331)

  Source: [vec3.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-250) · [LMX adapter: math.lm2:21034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21034) · [vec3.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-331)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_09a80e002ee4a5cb).

  <a id="reading-method-capi_09a80e002ee4a5cb"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L21083)

  **Call shape [`glmc_vec3_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L21083):**

  ```lm2
  math.linear\cglm\glmc_vec3_smoothinterpc(input_from input_to input_t input_dest)
  ```

  **C implementation:** [vec3.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-337)

  Source: [vec3.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-254) · [LMX adapter: math.lm2:21034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21034) · [vec3.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-337)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8d95072ebc15df79).

  <a id="reading-method-capi_8d95072ebc15df79"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L25867)

  **Call shape [`glmc_vec3_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L25867):**

  ```lm2
  math.linear\cglm\glmc_vec3_smoothstep(input_edge0 input_edge1 input_x input_dest)
  ```

  **C implementation:** [vec3.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-325)

  Source: [vec3.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-246) · [LMX adapter: math.lm2:25860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25860) · [vec3.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-325)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f31c9550d7777fd0).

  <a id="reading-method-capi_f31c9550d7777fd0"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L13579)

  **Call shape [`glmc_vec3_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L13579):**

  ```lm2
  math.linear\cglm\glmc_vec3_smoothstep_uni(input_edge0 input_edge1 input_x input_dest)
  ```

  **C implementation:** [vec3.c:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-319)

  Source: [vec3.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-242) · [LMX adapter: math.lm2:13571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13571) · [vec3.c:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-319)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8407edb77b5b75b9).

  <a id="reading-method-capi_8407edb77b5b75b9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_sqrt`](../../docs/core_catalog/bindings/math.lm2#L25991)

  **Call shape [`glmc_vec3_sqrt`](../../docs/core_catalog/bindings/math.lm2#L25991):**

  ```lm2
  math.linear\cglm\glmc_vec3_sqrt(input_v input_dest)
  ```

  **C implementation:** [vec3.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-477)

  Source: [vec3.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-348) · [LMX adapter: math.lm2:25944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25944) · [vec3.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-477)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_76d5ac459b8ffab1).

  <a id="reading-method-capi_76d5ac459b8ffab1"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_step`](../../docs/core_catalog/bindings/math.lm2#L25886)

  **Call shape [`glmc_vec3_step`](../../docs/core_catalog/bindings/math.lm2#L25886):**

  ```lm2
  math.linear\cglm\glmc_vec3_step(input_edge input_x input_dest)
  ```

  **C implementation:** [vec3.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-313)

  Source: [vec3.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-238) · [LMX adapter: math.lm2:25880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25880) · [vec3.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-313)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_344bf0c75fc12e4c).

  <a id="reading-method-capi_344bf0c75fc12e4c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_stepr`](../../docs/core_catalog/bindings/math.lm2#L20541)

  **Call shape [`glmc_vec3_stepr`](../../docs/core_catalog/bindings/math.lm2#L20541):**

  ```lm2
  math.linear\cglm\glmc_vec3_stepr(input_edge input_x input_dest)
  ```

  **C implementation:** [vec3.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-465)

  Source: [vec3.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-340) · [LMX adapter: math.lm2:20533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20533) · [vec3.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-465)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1042a9970e967c1e).

  <a id="reading-method-capi_1042a9970e967c1e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_steps`](../../docs/core_catalog/bindings/math.lm2#L13997)

  **Call shape [`glmc_vec3_steps`](../../docs/core_catalog/bindings/math.lm2#L13997):**

  ```lm2
  math.linear\cglm\glmc_vec3_steps(input_edge input_x input_dest)
  ```

  **C implementation:** [vec3.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-459)

  Source: [vec3.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-336) · [LMX adapter: math.lm2:13990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13990) · [vec3.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-459)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a7612204faf84174).

  <a id="reading-method-capi_a7612204faf84174"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_sub`](../../docs/core_catalog/bindings/math.lm2#L25522)

  **Call shape [`glmc_vec3_sub`](../../docs/core_catalog/bindings/math.lm2#L25522):**

  ```lm2
  math.linear\cglm\glmc_vec3_sub(input_a input_b input_dest)
  ```

  **C implementation:** [vec3.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-103)

  Source: [vec3.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-86) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25404) · [vec3.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-103)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_288b7c39893b1cf3).

  <a id="reading-method-capi_288b7c39893b1cf3"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L25529)

  **Call shape [`glmc_vec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L25529):**

  ```lm2
  math.linear\cglm\glmc_vec3_subadd(input_a input_b input_dest)
  ```

  **C implementation:** [vec3.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-151)

  Source: [vec3.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-118) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25404) · [vec3.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-151)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_87f2481e73a86c33).

  <a id="reading-method-capi_87f2481e73a86c33"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_subs`](../../docs/core_catalog/bindings/math.lm2#L20609)

  **Call shape [`glmc_vec3_subs`](../../docs/core_catalog/bindings/math.lm2#L20609):**

  ```lm2
  math.linear\cglm\glmc_vec3_subs(input_v input_s input_dest)
  ```

  **C implementation:** [vec3.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-109)

  Source: [vec3.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-90) · [LMX adapter: math.lm2:20573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20573) · [vec3.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-109)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_965923029aaf254d).

  <a id="reading-method-capi_965923029aaf254d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L25536)

  **Call shape [`glmc_vec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L25536):**

  ```lm2
  math.linear\cglm\glmc_vec3_subsub(input_a input_b input_dest)
  ```

  **C implementation:** [vec3.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-181)

  Source: [vec3.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-138) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25404) · [vec3.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-181)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8ef0175dd6b3adee).

  <a id="reading-method-capi_8ef0175dd6b3adee"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_swap`](../../docs/core_catalog/bindings/math.lm2#L25823)

  **Call shape [`glmc_vec3_swap`](../../docs/core_catalog/bindings/math.lm2#L25823):**

  ```lm2
  math.linear\cglm\glmc_vec3_swap(input_a input_b)
  ```

  **C implementation:** [vec3.c:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-507)

  Source: [vec3.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-368) · [LMX adapter: math.lm2:25818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25818) · [vec3.c:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-507)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1ce9085f46df01ef).

  <a id="reading-method-capi_1ce9085f46df01ef"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_swizzle`](../../docs/core_catalog/bindings/math.lm2#L20718)

  **Call shape [`glmc_vec3_swizzle`](../../docs/core_catalog/bindings/math.lm2#L20718):**

  ```lm2
  math.linear\cglm\glmc_vec3_swizzle(input_v input_mask input_dest)
  ```

  **C implementation:** [vec3.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-343)

  Source: [vec3.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-258) · [LMX adapter: math.lm2:20710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20710) · [vec3.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-343)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c6be6c68a339fe57).

  <a id="reading-method-capi_c6be6c68a339fe57"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec3_zero`](../../docs/core_catalog/bindings/math.lm2#L26247)

  **Call shape [`glmc_vec3_zero`](../../docs/core_catalog/bindings/math.lm2#L26247):**

  ```lm2
  math.linear\cglm\glmc_vec3_zero(input_v)
  ```

  **C implementation:** [vec3.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-25)

  Source: [vec3.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-34) · [LMX adapter: math.lm2:26228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26228) · [vec3.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9ba35fcde2634a75).

  <a id="reading-method-capi_9ba35fcde2634a75"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_cross`](../../docs/core_catalog/bindings/math.lm2#L26374)

  vec3 cross product

  **Result:** destination

  **Call shape [`glms_cross`](../../docs/core_catalog/bindings/math.lm2#L26374):**

  ```lm2
  math.linear\cglm\glms_cross(input_a input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this is just convenient wrapper

  </details>

  **Implementation in header:** [vec3.h:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1012) · [LMX adapter: math.lm2:26366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26366)

  Source: [vec3.h:1001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1001) · [LMX adapter: math.lm2:26366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26366) · [vec3.h:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1012) · [LMX adapter: math.lm2:26366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26366)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_171dfead5822f570).

  <a id="reading-method-capi_171dfead5822f570"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_dot`](../../docs/core_catalog/bindings/math.lm2#L26468)

  vec3 dot product

  **Result:** dot product

  **Call shape [`glms_dot`](../../docs/core_catalog/bindings/math.lm2#L26468):**

  ```lm2
  math.linear\cglm\glms_dot(input_a input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this is just convenient wrapper

  </details>

  **Implementation in header:** [vec3.h:1029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1029) · [LMX adapter: math.lm2:26460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26460)

  Source: [vec3.h:1018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1018) · [LMX adapter: math.lm2:26460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26460) · [vec3.h:1029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1029) · [LMX adapter: math.lm2:26460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26460)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_30ae0ea4f7fa0edb).

  <a id="reading-method-capi_30ae0ea4f7fa0edb"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_normalize`](../../docs/core_catalog/bindings/math.lm2#L26913)

  normalize vec3 and store result in same vec

  **Result:** normalized vector

  **Call shape [`glms_normalize`](../../docs/core_catalog/bindings/math.lm2#L26913):**

  ```lm2
  math.linear\cglm\glms_normalize(input_v)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this is just convenient wrapper

  </details>

  **Implementation in header:** [vec3.h:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1043) · [LMX adapter: math.lm2:26906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26906)

  Source: [vec3.h:1033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1033) · [LMX adapter: math.lm2:26906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26906) · [vec3.h:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1043) · [LMX adapter: math.lm2:26906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26906)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b91dd39bad6795c8).

  <a id="reading-method-capi_b91dd39bad6795c8"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_perlin_vec3`](../../docs/core_catalog/bindings/math.lm2#L26892)

  Classic perlin noise

  **Result:** perlin noise value

  **Call shape [`glms_perlin_vec3`](../../docs/core_catalog/bindings/math.lm2#L26892):**

  ```lm2
  math.linear\cglm\glms_perlin_vec3(input_point)
  ```

  **Implementation in header:** [noise.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fnoise.h&lang=en#line-41) · [LMX adapter: math.lm2:26885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26885)

  Source: [noise.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fnoise.h&lang=en#line-33) · [LMX adapter: math.lm2:26885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26885) · [noise.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fnoise.h&lang=en#line-41) · [LMX adapter: math.lm2:26885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26885)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a4b46fc31a5dac65).

  <a id="reading-method-capi_a4b46fc31a5dac65"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec3`](../../docs/core_catalog/bindings/math.lm2#L28330)

  init vec3 using vec4

  **Result:** destination

  **Call shape [`glms_vec3`](../../docs/core_catalog/bindings/math.lm2#L28330):**

  ```lm2
  math.linear\cglm\glms_vec3(input_v4)
  ```

  <a id="worked-capi_ee95f5079bdaa764"></a>
  **LMX example · `glms_vec3`**

  Collect the inputs of `glms_vec3` in one method description.

  ```lm2
  ReadGlmsVec3:
      v4 :math.linear\cglm\vec4s
      return: math.linear\cglm\vec3s
      run:
          return: math.linear\cglm\glms_vec3(v4)
  ```

  Calling `run` yields a `vec3s` value that another method of the same input type can receive.

  **Implementation in header:** [vec3.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-121) · [LMX adapter: math.lm2:28323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28323)

  Source: [vec3.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-113) · [LMX adapter: math.lm2:28323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28323) · [vec3.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-121) · [LMX adapter: math.lm2:28323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28323)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ee95f5079bdaa764).

  <a id="reading-method-capi_ee95f5079bdaa764"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec3_`](../../docs/core_catalog/bindings/math.lm2#L8623)

  **Call shape [`glms_vec3_`](../../docs/core_catalog/bindings/math.lm2#L8623):**

  ```lm2
  math.linear\cglm\glms_vec3_(input_arg1)
  ```

  <details>
  <summary>Implementation in header — source variants (83)</summary>

  - [applesimd.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=en#line-118) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3-ext.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-56) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3-ext.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-70) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3-ext.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-84) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3-ext.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-96) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3-ext.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-107) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3-ext.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-119) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3-ext.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-131) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3-ext.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-142) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3-ext.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-153) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3-ext.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-165) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3-ext.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-177) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3-ext.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-189) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3-ext.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-203) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3-ext.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-217) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3-ext.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-231) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3-ext.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-245) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3-ext.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-260) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3-ext.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-276) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3-ext.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-292) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3-ext.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-307) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3-ext.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-319) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-136) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-153) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-168) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-181) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-197) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-214) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-227) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-247) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-266) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-279) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-294) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-309) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-324) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-339) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-354) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-369) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-384) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-399) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-416) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-432) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-448) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-464) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-480) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-496) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-512) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-528) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-544) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-560) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-576) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-592) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-605) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-618) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-631) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-645) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-660) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-676) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-690) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-710) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-725) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-740) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-755) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-770) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-783) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-796) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-811) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-825) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-841) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-858) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-876) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-894) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-912) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-927) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-943) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-959) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-977) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-995) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:1059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1059) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:1073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1073) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:1091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1091) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1106) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)
  - [vec3.h:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1128) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)

  </details>

  Source: [applesimd.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=en#line-118) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616) · [applesimd.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=en#line-118) · [LMX adapter: math.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8616)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_eb0e0e52f27d13e2).

  <a id="reading-method-capi_eb0e0e52f27d13e2"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec3_abs`](../../docs/core_catalog/bindings/math.lm2#L26918)

  **Call shape [`glms_vec3_abs`](../../docs/core_catalog/bindings/math.lm2#L26918):**

  ```lm2
  math.linear\cglm\glms_vec3_abs(input_v)
  ```

  **Implementation in header:** [vec3-ext.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-217) · [LMX adapter: math.lm2:26906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26906)

  Source: [vec3-ext.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-217) · [LMX adapter: math.lm2:26906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26906) · [vec3-ext.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-212) · [LMX adapter: math.lm2:26906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26906)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_457aef206fa9b61d).

  <a id="reading-method-capi_457aef206fa9b61d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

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

- [`math.linear\glmc_vec4`](../../docs/core_catalog/bindings/math.lm2#L20671)

  DEPRECATED! use _copy, _ucopy versions

  **Call shape [`glmc_vec4`](../../docs/core_catalog/bindings/math.lm2#L20671):**

  ```lm2
  math.linear\cglm\glmc_vec4(input_v3 input_last input_dest)
  ```

  **C implementation:** [vec4.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-13)

  Source: [vec4.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-16) · [LMX adapter: math.lm2:20662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20662) · [vec4.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-27) · [LMX adapter: math.lm2:20662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20662)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7abc67b1d9d5bdfe).

  <a id="reading-method-capi_7abc67b1d9d5bdfe"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_abs`](../../docs/core_catalog/bindings/math.lm2#L27688)

  **Call shape [`glmc_vec4_abs`](../../docs/core_catalog/bindings/math.lm2#L27688):**

  ```lm2
  math.linear\cglm\glmc_vec4_abs(input_v input_dest)
  ```

  **C implementation:** [vec4.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-399)

  Source: [vec4.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-297) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27683) · [vec4.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-399)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b7a370573d7036a3).

  <a id="reading-method-capi_b7a370573d7036a3"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_add`](../../docs/core_catalog/bindings/math.lm2#L27216)

  **Call shape [`glmc_vec4_add`](../../docs/core_catalog/bindings/math.lm2#L27216):**

  ```lm2
  math.linear\cglm\glmc_vec4_add(input_a input_b input_dest)
  ```

  **C implementation:** [vec4.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-91)

  Source: [vec4.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-79) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210) · [vec4.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-91)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_eb8f1c253eceeb05).

  <a id="reading-method-capi_eb8f1c253eceeb05"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L27223)

  **Call shape [`glmc_vec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L27223):**

  ```lm2
  math.linear\cglm\glmc_vec4_addadd(input_a input_b input_dest)
  ```

  **C implementation:** [vec4.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-145)

  Source: [vec4.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-115) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210) · [vec4.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-145)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_70b7c1060c9be319).

  <a id="reading-method-capi_70b7c1060c9be319"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_adds`](../../docs/core_catalog/bindings/math.lm2#L22700)

  **Call shape [`glmc_vec4_adds`](../../docs/core_catalog/bindings/math.lm2#L22700):**

  ```lm2
  math.linear\cglm\glmc_vec4_adds(input_v input_s input_dest)
  ```

  **C implementation:** [vec4.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-97)

  Source: [vec4.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-83) · [LMX adapter: math.lm2:22692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22692) · [vec4.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-97)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a7bcb48e265017aa).

  <a id="reading-method-capi_a7bcb48e265017aa"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L27230)

  **Call shape [`glmc_vec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L27230):**

  ```lm2
  math.linear\cglm\glmc_vec4_addsub(input_a input_b input_dest)
  ```

  **C implementation:** [vec4.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-187)

  Source: [vec4.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-143) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210) · [vec4.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-187)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0612415b6a0c0534).

  <a id="reading-method-capi_0612415b6a0c0534"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_broadcast`](../../docs/core_catalog/bindings/math.lm2#L14073)

  **Call shape [`glmc_vec4_broadcast`](../../docs/core_catalog/bindings/math.lm2#L14073):**

  ```lm2
  math.linear\cglm\glmc_vec4_broadcast(input_val input_d)
  ```

  **C implementation:** [vec4.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-321)

  Source: [vec4.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-245) · [LMX adapter: math.lm2:14067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14067) · [vec4.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-321)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4a681f264ac3ddfe).

  <a id="reading-method-capi_4a681f264ac3ddfe"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L22624)

  **Call shape [`glmc_vec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L22624):**

  ```lm2
  math.linear\cglm\glmc_vec4_clamp(input_v input_minVal input_maxVal)
  ```

  **C implementation:** [vec4.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-253)

  Source: [vec4.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-187) · [LMX adapter: math.lm2:22617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22617) · [vec4.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-253)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_093785655921f3c1).

  <a id="reading-method-capi_093785655921f3c1"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_copy`](../../docs/core_catalog/bindings/math.lm2#L27694)

  **Call shape [`glmc_vec4_copy`](../../docs/core_catalog/bindings/math.lm2#L27694):**

  ```lm2
  math.linear\cglm\glmc_vec4_copy(input_v input_dest)
  ```

  **C implementation:** [vec4.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-37)

  Source: [vec4.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-43) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27683) · [vec4.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bf94e7c58306287c).

  <a id="reading-method-capi_bf94e7c58306287c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_copy3`](../../docs/core_catalog/bindings/math.lm2#L22910)

  **Call shape [`glmc_vec4_copy3`](../../docs/core_catalog/bindings/math.lm2#L22910):**

  ```lm2
  math.linear\cglm\glmc_vec4_copy3(input_v input_dest)
  ```

  **C implementation:** [vec4.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-31)

  Source: [vec4.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-39) · [LMX adapter: math.lm2:22904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22904) · [vec4.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2a3a672e6225e5b1).

  <a id="reading-method-capi_2a3a672e6225e5b1"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_cubic`](../../docs/core_catalog/bindings/math.lm2#L14056)

  **Call shape [`glmc_vec4_cubic`](../../docs/core_catalog/bindings/math.lm2#L14056):**

  ```lm2
  math.linear\cglm\glmc_vec4_cubic(input_s input_dest)
  ```

  **C implementation:** [vec4.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-301)

  Source: [vec4.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-231) · [LMX adapter: math.lm2:14050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14050) · [vec4.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-301)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_28ce63fe2b4eb443).

  <a id="reading-method-capi_28ce63fe2b4eb443"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_distance`](../../docs/core_catalog/bindings/math.lm2#L27470)

  **Call shape [`glmc_vec4_distance`](../../docs/core_catalog/bindings/math.lm2#L27470):**

  ```lm2
  math.linear\cglm\glmc_vec4_distance(input_a input_b)
  ```

  **C implementation:** [vec4.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-229)

  Source: [vec4.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-171) · [LMX adapter: math.lm2:27464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27464) · [vec4.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-229)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6b8660890fe1ebab).

  <a id="reading-method-capi_6b8660890fe1ebab"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L27476)

  **Call shape [`glmc_vec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L27476):**

  ```lm2
  math.linear\cglm\glmc_vec4_distance2(input_a input_b)
  ```

  **C implementation:** [vec4.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-235)

  Source: [vec4.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-175) · [LMX adapter: math.lm2:27464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27464) · [vec4.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-235)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_654da458de57a833).

  <a id="reading-method-capi_654da458de57a833"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_div`](../../docs/core_catalog/bindings/math.lm2#L27237)

  **Call shape [`glmc_vec4_div`](../../docs/core_catalog/bindings/math.lm2#L27237):**

  ```lm2
  math.linear\cglm\glmc_vec4_div(input_a input_b input_dest)
  ```

  **C implementation:** [vec4.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-133)

  Source: [vec4.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-107) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210) · [vec4.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-133)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_872bf3768b6ef37a).

  <a id="reading-method-capi_872bf3768b6ef37a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_divs`](../../docs/core_catalog/bindings/math.lm2#L22707)

  **Call shape [`glmc_vec4_divs`](../../docs/core_catalog/bindings/math.lm2#L22707):**

  ```lm2
  math.linear\cglm\glmc_vec4_divs(input_v input_s input_dest)
  ```

  **C implementation:** [vec4.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-139)

  Source: [vec4.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-111) · [LMX adapter: math.lm2:22692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22692) · [vec4.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-139)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1c63d790a8e8c865).

  <a id="reading-method-capi_1c63d790a8e8c865"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_dot`](../../docs/core_catalog/bindings/math.lm2#L27482)

  **Call shape [`glmc_vec4_dot`](../../docs/core_catalog/bindings/math.lm2#L27482):**

  ```lm2
  math.linear\cglm\glmc_vec4_dot(input_a input_b)
  ```

  **C implementation:** [vec4.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-49)

  Source: [vec4.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-51) · [LMX adapter: math.lm2:27464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27464) · [vec4.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_47a0e10dffdf4d3f).

  <a id="reading-method-capi_47a0e10dffdf4d3f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_eq`](../../docs/core_catalog/bindings/math.lm2#L22589)

  **Call shape [`glmc_vec4_eq`](../../docs/core_catalog/bindings/math.lm2#L22589):**

  ```lm2
  math.linear\cglm\glmc_vec4_eq(input_v input_val)
  ```

  **C implementation:** [vec4.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-333)

  Source: [vec4.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-253) · [LMX adapter: math.lm2:22582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22582) · [vec4.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-333)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9247743fad1448da).

  <a id="reading-method-capi_9247743fad1448da"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_eq_all`](../../docs/core_catalog/bindings/math.lm2#L27943)

  **Call shape [`glmc_vec4_eq_all`](../../docs/core_catalog/bindings/math.lm2#L27943):**

  ```lm2
  math.linear\cglm\glmc_vec4_eq_all(input_v)
  ```

  **C implementation:** [vec4.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-345)

  Source: [vec4.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-261) · [LMX adapter: math.lm2:27938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27938) · [vec4.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-345)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_df679d6c7ca2af79).

  <a id="reading-method-capi_df679d6c7ca2af79"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L22595)

  **Call shape [`glmc_vec4_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L22595):**

  ```lm2
  math.linear\cglm\glmc_vec4_eq_eps(input_v input_val)
  ```

  **C implementation:** [vec4.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-339)

  Source: [vec4.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-257) · [LMX adapter: math.lm2:22582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22582) · [vec4.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-339)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_de05b05dd4737db1).

  <a id="reading-method-capi_de05b05dd4737db1"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_eqv`](../../docs/core_catalog/bindings/math.lm2#L27516)

  **Call shape [`glmc_vec4_eqv`](../../docs/core_catalog/bindings/math.lm2#L27516):**

  ```lm2
  math.linear\cglm\glmc_vec4_eqv(input_a input_b)
  ```

  **C implementation:** [vec4.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-351)

  Source: [vec4.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-265) · [LMX adapter: math.lm2:27510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27510) · [vec4.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-351)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_753ce1edf96f2be2).

  <a id="reading-method-capi_753ce1edf96f2be2"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L27522)

  **Call shape [`glmc_vec4_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L27522):**

  ```lm2
  math.linear\cglm\glmc_vec4_eqv_eps(input_a input_b)
  ```

  **C implementation:** [vec4.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-357)

  Source: [vec4.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-269) · [LMX adapter: math.lm2:27510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27510) · [vec4.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-357)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3c0d13c571132bfa).

  <a id="reading-method-capi_3c0d13c571132bfa"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_fill`](../../docs/core_catalog/bindings/math.lm2#L22605)

  **Call shape [`glmc_vec4_fill`](../../docs/core_catalog/bindings/math.lm2#L22605):**

  ```lm2
  math.linear\cglm\glmc_vec4_fill(input_v input_val)
  ```

  **C implementation:** [vec4.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-327)

  Source: [vec4.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-249) · [LMX adapter: math.lm2:22599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22599) · [vec4.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-327)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7ac50038683f8e7b).

  <a id="reading-method-capi_7ac50038683f8e7b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_floor`](../../docs/core_catalog/bindings/math.lm2#L27700)

  **Call shape [`glmc_vec4_floor`](../../docs/core_catalog/bindings/math.lm2#L27700):**

  ```lm2
  math.linear\cglm\glmc_vec4_floor(input_v input_dest)
  ```

  **C implementation:** [vec4.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-411)

  Source: [vec4.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-305) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27683) · [vec4.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-411)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7ef7e7102f70738d).

  <a id="reading-method-capi_7ef7e7102f70738d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_fract`](../../docs/core_catalog/bindings/math.lm2#L27706)

  **Call shape [`glmc_vec4_fract`](../../docs/core_catalog/bindings/math.lm2#L27706):**

  ```lm2
  math.linear\cglm\glmc_vec4_fract(input_v input_dest)
  ```

  **C implementation:** [vec4.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-405)

  Source: [vec4.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-301) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27683) · [vec4.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-405)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d05777e907140571).

  <a id="reading-method-capi_d05777e907140571"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_hadd`](../../docs/core_catalog/bindings/math.lm2#L27854)

  **Call shape [`glmc_vec4_hadd`](../../docs/core_catalog/bindings/math.lm2#L27854):**

  ```lm2
  math.linear\cglm\glmc_vec4_hadd(input_v)
  ```

  **C implementation:** [vec4.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-435)

  Source: [vec4.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-321) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27849) · [vec4.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-435)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_383f8d715e9ae223).

  <a id="reading-method-capi_383f8d715e9ae223"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_isinf`](../../docs/core_catalog/bindings/math.lm2#L27948)

  **Call shape [`glmc_vec4_isinf`](../../docs/core_catalog/bindings/math.lm2#L27948):**

  ```lm2
  math.linear\cglm\glmc_vec4_isinf(input_v)
  ```

  **C implementation:** [vec4.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-381)

  Source: [vec4.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-285) · [LMX adapter: math.lm2:27938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27938) · [vec4.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8e084092172a529c).

  <a id="reading-method-capi_8e084092172a529c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_isnan`](../../docs/core_catalog/bindings/math.lm2#L27953)

  **Call shape [`glmc_vec4_isnan`](../../docs/core_catalog/bindings/math.lm2#L27953):**

  ```lm2
  math.linear\cglm\glmc_vec4_isnan(input_v)
  ```

  **C implementation:** [vec4.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-375)

  Source: [vec4.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-281) · [LMX adapter: math.lm2:27938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27938) · [vec4.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-375)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e57b22321bd2fbda).

  <a id="reading-method-capi_e57b22321bd2fbda"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_isvalid`](../../docs/core_catalog/bindings/math.lm2#L27958)

  **Call shape [`glmc_vec4_isvalid`](../../docs/core_catalog/bindings/math.lm2#L27958):**

  ```lm2
  math.linear\cglm\glmc_vec4_isvalid(input_v)
  ```

  <a id="worked-capi_d60e330e61617168"></a>
  **LMX example · `glmc_vec4_isvalid`**

  Record the answer from `glmc_vec4_isvalid` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool math.linear\cglm\glmc_vec4_isvalid(v)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [vec4.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-387)

  Source: [vec4.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-289) · [LMX adapter: math.lm2:27938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27938) · [vec4.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-387)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d60e330e61617168).

  <a id="reading-method-capi_d60e330e61617168"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_lerp`](../../docs/core_catalog/bindings/math.lm2#L22924)

  **Call shape [`glmc_vec4_lerp`](../../docs/core_catalog/bindings/math.lm2#L22924):**

  ```lm2
  math.linear\cglm\glmc_vec4_lerp(input_from input_to input_t input_dest)
  ```

  **C implementation:** [vec4.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-259)

  Source: [vec4.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-191) · [LMX adapter: math.lm2:22915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22915) · [vec4.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-259)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a5761f866583cb62).

  <a id="reading-method-capi_a5761f866583cb62"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_lerpc`](../../docs/core_catalog/bindings/math.lm2#L22932)

  **Call shape [`glmc_vec4_lerpc`](../../docs/core_catalog/bindings/math.lm2#L22932):**

  ```lm2
  math.linear\cglm\glmc_vec4_lerpc(input_from input_to input_t input_dest)
  ```

  **C implementation:** [vec4.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-265)

  Source: [vec4.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-195) · [LMX adapter: math.lm2:22915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22915) · [vec4.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-265)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3580faa2788ad989).

  <a id="reading-method-capi_3580faa2788ad989"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_make`](../../docs/core_catalog/bindings/math.lm2#L13008)

  **Call shape [`glmc_vec4_make`](../../docs/core_catalog/bindings/math.lm2#L13008):**

  ```lm2
  math.linear\cglm\glmc_vec4_make(input_src input_dest)
  ```

  **C implementation:** [vec4.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-447)

  Source: [vec4.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-329) · [LMX adapter: math.lm2:13002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13002) · [vec4.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-447)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_da30287bc14efbf0).

  <a id="reading-method-capi_da30287bc14efbf0"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_max`](../../docs/core_catalog/bindings/math.lm2#L27859)

  **Call shape [`glmc_vec4_max`](../../docs/core_catalog/bindings/math.lm2#L27859):**

  ```lm2
  math.linear\cglm\glmc_vec4_max(input_v)
  ```

  **C implementation:** [vec4.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-363)

  Source: [vec4.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-273) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27849) · [vec4.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-363)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_35c9f5a8e265324c).

  <a id="reading-method-capi_35c9f5a8e265324c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L27244)

  **Call shape [`glmc_vec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L27244):**

  ```lm2
  math.linear\cglm\glmc_vec4_maxadd(input_a input_b input_dest)
  ```

  **C implementation:** [vec4.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-169)

  Source: [vec4.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-131) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210) · [vec4.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-169)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dedafefc066bc40f).

  <a id="reading-method-capi_dedafefc066bc40f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L27251)

  **Call shape [`glmc_vec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L27251):**

  ```lm2
  math.linear\cglm\glmc_vec4_maxsub(input_a input_b input_dest)
  ```

  **C implementation:** [vec4.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-205)

  Source: [vec4.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-155) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210) · [vec4.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-205)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_89511c50fdec2535).

  <a id="reading-method-capi_89511c50fdec2535"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L27258)

  **Call shape [`glmc_vec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L27258):**

  ```lm2
  math.linear\cglm\glmc_vec4_maxv(input_a input_b input_dest)
  ```

  **C implementation:** [vec4.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-241)

  Source: [vec4.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-179) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210) · [vec4.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-241)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_28ff990343845ef3).

  <a id="reading-method-capi_28ff990343845ef3"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_min`](../../docs/core_catalog/bindings/math.lm2#L27864)

  **Call shape [`glmc_vec4_min`](../../docs/core_catalog/bindings/math.lm2#L27864):**

  ```lm2
  math.linear\cglm\glmc_vec4_min(input_v)
  ```

  **C implementation:** [vec4.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-369)

  Source: [vec4.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-277) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27849) · [vec4.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-369)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e9b62fdebe0beda5).

  <a id="reading-method-capi_e9b62fdebe0beda5"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L27265)

  **Call shape [`glmc_vec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L27265):**

  ```lm2
  math.linear\cglm\glmc_vec4_minadd(input_a input_b input_dest)
  ```

  **C implementation:** [vec4.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-175)

  Source: [vec4.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-135) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210) · [vec4.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-175)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3beffdc7eb6e4e12).

  <a id="reading-method-capi_3beffdc7eb6e4e12"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L27272)

  **Call shape [`glmc_vec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L27272):**

  ```lm2
  math.linear\cglm\glmc_vec4_minsub(input_a input_b input_dest)
  ```

  **C implementation:** [vec4.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-211)

  Source: [vec4.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-159) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210) · [vec4.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-211)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4b9d64131fcd64f3).

  <a id="reading-method-capi_4b9d64131fcd64f3"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_minv`](../../docs/core_catalog/bindings/math.lm2#L27279)

  **Call shape [`glmc_vec4_minv`](../../docs/core_catalog/bindings/math.lm2#L27279):**

  ```lm2
  math.linear\cglm\glmc_vec4_minv(input_a input_b input_dest)
  ```

  **C implementation:** [vec4.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-247)

  Source: [vec4.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-183) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210) · [vec4.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-247)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_13293f96e3f00005).

  <a id="reading-method-capi_13293f96e3f00005"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_mix`](../../docs/core_catalog/bindings/math.lm2#L22940)

  **Call shape [`glmc_vec4_mix`](../../docs/core_catalog/bindings/math.lm2#L22940):**

  ```lm2
  math.linear\cglm\glmc_vec4_mix(input_from input_to input_t input_dest)
  ```

  **Implementation in header:** [vec4.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-199) · [LMX adapter: math.lm2:22915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22915)

  Source: [vec4.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-199) · [LMX adapter: math.lm2:22915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22915) · [vec4.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-199) · [LMX adapter: math.lm2:22915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22915)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0e7755162fbe26d7).

  <a id="reading-method-capi_0e7755162fbe26d7"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_mixc`](../../docs/core_catalog/bindings/math.lm2#L22948)

  **Call shape [`glmc_vec4_mixc`](../../docs/core_catalog/bindings/math.lm2#L22948):**

  ```lm2
  math.linear\cglm\glmc_vec4_mixc(input_from input_to input_t input_dest)
  ```

  **Implementation in header:** [vec4.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-205) · [LMX adapter: math.lm2:22915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22915)

  Source: [vec4.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-205) · [LMX adapter: math.lm2:22915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22915) · [vec4.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-205) · [LMX adapter: math.lm2:22915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22915)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9daeeaef6d273018).

  <a id="reading-method-capi_9daeeaef6d273018"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_mods`](../../docs/core_catalog/bindings/math.lm2#L22714)

  **Call shape [`glmc_vec4_mods`](../../docs/core_catalog/bindings/math.lm2#L22714):**

  ```lm2
  math.linear\cglm\glmc_vec4_mods(input_v input_s input_dest)
  ```

  **C implementation:** [vec4.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-417)

  Source: [vec4.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-309) · [LMX adapter: math.lm2:22692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22692) · [vec4.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-417)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ec50f2ab641d64cb).

  <a id="reading-method-capi_ec50f2ab641d64cb"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_mul`](../../docs/core_catalog/bindings/math.lm2#L27548)

  **Call shape [`glmc_vec4_mul`](../../docs/core_catalog/bindings/math.lm2#L27548):**

  ```lm2
  math.linear\cglm\glmc_vec4_mul(input_a input_b input_d)
  ```

  **C implementation:** [vec4.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-115)

  Source: [vec4.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-95) · [LMX adapter: math.lm2:27542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27542) · [vec4.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-115)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ff313e58121f2b77).

  <a id="reading-method-capi_ff313e58121f2b77"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L27286)

  **Call shape [`glmc_vec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L27286):**

  ```lm2
  math.linear\cglm\glmc_vec4_muladd(input_a input_b input_dest)
  ```

  **C implementation:** [vec4.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-157)

  Source: [vec4.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-123) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210) · [vec4.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-157)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fa1221f6b1a4a580).

  <a id="reading-method-capi_fa1221f6b1a4a580"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L22645)

  **Call shape [`glmc_vec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L22645):**

  ```lm2
  math.linear\cglm\glmc_vec4_muladds(input_a input_s input_dest)
  ```

  **C implementation:** [vec4.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-163)

  Source: [vec4.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-127) · [LMX adapter: math.lm2:22637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22637) · [vec4.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-163)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fe7346e73a5dd8d9).

  <a id="reading-method-capi_fe7346e73a5dd8d9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L27293)

  **Call shape [`glmc_vec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L27293):**

  ```lm2
  math.linear\cglm\glmc_vec4_mulsub(input_a input_b input_dest)
  ```

  **C implementation:** [vec4.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-193)

  Source: [vec4.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-147) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210) · [vec4.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-193)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7170537208da2085).

  <a id="reading-method-capi_7170537208da2085"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L22652)

  **Call shape [`glmc_vec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L22652):**

  ```lm2
  math.linear\cglm\glmc_vec4_mulsubs(input_a input_s input_dest)
  ```

  **C implementation:** [vec4.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-199)

  Source: [vec4.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-151) · [LMX adapter: math.lm2:22637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22637) · [vec4.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-199)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ee3531dbdafa897f).

  <a id="reading-method-capi_ee3531dbdafa897f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_mulv`](../../docs/core_catalog/bindings/math.lm2#L27556)

  ext

  **Call shape [`glmc_vec4_mulv`](../../docs/core_catalog/bindings/math.lm2#L27556):**

  ```lm2
  math.linear\cglm\glmc_vec4_mulv(input_a input_b input_d)
  ```

  **C implementation:** [vec4.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-315)

  Source: [vec4.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-311) · [vec4.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-237) · [LMX adapter: math.lm2:27542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27542)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7b3d811911805cba).

  <a id="reading-method-capi_7b3d811911805cba"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_negate`](../../docs/core_catalog/bindings/math.lm2#L27977)

  **Call shape [`glmc_vec4_negate`](../../docs/core_catalog/bindings/math.lm2#L27977):**

  ```lm2
  math.linear\cglm\glmc_vec4_negate(input_v)
  ```

  **C implementation:** [vec4.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-217)

  Source: [vec4.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-163) · [LMX adapter: math.lm2:27973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27973) · [vec4.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-217)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_062589d4f16cfa65).

  <a id="reading-method-capi_062589d4f16cfa65"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_negate_to`](../../docs/core_catalog/bindings/math.lm2#L27712)

  **Call shape [`glmc_vec4_negate_to`](../../docs/core_catalog/bindings/math.lm2#L27712):**

  ```lm2
  math.linear\cglm\glmc_vec4_negate_to(input_v input_dest)
  ```

  **C implementation:** [vec4.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-223)

  Source: [vec4.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-167) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27683) · [vec4.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-223)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c1d342b731dd817d).

  <a id="reading-method-capi_c1d342b731dd817d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L27869)

  **Call shape [`glmc_vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L27869):**

  ```lm2
  math.linear\cglm\glmc_vec4_norm(input_v)
  ```

  **C implementation:** [vec4.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-55)

  Source: [vec4.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-55) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27849) · [vec4.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-55)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8bf9eddad400e29a).

  <a id="reading-method-capi_8bf9eddad400e29a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_norm2`](../../docs/core_catalog/bindings/math.lm2#L27874)

  **Call shape [`glmc_vec4_norm2`](../../docs/core_catalog/bindings/math.lm2#L27874):**

  ```lm2
  math.linear\cglm\glmc_vec4_norm2(input_v)
  ```

  **C implementation:** [vec4.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-73)

  Source: [vec4.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-59) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27849) · [vec4.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-73)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_185c16506eb04bec).

  <a id="reading-method-capi_185c16506eb04bec"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L27879)

  **Call shape [`glmc_vec4_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L27879):**

  ```lm2
  math.linear\cglm\glmc_vec4_norm_inf(input_v)
  ```

  **C implementation:** [vec4.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-85)

  Source: [vec4.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-67) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27849) · [vec4.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-85)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fd6c26a8b2f52a89).

  <a id="reading-method-capi_fd6c26a8b2f52a89"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_norm_one`](../../docs/core_catalog/bindings/math.lm2#L27884)

  **Call shape [`glmc_vec4_norm_one`](../../docs/core_catalog/bindings/math.lm2#L27884):**

  ```lm2
  math.linear\cglm\glmc_vec4_norm_one(input_v)
  ```

  **C implementation:** [vec4.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-79)

  Source: [vec4.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-63) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27849) · [vec4.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-79)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5c95d9efc60a1e33).

  <a id="reading-method-capi_5c95d9efc60a1e33"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_normalize`](../../docs/core_catalog/bindings/math.lm2#L27982)

  **Call shape [`glmc_vec4_normalize`](../../docs/core_catalog/bindings/math.lm2#L27982):**

  ```lm2
  math.linear\cglm\glmc_vec4_normalize(input_v)
  ```

  **C implementation:** [vec4.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-67)

  Source: [vec4.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-75) · [LMX adapter: math.lm2:27973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27973) · [vec4.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-67)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e2bd0d138650146d).

  <a id="reading-method-capi_e2bd0d138650146d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L27718)

  **Call shape [`glmc_vec4_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L27718):**

  ```lm2
  math.linear\cglm\glmc_vec4_normalize_to(input_v input_dest)
  ```

  **C implementation:** [vec4.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-61)

  Source: [vec4.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-71) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27683) · [vec4.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-61)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bd7bb17ff8a315d9).

  <a id="reading-method-capi_bd7bb17ff8a315d9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_one`](../../docs/core_catalog/bindings/math.lm2#L27987)

  **Call shape [`glmc_vec4_one`](../../docs/core_catalog/bindings/math.lm2#L27987):**

  ```lm2
  math.linear\cglm\glmc_vec4_one(input_v)
  ```

  **C implementation:** [vec4.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-25)

  Source: [vec4.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-35) · [LMX adapter: math.lm2:27973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27973) · [vec4.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_10a25949cc0b395b).

  <a id="reading-method-capi_10a25949cc0b395b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_print`](../../docs/core_catalog/bindings/math.lm2#L22552)

  **Call shape [`glmc_vec4_print`](../../docs/core_catalog/bindings/math.lm2#L22552):**

  ```lm2
  math.linear\cglm\glmc_vec4_print(input_vec input_ostream)
  ```

  **C implementation:** [io.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fio.c&lang=en#line-29)

  Source: [io.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fio.h&lang=en#line-30) · [LMX adapter: math.lm2:22546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22546) · [io.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fio.h&lang=en#line-30) · [LMX adapter: math.lm2:22546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22546)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_01817173fa9dc0d3).

  <a id="reading-method-capi_01817173fa9dc0d3"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L27809)

  **Call shape [`glmc_vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L27809):**

  ```lm2
  math.linear\cglm\glmc_vec4_reflect(input_v input_n input_dest)
  ```

  **C implementation:** [vec4.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-453)

  Source: [vec4.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-333) · [LMX adapter: math.lm2:27803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27803) · [vec4.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-453)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5a065f13e1bd52d5).

  <a id="reading-method-capi_5a065f13e1bd52d5"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_refract`](../../docs/core_catalog/bindings/math.lm2#L23048)

  **Call shape [`glmc_vec4_refract`](../../docs/core_catalog/bindings/math.lm2#L23048):**

  ```lm2
  math.linear\cglm\glmc_vec4_refract(input_v input_n input_eta input_dest)
  ```

  **C implementation:** [vec4.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-459)

  Source: [vec4.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-337) · [LMX adapter: math.lm2:23038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23038) · [vec4.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-459)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_579c21bfb3b70999).

  <a id="reading-method-capi_579c21bfb3b70999"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L22721)

  **Call shape [`glmc_vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L22721):**

  ```lm2
  math.linear\cglm\glmc_vec4_scale(input_v input_s input_dest)
  ```

  **C implementation:** [vec4.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-121)

  Source: [vec4.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-99) · [LMX adapter: math.lm2:22692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22692) · [vec4.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-121)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4e2ab882f79caca6).

  <a id="reading-method-capi_4e2ab882f79caca6"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_scale_as`](../../docs/core_catalog/bindings/math.lm2#L22728)

  **Call shape [`glmc_vec4_scale_as`](../../docs/core_catalog/bindings/math.lm2#L22728):**

  ```lm2
  math.linear\cglm\glmc_vec4_scale_as(input_v input_s input_dest)
  ```

  **C implementation:** [vec4.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-127)

  Source: [vec4.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-103) · [LMX adapter: math.lm2:22692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22692) · [vec4.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-127)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e1686c00d6674e51).

  <a id="reading-method-capi_e1686c00d6674e51"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_sign`](../../docs/core_catalog/bindings/math.lm2#L27724)

  **Call shape [`glmc_vec4_sign`](../../docs/core_catalog/bindings/math.lm2#L27724):**

  ```lm2
  math.linear\cglm\glmc_vec4_sign(input_v input_dest)
  ```

  **C implementation:** [vec4.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-393)

  Source: [vec4.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-293) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27683) · [vec4.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-293) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27683)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_97709c87fb4bc107).

  <a id="reading-method-capi_97709c87fb4bc107"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L22956)

  **Call shape [`glmc_vec4_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L22956):**

  ```lm2
  math.linear\cglm\glmc_vec4_smoothinterp(input_from input_to input_t input_dest)
  ```

  **C implementation:** [vec4.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-289)

  Source: [vec4.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-223) · [LMX adapter: math.lm2:22915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22915) · [vec4.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-289)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a4b49599ccaa9800).

  <a id="reading-method-capi_a4b49599ccaa9800"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L22964)

  **Call shape [`glmc_vec4_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L22964):**

  ```lm2
  math.linear\cglm\glmc_vec4_smoothinterpc(input_from input_to input_t input_dest)
  ```

  **C implementation:** [vec4.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-295)

  Source: [vec4.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-227) · [LMX adapter: math.lm2:22915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22915) · [vec4.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-295)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_20561a6fb5eb230f).

  <a id="reading-method-capi_20561a6fb5eb230f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L27567)

  **Call shape [`glmc_vec4_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L27567):**

  ```lm2
  math.linear\cglm\glmc_vec4_smoothstep(input_edge0 input_edge1 input_x input_dest)
  ```

  **C implementation:** [vec4.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-283)

  Source: [vec4.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-219) · [LMX adapter: math.lm2:27560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27560) · [vec4.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-283)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1641ef5cb9b02d10).

  <a id="reading-method-capi_1641ef5cb9b02d10"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L13617)

  **Call shape [`glmc_vec4_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L13617):**

  ```lm2
  math.linear\cglm\glmc_vec4_smoothstep_uni(input_edge0 input_edge1 input_x input_dest)
  ```

  **C implementation:** [vec4.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-277)

  Source: [vec4.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-215) · [LMX adapter: math.lm2:13609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13609) · [vec4.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-277)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d50d945646880e16).

  <a id="reading-method-capi_d50d945646880e16"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_sqrt`](../../docs/core_catalog/bindings/math.lm2#L27730)

  **Call shape [`glmc_vec4_sqrt`](../../docs/core_catalog/bindings/math.lm2#L27730):**

  ```lm2
  math.linear\cglm\glmc_vec4_sqrt(input_v input_dest)
  ```

  **C implementation:** [vec4.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-441)

  Source: [vec4.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-325) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27683) · [vec4.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-441)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b810d97b29be37d3).

  <a id="reading-method-capi_b810d97b29be37d3"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_step`](../../docs/core_catalog/bindings/math.lm2#L27586)

  **Call shape [`glmc_vec4_step`](../../docs/core_catalog/bindings/math.lm2#L27586):**

  ```lm2
  math.linear\cglm\glmc_vec4_step(input_edge input_x input_dest)
  ```

  **C implementation:** [vec4.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-271)

  Source: [vec4.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-211) · [LMX adapter: math.lm2:27580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27580) · [vec4.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-271)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4657ec759c1b2d8b).

  <a id="reading-method-capi_4657ec759c1b2d8b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_stepr`](../../docs/core_catalog/bindings/math.lm2#L22680)

  **Call shape [`glmc_vec4_stepr`](../../docs/core_catalog/bindings/math.lm2#L22680):**

  ```lm2
  math.linear\cglm\glmc_vec4_stepr(input_edge input_x input_dest)
  ```

  **C implementation:** [vec4.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-429)

  Source: [vec4.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-317) · [LMX adapter: math.lm2:22672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22672) · [vec4.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-429)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a55f284599e472cf).

  <a id="reading-method-capi_a55f284599e472cf"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_steps`](../../docs/core_catalog/bindings/math.lm2#L14092)

  **Call shape [`glmc_vec4_steps`](../../docs/core_catalog/bindings/math.lm2#L14092):**

  ```lm2
  math.linear\cglm\glmc_vec4_steps(input_edge input_x input_dest)
  ```

  **C implementation:** [vec4.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-423)

  Source: [vec4.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-313) · [LMX adapter: math.lm2:14085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14085) · [vec4.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-423)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_31b299ade369b05f).

  <a id="reading-method-capi_31b299ade369b05f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L27300)

  **Call shape [`glmc_vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L27300):**

  ```lm2
  math.linear\cglm\glmc_vec4_sub(input_a input_b input_dest)
  ```

  **C implementation:** [vec4.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-103)

  Source: [vec4.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-87) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210) · [vec4.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-103)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_06647fe36487f62e).

  <a id="reading-method-capi_06647fe36487f62e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L27307)

  **Call shape [`glmc_vec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L27307):**

  ```lm2
  math.linear\cglm\glmc_vec4_subadd(input_a input_b input_dest)
  ```

  **C implementation:** [vec4.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-151)

  Source: [vec4.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-119) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210) · [vec4.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-151)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a0e3bd7d530605da).

  <a id="reading-method-capi_a0e3bd7d530605da"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_subs`](../../docs/core_catalog/bindings/math.lm2#L22735)

  **Call shape [`glmc_vec4_subs`](../../docs/core_catalog/bindings/math.lm2#L22735):**

  ```lm2
  math.linear\cglm\glmc_vec4_subs(input_v input_s input_dest)
  ```

  **C implementation:** [vec4.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-109)

  Source: [vec4.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-91) · [LMX adapter: math.lm2:22692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22692) · [vec4.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-109)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_263acc641d3bf3ca).

  <a id="reading-method-capi_263acc641d3bf3ca"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L27314)

  **Call shape [`glmc_vec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L27314):**

  ```lm2
  math.linear\cglm\glmc_vec4_subsub(input_a input_b input_dest)
  ```

  **C implementation:** [vec4.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-181)

  Source: [vec4.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-139) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27210) · [vec4.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-181)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cab26d2e4f219397).

  <a id="reading-method-capi_cab26d2e4f219397"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_swap`](../../docs/core_catalog/bindings/math.lm2#L27531)

  **Call shape [`glmc_vec4_swap`](../../docs/core_catalog/bindings/math.lm2#L27531):**

  ```lm2
  math.linear\cglm\glmc_vec4_swap(input_a input_b)
  ```

  **C implementation:** [vec4.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-465)

  Source: [vec4.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-341) · [LMX adapter: math.lm2:27526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27526) · [vec4.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-465)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_821563afe1916533).

  <a id="reading-method-capi_821563afe1916533"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_swizzle`](../../docs/core_catalog/bindings/math.lm2#L22796)

  **Call shape [`glmc_vec4_swizzle`](../../docs/core_catalog/bindings/math.lm2#L22796):**

  ```lm2
  math.linear\cglm\glmc_vec4_swizzle(input_v input_mask input_dest)
  ```

  **C implementation:** [vec4.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-307)

  Source: [vec4.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-235) · [LMX adapter: math.lm2:22788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22788) · [vec4.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-307)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_490d4bc32a314fc3).

  <a id="reading-method-capi_490d4bc32a314fc3"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L27736)

  **Call shape [`glmc_vec4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L27736):**

  ```lm2
  math.linear\cglm\glmc_vec4_ucopy(input_v input_dest)
  ```

  **C implementation:** [vec4.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-43)

  Source: [vec4.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-47) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27683) · [vec4.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a0ebfb9678c0f564).

  <a id="reading-method-capi_a0ebfb9678c0f564"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_vec4_zero`](../../docs/core_catalog/bindings/math.lm2#L27992)

  **Call shape [`glmc_vec4_zero`](../../docs/core_catalog/bindings/math.lm2#L27992):**

  ```lm2
  math.linear\cglm\glmc_vec4_zero(input_v)
  ```

  **C implementation:** [vec4.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-19)

  Source: [vec4.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-31) · [LMX adapter: math.lm2:27973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27973) · [vec4.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0f72216fc6f39b60).

  <a id="reading-method-capi_0f72216fc6f39b60"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_perlin_vec4`](../../docs/core_catalog/bindings/math.lm2#L28236)

  Classic perlin noise

  **Result:** perlin noise value

  **Call shape [`glms_perlin_vec4`](../../docs/core_catalog/bindings/math.lm2#L28236):**

  ```lm2
  math.linear\cglm\glms_perlin_vec4(input_point)
  ```

  **Implementation in header:** [noise.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fnoise.h&lang=en#line-29) · [LMX adapter: math.lm2:28229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28229)

  Source: [noise.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fnoise.h&lang=en#line-21) · [LMX adapter: math.lm2:28229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28229) · [noise.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fnoise.h&lang=en#line-29) · [LMX adapter: math.lm2:28229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28229)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_47e0082feda965bf).

  <a id="reading-method-capi_47e0082feda965bf"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_plane_normalize`](../../docs/core_catalog/bindings/math.lm2#L28225)

  normalizes a plane

  **Result:** normalized plane

  **Call shape [`glms_plane_normalize`](../../docs/core_catalog/bindings/math.lm2#L28225):**

  ```lm2
  math.linear\cglm\glms_plane_normalize(input_plane)
  ```

  **Implementation in header:** [plane.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fplane.h&lang=en#line-35) · [LMX adapter: math.lm2:28218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28218)

  Source: [plane.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fplane.h&lang=en#line-27) · [LMX adapter: math.lm2:28218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28218) · [plane.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fplane.h&lang=en#line-35) · [LMX adapter: math.lm2:28218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28218)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d4960171311af15a).

  <a id="reading-method-capi_d4960171311af15a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

<a id="family-iv2"></a>
### Two-component integer vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v`, `src` | Input vectors of 2 integer components (`ivec2`); array `clamp` modifies it in place, while `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |
| `dst`, `len` | `pack`/`unpack` converts `len` vectors between array and structure representations into `dst`; `mask` selects components for `swizzle`. |

- [`math.linear\glms_ivec2`](../../docs/core_catalog/bindings/math.lm2#L9884)

  init ivec2 using ivec3 or ivec4

  **Result:** destination

  **Call shape [`glms_ivec2`](../../docs/core_catalog/bindings/math.lm2#L9884):**

  ```lm2
  math.linear\cglm\glms_ivec2(input_v)
  ```

  <a id="worked-capi_813038b6eb65600d"></a>
  **LMX example · `glms_ivec2`**

  Collect the inputs of `glms_ivec2` in one method description.

  ```lm2
  ReadGlmsIvec2:
      v :@int
      return: math.linear\cglm\ivec2s
      run:
          return: math.linear\cglm\glms_ivec2(v)
  ```

  Calling `run` yields a `ivec2s` value that another method of the same input type can receive.

  **Implementation in header:** [ivec2.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-82) · [LMX adapter: math.lm2:9877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9877)

  Source: [ivec2.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-74) · [LMX adapter: math.lm2:9877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9877) · [ivec2.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-82) · [LMX adapter: math.lm2:9877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9877)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_813038b6eb65600d).

  <a id="reading-method-capi_813038b6eb65600d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec2_`](../../docs/core_catalog/bindings/math.lm2#L23965)

  pack an array of ivec2 into an array of ivec2s

  **Call shape [`glms_ivec2_`](../../docs/core_catalog/bindings/math.lm2#L23965):**

  ```lm2
  math.linear\cglm\glms_ivec2_(input_arg1)
  ```

  <details>
  <summary>Implementation in header — source variants (40)</summary>

  - [ivec2.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-97) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec2.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-114) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec2.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-129) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec2.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-142) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec2.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-158) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec2.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-174) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec2.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-187) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec2.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-202) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec2.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-217) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec2.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-232) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec2.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-247) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec2.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-262) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec2.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-277) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec2.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-292) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec2.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-307) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec2.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-325) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec2.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-342) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec2.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-359) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec2.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-376) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec2.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-393) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec2.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-410) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec2.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-427) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec2.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-444) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec2.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-461) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec2.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-478) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec2.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-495) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec2.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-512) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec2.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-529) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec2.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-546) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec2.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-563) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec2.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-580) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec2.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-594) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec2.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-607) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec2.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-619) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec2.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-633) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec2.h:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-645) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec2.h:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-658) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec2.h:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-673) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec2.h:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-689) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec2.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-702) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)

  </details>

  Source: [ivec2.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-88) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959) · [ivec2.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-97) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_438349d0c6cb00f8).

  <a id="reading-method-capi_438349d0c6cb00f8"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec2_abs`](../../docs/core_catalog/bindings/math.lm2#L10481)

  **Call shape [`glms_ivec2_abs`](../../docs/core_catalog/bindings/math.lm2#L10481):**

  ```lm2
  math.linear\cglm\glms_ivec2_abs(input_v)
  ```

  **Implementation in header:** [ivec2.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-702) · [LMX adapter: math.lm2:10476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10476)

  Source: [ivec2.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-702) · [LMX adapter: math.lm2:10476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10476) · [ivec2.h:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-697) · [LMX adapter: math.lm2:10476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10476)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_80ad61ca3ee96454).

  <a id="reading-method-capi_80ad61ca3ee96454"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec2_add`](../../docs/core_catalog/bindings/math.lm2#L10384)

  **Call shape [`glms_ivec2_add`](../../docs/core_catalog/bindings/math.lm2#L10384):**

  ```lm2
  math.linear\cglm\glms_ivec2_add(input_a input_b)
  ```

  **Implementation in header:** [ivec2.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-187) · [LMX adapter: math.lm2:10378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10378)

  Source: [ivec2.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-187) · [LMX adapter: math.lm2:10378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10378) · [ivec2.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-181) · [LMX adapter: math.lm2:10378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10378)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_56ec08dd59e2946b).

  <a id="reading-method-capi_56ec08dd59e2946b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L10298)

  **Call shape [`glms_ivec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L10298):**

  ```lm2
  math.linear\cglm\glms_ivec2_addadd(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec2.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-325) · [LMX adapter: math.lm2:10290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10290)

  Source: [ivec2.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-325) · [LMX adapter: math.lm2:10290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10290) · [ivec2.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-318) · [LMX adapter: math.lm2:10290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10290)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1a6020b99d6f3833).

  <a id="reading-method-capi_1a6020b99d6f3833"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec2_addadds`](../../docs/core_catalog/bindings/math.lm2#L14486)

  **Call shape [`glms_ivec2_addadds`](../../docs/core_catalog/bindings/math.lm2#L14486):**

  ```lm2
  math.linear\cglm\glms_ivec2_addadds(input_a input_s input_dest)
  ```

  **Implementation in header:** [ivec2.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-342) · [LMX adapter: math.lm2:14475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14475)

  Source: [ivec2.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-342) · [LMX adapter: math.lm2:14475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14475) · [ivec2.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-335) · [LMX adapter: math.lm2:14475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14475)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ec51f6bc7a165ca5).

  <a id="reading-method-capi_ec51f6bc7a165ca5"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec2_adds`](../../docs/core_catalog/bindings/math.lm2#L14433)

  **Call shape [`glms_ivec2_adds`](../../docs/core_catalog/bindings/math.lm2#L14433):**

  ```lm2
  math.linear\cglm\glms_ivec2_adds(input_v input_s)
  ```

  **Implementation in header:** [ivec2.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-202) · [LMX adapter: math.lm2:14425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14425)

  Source: [ivec2.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-202) · [LMX adapter: math.lm2:14425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14425) · [ivec2.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-197) · [LMX adapter: math.lm2:14425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14425)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2ec57a150c8401d9).

  <a id="reading-method-capi_2ec57a150c8401d9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L10307)

  **Call shape [`glms_ivec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L10307):**

  ```lm2
  math.linear\cglm\glms_ivec2_addsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec2.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-495) · [LMX adapter: math.lm2:10290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10290)

  Source: [ivec2.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-495) · [LMX adapter: math.lm2:10290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10290) · [ivec2.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-488) · [LMX adapter: math.lm2:10290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10290)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5857271aa4084c5e).

  <a id="reading-method-capi_5857271aa4084c5e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec2_addsubs`](../../docs/core_catalog/bindings/math.lm2#L14495)

  **Call shape [`glms_ivec2_addsubs`](../../docs/core_catalog/bindings/math.lm2#L14495):**

  ```lm2
  math.linear\cglm\glms_ivec2_addsubs(input_a input_s input_dest)
  ```

  **Implementation in header:** [ivec2.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-512) · [LMX adapter: math.lm2:14475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14475)

  Source: [ivec2.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-512) · [LMX adapter: math.lm2:14475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14475) · [ivec2.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-505) · [LMX adapter: math.lm2:14475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14475)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1097ab0ae85b3c2b).

  <a id="reading-method-capi_1097ab0ae85b3c2b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L14470)

  **Call shape [`glms_ivec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L14470):**

  ```lm2
  math.linear\cglm\glms_ivec2_clamp(input_v input_minVal input_maxVal)
  ```

  **Implementation in header:** [ivec2.h:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-689) · [LMX adapter: math.lm2:14459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14459)

  Source: [ivec2.h:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-689) · [LMX adapter: math.lm2:14459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14459) · [ivec2.h:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-684) · [LMX adapter: math.lm2:14459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14459)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9af7ebd3e4a4442b).

  <a id="reading-method-capi_9af7ebd3e4a4442b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec2_cross`](../../docs/core_catalog/bindings/math.lm2#L10456)

  **Call shape [`glms_ivec2_cross`](../../docs/core_catalog/bindings/math.lm2#L10456):**

  ```lm2
  math.linear\cglm\glms_ivec2_cross(input_a input_b)
  ```

  **Implementation in header:** [ivec2.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-174) · [LMX adapter: math.lm2:10448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10448)

  Source: [ivec2.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-174) · [LMX adapter: math.lm2:10448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10448) · [ivec2.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-167) · [LMX adapter: math.lm2:10448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10448)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bede2ee9c3fc43b2).

  <a id="reading-method-capi_bede2ee9c3fc43b2"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec2_distance`](../../docs/core_catalog/bindings/math.lm2#L10444)

  **Call shape [`glms_ivec2_distance`](../../docs/core_catalog/bindings/math.lm2#L10444):**

  ```lm2
  math.linear\cglm\glms_ivec2_distance(input_a input_b)
  ```

  **Implementation in header:** [ivec2.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-607) · [LMX adapter: math.lm2:10436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10436)

  Source: [ivec2.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-607) · [LMX adapter: math.lm2:10436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10436) · [ivec2.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-601) · [LMX adapter: math.lm2:10436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10436)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b72871360feb2e70).

  <a id="reading-method-capi_b72871360feb2e70"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L10464)

  **Call shape [`glms_ivec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L10464):**

  ```lm2
  math.linear\cglm\glms_ivec2_distance2(input_a input_b)
  ```

  **Implementation in header:** [ivec2.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-594) · [LMX adapter: math.lm2:10448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10448)

  Source: [ivec2.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-594) · [LMX adapter: math.lm2:10448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10448) · [ivec2.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-588) · [LMX adapter: math.lm2:10448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10448)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e2c6ef968e5a03f9).

  <a id="reading-method-capi_e2c6ef968e5a03f9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec2_div`](../../docs/core_catalog/bindings/math.lm2#L10390)

  **Call shape [`glms_ivec2_div`](../../docs/core_catalog/bindings/math.lm2#L10390):**

  ```lm2
  math.linear\cglm\glms_ivec2_div(input_a input_b)
  ```

  **Implementation in header:** [ivec2.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-277) · [LMX adapter: math.lm2:10378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10378)

  Source: [ivec2.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-277) · [LMX adapter: math.lm2:10378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10378) · [ivec2.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-271) · [LMX adapter: math.lm2:10378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10378)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dd3dafd4f19f5b2c).

  <a id="reading-method-capi_dd3dafd4f19f5b2c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec2_divs`](../../docs/core_catalog/bindings/math.lm2#L14440)

  **Call shape [`glms_ivec2_divs`](../../docs/core_catalog/bindings/math.lm2#L14440):**

  ```lm2
  math.linear\cglm\glms_ivec2_divs(input_v input_s)
  ```

  **Implementation in header:** [ivec2.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-292) · [LMX adapter: math.lm2:14425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14425)

  Source: [ivec2.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-292) · [LMX adapter: math.lm2:14425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14425) · [ivec2.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-287) · [LMX adapter: math.lm2:14425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14425)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6ed968fd0e2b526d).

  <a id="reading-method-capi_6ed968fd0e2b526d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec2_dot`](../../docs/core_catalog/bindings/math.lm2#L10472)

  **Call shape [`glms_ivec2_dot`](../../docs/core_catalog/bindings/math.lm2#L10472):**

  ```lm2
  math.linear\cglm\glms_ivec2_dot(input_a input_b)
  ```

  **Implementation in header:** [ivec2.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-158) · [LMX adapter: math.lm2:10448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10448)

  Source: [ivec2.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-158) · [LMX adapter: math.lm2:10448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10448) · [ivec2.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-151) · [LMX adapter: math.lm2:10448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10448)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f0ebe09f10f19729).

  <a id="reading-method-capi_f0ebe09f10f19729"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec2_eq`](../../docs/core_catalog/bindings/math.lm2#L14421)

  **Call shape [`glms_ivec2_eq`](../../docs/core_catalog/bindings/math.lm2#L14421):**

  ```lm2
  math.linear\cglm\glms_ivec2_eq(input_v input_val)
  ```

  **Implementation in header:** [ivec2.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-633) · [LMX adapter: math.lm2:14413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14413)

  Source: [ivec2.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-633) · [LMX adapter: math.lm2:14413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14413) · [ivec2.h:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-628) · [LMX adapter: math.lm2:14413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14413)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_42fef36fe882a07a).

  <a id="reading-method-capi_42fef36fe882a07a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L10432)

  **Call shape [`glms_ivec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L10432):**

  ```lm2
  math.linear\cglm\glms_ivec2_eqv(input_a input_b)
  ```

  **Implementation in header:** [ivec2.h:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-645) · [LMX adapter: math.lm2:10424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10424)

  Source: [ivec2.h:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-645) · [LMX adapter: math.lm2:10424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10424) · [ivec2.h:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-640) · [LMX adapter: math.lm2:10424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10424)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1b74f1f7b61daa4b).

  <a id="reading-method-capi_1b74f1f7b61daa4b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec2_fill`](../../docs/core_catalog/bindings/math.lm2#L9852)

  **Call shape [`glms_ivec2_fill`](../../docs/core_catalog/bindings/math.lm2#L9852):**

  ```lm2
  math.linear\cglm\glms_ivec2_fill(input_val)
  ```

  **Implementation in header:** [ivec2.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-619) · [LMX adapter: math.lm2:9847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9847)

  Source: [ivec2.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-619) · [LMX adapter: math.lm2:9847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9847) · [ivec2.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-614) · [LMX adapter: math.lm2:9847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9847)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_25e9cd32caf94178).

  <a id="reading-method-capi_25e9cd32caf94178"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L10315)

  **Call shape [`glms_ivec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L10315):**

  ```lm2
  math.linear\cglm\glms_ivec2_maxadd(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec2.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-427) · [LMX adapter: math.lm2:10290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10290)

  Source: [ivec2.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-427) · [LMX adapter: math.lm2:10290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10290) · [ivec2.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-420) · [LMX adapter: math.lm2:10290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10290)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_87d4bd8eba2bde78).

  <a id="reading-method-capi_87d4bd8eba2bde78"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L10323)

  **Call shape [`glms_ivec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L10323):**

  ```lm2
  math.linear\cglm\glms_ivec2_maxsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec2.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-563) · [LMX adapter: math.lm2:10290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10290)

  Source: [ivec2.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-563) · [LMX adapter: math.lm2:10290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10290) · [ivec2.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-556) · [LMX adapter: math.lm2:10290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10290)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b5efd8d7508cd50d).

  <a id="reading-method-capi_b5efd8d7508cd50d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L10396)

  **Call shape [`glms_ivec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L10396):**

  ```lm2
  math.linear\cglm\glms_ivec2_maxv(input_a input_b)
  ```

  **Implementation in header:** [ivec2.h:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-658) · [LMX adapter: math.lm2:10378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10378)

  Source: [ivec2.h:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-658) · [LMX adapter: math.lm2:10378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10378) · [ivec2.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-652) · [LMX adapter: math.lm2:10378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10378)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9933cc105e534c89).

  <a id="reading-method-capi_9933cc105e534c89"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L10331)

  **Call shape [`glms_ivec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L10331):**

  ```lm2
  math.linear\cglm\glms_ivec2_minadd(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec2.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-444) · [LMX adapter: math.lm2:10290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10290)

  Source: [ivec2.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-444) · [LMX adapter: math.lm2:10290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10290) · [ivec2.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-437) · [LMX adapter: math.lm2:10290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10290)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e6041d2b90cf8799).

  <a id="reading-method-capi_e6041d2b90cf8799"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L10339)

  **Call shape [`glms_ivec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L10339):**

  ```lm2
  math.linear\cglm\glms_ivec2_minsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec2.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-580) · [LMX adapter: math.lm2:10290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10290)

  Source: [ivec2.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-580) · [LMX adapter: math.lm2:10290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10290) · [ivec2.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-573) · [LMX adapter: math.lm2:10290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10290)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_64e615ff072a4287).

  <a id="reading-method-capi_64e615ff072a4287"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec2_minv`](../../docs/core_catalog/bindings/math.lm2#L10402)

  **Call shape [`glms_ivec2_minv`](../../docs/core_catalog/bindings/math.lm2#L10402):**

  ```lm2
  math.linear\cglm\glms_ivec2_minv(input_a input_b)
  ```

  **Implementation in header:** [ivec2.h:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-673) · [LMX adapter: math.lm2:10378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10378)

  Source: [ivec2.h:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-673) · [LMX adapter: math.lm2:10378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10378) · [ivec2.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-667) · [LMX adapter: math.lm2:10378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10378)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1f7dc9b1bc8014b4).

  <a id="reading-method-capi_1f7dc9b1bc8014b4"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec2_mod`](../../docs/core_catalog/bindings/math.lm2#L10408)

  **Call shape [`glms_ivec2_mod`](../../docs/core_catalog/bindings/math.lm2#L10408):**

  ```lm2
  math.linear\cglm\glms_ivec2_mod(input_a input_b)
  ```

  **Implementation in header:** [ivec2.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-307) · [LMX adapter: math.lm2:10378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10378)

  Source: [ivec2.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-307) · [LMX adapter: math.lm2:10378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10378) · [ivec2.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-301) · [LMX adapter: math.lm2:10378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10378)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2f18fe755afcf5de).

  <a id="reading-method-capi_2f18fe755afcf5de"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec2_mul`](../../docs/core_catalog/bindings/math.lm2#L10414)

  **Call shape [`glms_ivec2_mul`](../../docs/core_catalog/bindings/math.lm2#L10414):**

  ```lm2
  math.linear\cglm\glms_ivec2_mul(input_a input_b)
  ```

  **Implementation in header:** [ivec2.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-247) · [LMX adapter: math.lm2:10378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10378)

  Source: [ivec2.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-247) · [LMX adapter: math.lm2:10378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10378) · [ivec2.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-241) · [LMX adapter: math.lm2:10378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10378)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d653bb9bead227d7).

  <a id="reading-method-capi_d653bb9bead227d7"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L10347)

  **Call shape [`glms_ivec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L10347):**

  ```lm2
  math.linear\cglm\glms_ivec2_muladd(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec2.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-393) · [LMX adapter: math.lm2:10290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10290)

  Source: [ivec2.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-393) · [LMX adapter: math.lm2:10290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10290) · [ivec2.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-386) · [LMX adapter: math.lm2:10290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10290)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_554701327206b5ca).

  <a id="reading-method-capi_554701327206b5ca"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L14504)

  **Call shape [`glms_ivec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L14504):**

  ```lm2
  math.linear\cglm\glms_ivec2_muladds(input_a input_s input_dest)
  ```

  **Implementation in header:** [ivec2.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-410) · [LMX adapter: math.lm2:14475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14475)

  Source: [ivec2.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-410) · [LMX adapter: math.lm2:14475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14475) · [ivec2.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-403) · [LMX adapter: math.lm2:14475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14475)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_344f8d81e329f6fd).

  <a id="reading-method-capi_344f8d81e329f6fd"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L10356)

  **Call shape [`glms_ivec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L10356):**

  ```lm2
  math.linear\cglm\glms_ivec2_mulsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec2.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-529) · [LMX adapter: math.lm2:10290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10290)

  Source: [ivec2.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-529) · [LMX adapter: math.lm2:10290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10290) · [ivec2.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-522) · [LMX adapter: math.lm2:10290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10290)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_35990844016726f0).

  <a id="reading-method-capi_35990844016726f0"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L14513)

  **Call shape [`glms_ivec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L14513):**

  ```lm2
  math.linear\cglm\glms_ivec2_mulsubs(input_a input_s input_dest)
  ```

  **Implementation in header:** [ivec2.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-546) · [LMX adapter: math.lm2:14475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14475)

  Source: [ivec2.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-546) · [LMX adapter: math.lm2:14475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14475) · [ivec2.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-539) · [LMX adapter: math.lm2:14475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14475)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8c51273c80bbc65f).

  <a id="reading-method-capi_8c51273c80bbc65f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec2_one`](../../docs/core_catalog/bindings/math.lm2#L23789)

  **Call shape [`glms_ivec2_one`](../../docs/core_catalog/bindings/math.lm2#L23789):**

  ```lm2
  math.linear\cglm\glms_ivec2_one()
  ```

  **Implementation in header:** [ivec2.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-142) · [LMX adapter: math.lm2:23784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23784)

  Source: [ivec2.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-142) · [LMX adapter: math.lm2:23784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23784)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d213acac722be01f).

  <a id="reading-method-capi_d213acac722be01f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec2_pack`](../../docs/core_catalog/bindings/math.lm2#L14408)

  **Call shape [`glms_ivec2_pack`](../../docs/core_catalog/bindings/math.lm2#L14408):**

  ```lm2
  math.linear\cglm\glms_ivec2_pack(input_dst input_src input_len)
  ```

  **Implementation in header:** [ivec2.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-97) · [LMX adapter: math.lm2:14397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14397)

  Source: [ivec2.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-97) · [LMX adapter: math.lm2:14397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14397) · [ivec2.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-91) · [LMX adapter: math.lm2:14397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14397)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c70859e2783ae367).

  <a id="reading-method-capi_c70859e2783ae367"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec2_print`](../../docs/core_catalog/bindings/math.lm2#L14392)

  **Call shape [`glms_ivec2_print`](../../docs/core_catalog/bindings/math.lm2#L14392):**

  ```lm2
  math.linear\cglm\glms_ivec2_print(input_vec input_ostream)
  ```

  **Implementation in header:** [io.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-84) · [LMX adapter: math.lm2:14386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14386)

  Source: [io.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-84) · [LMX adapter: math.lm2:14386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14386) · [io.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-84) · [LMX adapter: math.lm2:14386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14386)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0605bcb56a5f5514).

  <a id="reading-method-capi_0605bcb56a5f5514"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec2_scale`](../../docs/core_catalog/bindings/math.lm2#L14447)

  **Call shape [`glms_ivec2_scale`](../../docs/core_catalog/bindings/math.lm2#L14447):**

  ```lm2
  math.linear\cglm\glms_ivec2_scale(input_v input_s)
  ```

  **Implementation in header:** [ivec2.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-262) · [LMX adapter: math.lm2:14425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14425)

  Source: [ivec2.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-262) · [LMX adapter: math.lm2:14425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14425) · [ivec2.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-257) · [LMX adapter: math.lm2:14425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14425)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d4e2ae255f58110e).

  <a id="reading-method-capi_d4e2ae255f58110e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec2_sub`](../../docs/core_catalog/bindings/math.lm2#L10420)

  **Call shape [`glms_ivec2_sub`](../../docs/core_catalog/bindings/math.lm2#L10420):**

  ```lm2
  math.linear\cglm\glms_ivec2_sub(input_a input_b)
  ```

  **Implementation in header:** [ivec2.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-217) · [LMX adapter: math.lm2:10378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10378)

  Source: [ivec2.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-217) · [LMX adapter: math.lm2:10378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10378) · [ivec2.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-211) · [LMX adapter: math.lm2:10378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10378)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c08ae1e3b47f41d8).

  <a id="reading-method-capi_c08ae1e3b47f41d8"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L10365)

  **Call shape [`glms_ivec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L10365):**

  ```lm2
  math.linear\cglm\glms_ivec2_subadd(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec2.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-359) · [LMX adapter: math.lm2:10290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10290)

  Source: [ivec2.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-359) · [LMX adapter: math.lm2:10290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10290) · [ivec2.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-352) · [LMX adapter: math.lm2:10290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10290)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ee932213ebff2538).

  <a id="reading-method-capi_ee932213ebff2538"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec2_subadds`](../../docs/core_catalog/bindings/math.lm2#L14522)

  **Call shape [`glms_ivec2_subadds`](../../docs/core_catalog/bindings/math.lm2#L14522):**

  ```lm2
  math.linear\cglm\glms_ivec2_subadds(input_a input_s input_dest)
  ```

  **Implementation in header:** [ivec2.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-376) · [LMX adapter: math.lm2:14475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14475)

  Source: [ivec2.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-376) · [LMX adapter: math.lm2:14475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14475) · [ivec2.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-369) · [LMX adapter: math.lm2:14475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14475)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b232892dcb172a24).

  <a id="reading-method-capi_b232892dcb172a24"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec2_subs`](../../docs/core_catalog/bindings/math.lm2#L14454)

  **Call shape [`glms_ivec2_subs`](../../docs/core_catalog/bindings/math.lm2#L14454):**

  ```lm2
  math.linear\cglm\glms_ivec2_subs(input_v input_s)
  ```

  **Implementation in header:** [ivec2.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-232) · [LMX adapter: math.lm2:14425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14425)

  Source: [ivec2.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-232) · [LMX adapter: math.lm2:14425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14425) · [ivec2.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-227) · [LMX adapter: math.lm2:14425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14425)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dccaf2880f1b2e79).

  <a id="reading-method-capi_dccaf2880f1b2e79"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L10374)

  **Call shape [`glms_ivec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L10374):**

  ```lm2
  math.linear\cglm\glms_ivec2_subsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec2.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-461) · [LMX adapter: math.lm2:10290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10290)

  Source: [ivec2.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-461) · [LMX adapter: math.lm2:10290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10290) · [ivec2.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-454) · [LMX adapter: math.lm2:10290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10290)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_28e0babb24f63b57).

  <a id="reading-method-capi_28e0babb24f63b57"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec2_subsubs`](../../docs/core_catalog/bindings/math.lm2#L14531)

  **Call shape [`glms_ivec2_subsubs`](../../docs/core_catalog/bindings/math.lm2#L14531):**

  ```lm2
  math.linear\cglm\glms_ivec2_subsubs(input_a input_s input_dest)
  ```

  **Implementation in header:** [ivec2.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-478) · [LMX adapter: math.lm2:14475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14475)

  Source: [ivec2.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-478) · [LMX adapter: math.lm2:14475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14475) · [ivec2.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-471) · [LMX adapter: math.lm2:14475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14475)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4fe30fc36881df5c).

  <a id="reading-method-capi_4fe30fc36881df5c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec2_unpack`](../../docs/core_catalog/bindings/math.lm2#L14148)

  **Call shape [`glms_ivec2_unpack`](../../docs/core_catalog/bindings/math.lm2#L14148):**

  ```lm2
  math.linear\cglm\glms_ivec2_unpack(input_dst input_src input_len)
  ```

  **Implementation in header:** [ivec2.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-114) · [LMX adapter: math.lm2:14137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14137)

  Source: [ivec2.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-114) · [LMX adapter: math.lm2:14137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14137) · [ivec2.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-108) · [LMX adapter: math.lm2:14137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14137)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8544584ac4ec0cfa).

  <a id="reading-method-capi_8544584ac4ec0cfa"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec2_zero`](../../docs/core_catalog/bindings/math.lm2#L23794)

  **Call shape [`glms_ivec2_zero`](../../docs/core_catalog/bindings/math.lm2#L23794):**

  ```lm2
  math.linear\cglm\glms_ivec2_zero()
  ```

  **Implementation in header:** [ivec2.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-129) · [LMX adapter: math.lm2:23784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23784)

  Source: [ivec2.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-129) · [LMX adapter: math.lm2:23784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23784)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e98b27b83d933802).

  <a id="reading-method-capi_e98b27b83d933802"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

<a id="family-iv3"></a>
### Three-component integer vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v`, `src` | Input vectors of 3 integer components (`ivec3`); array `clamp` modifies it in place, while `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |
| `dst`, `len` | `pack`/`unpack` converts `len` vectors between array and structure representations into `dst`; `mask` selects components for `swizzle`. |

- [`math.linear\glms_ivec3`](../../docs/core_catalog/bindings/math.lm2#L11588)

  init ivec3 using ivec4

  **Result:** destination

  **Call shape [`glms_ivec3`](../../docs/core_catalog/bindings/math.lm2#L11588):**

  ```lm2
  math.linear\cglm\glms_ivec3(input_v4)
  ```

  <a id="worked-capi_ccc0ce92f63c0623"></a>
  **LMX example · `glms_ivec3`**

  Collect the inputs of `glms_ivec3` in one method description.

  ```lm2
  ReadGlmsIvec3:
      v4 :math.linear\cglm\ivec4s
      return: math.linear\cglm\ivec3s
      run:
          return: math.linear\cglm\glms_ivec3(v4)
  ```

  Calling `run` yields a `ivec3s` value that another method of the same input type can receive.

  **Implementation in header:** [ivec3.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-82) · [LMX adapter: math.lm2:11581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11581)

  Source: [ivec3.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-74) · [LMX adapter: math.lm2:11581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11581) · [ivec3.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-82) · [LMX adapter: math.lm2:11581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11581)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ccc0ce92f63c0623).

  <a id="reading-method-capi_ccc0ce92f63c0623"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec3_`](../../docs/core_catalog/bindings/math.lm2#L23972)

  pack an array of ivec3 into an array of ivec3s

  **Call shape [`glms_ivec3_`](../../docs/core_catalog/bindings/math.lm2#L23972):**

  ```lm2
  math.linear\cglm\glms_ivec3_(input_arg1)
  ```

  <details>
  <summary>Implementation in header — source variants (41)</summary>

  - [ivec3.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-97) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec3.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-114) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec3.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-129) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec3.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-142) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec3.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-158) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec3.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-175) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec3.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-189) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec3.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-202) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec3.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-217) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec3.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-232) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec3.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-247) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec3.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-262) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec3.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-277) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec3.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-292) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec3.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-307) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec3.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-324) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec3.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-342) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec3.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-359) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec3.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-376) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec3.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-393) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec3.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-410) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec3.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-427) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec3.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-444) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec3.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-461) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec3.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-478) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec3.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-495) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec3.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-512) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec3.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-529) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec3.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-546) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec3.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-563) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec3.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-580) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec3.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-597) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec3.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-611) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec3.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-624) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec3.h:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-636) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec3.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-650) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec3.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-662) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec3.h:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-675) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec3.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-690) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec3.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-706) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec3.h:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-719) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)

  </details>

  Source: [ivec3.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-88) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959) · [ivec3.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-97) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8de817da840f6000).

  <a id="reading-method-capi_8de817da840f6000"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec3_abs`](../../docs/core_catalog/bindings/math.lm2#L11084)

  **Call shape [`glms_ivec3_abs`](../../docs/core_catalog/bindings/math.lm2#L11084):**

  ```lm2
  math.linear\cglm\glms_ivec3_abs(input_v)
  ```

  **Implementation in header:** [ivec3.h:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-719) · [LMX adapter: math.lm2:11079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11079)

  Source: [ivec3.h:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-719) · [LMX adapter: math.lm2:11079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11079) · [ivec3.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-714) · [LMX adapter: math.lm2:11079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11079)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_504ae1572969a5f4).

  <a id="reading-method-capi_504ae1572969a5f4"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec3_add`](../../docs/core_catalog/bindings/math.lm2#L10995)

  **Call shape [`glms_ivec3_add`](../../docs/core_catalog/bindings/math.lm2#L10995):**

  ```lm2
  math.linear\cglm\glms_ivec3_add(input_a input_b)
  ```

  **Implementation in header:** [ivec3.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-202) · [LMX adapter: math.lm2:10989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10989)

  Source: [ivec3.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-202) · [LMX adapter: math.lm2:10989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10989) · [ivec3.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-196) · [LMX adapter: math.lm2:10989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10989)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_63eb0a3163da92bb).

  <a id="reading-method-capi_63eb0a3163da92bb"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L10909)

  **Call shape [`glms_ivec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L10909):**

  ```lm2
  math.linear\cglm\glms_ivec3_addadd(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec3.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-342) · [LMX adapter: math.lm2:10901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10901)

  Source: [ivec3.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-342) · [LMX adapter: math.lm2:10901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10901) · [ivec3.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-335) · [LMX adapter: math.lm2:10901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10901)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6e224b8a6c612d92).

  <a id="reading-method-capi_6e224b8a6c612d92"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec3_addadds`](../../docs/core_catalog/bindings/math.lm2#L14919)

  **Call shape [`glms_ivec3_addadds`](../../docs/core_catalog/bindings/math.lm2#L14919):**

  ```lm2
  math.linear\cglm\glms_ivec3_addadds(input_a input_s input_dest)
  ```

  **Implementation in header:** [ivec3.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-359) · [LMX adapter: math.lm2:14908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14908)

  Source: [ivec3.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-359) · [LMX adapter: math.lm2:14908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14908) · [ivec3.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-352) · [LMX adapter: math.lm2:14908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14908)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6e21e9df2e29dc43).

  <a id="reading-method-capi_6e21e9df2e29dc43"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec3_adds`](../../docs/core_catalog/bindings/math.lm2#L14866)

  **Call shape [`glms_ivec3_adds`](../../docs/core_catalog/bindings/math.lm2#L14866):**

  ```lm2
  math.linear\cglm\glms_ivec3_adds(input_v input_s)
  ```

  **Implementation in header:** [ivec3.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-217) · [LMX adapter: math.lm2:14858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14858)

  Source: [ivec3.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-217) · [LMX adapter: math.lm2:14858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14858) · [ivec3.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-212) · [LMX adapter: math.lm2:14858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14858)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_68a2e7bdbaeb90b7).

  <a id="reading-method-capi_68a2e7bdbaeb90b7"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L10918)

  **Call shape [`glms_ivec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L10918):**

  ```lm2
  math.linear\cglm\glms_ivec3_addsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec3.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-512) · [LMX adapter: math.lm2:10901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10901)

  Source: [ivec3.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-512) · [LMX adapter: math.lm2:10901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10901) · [ivec3.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-505) · [LMX adapter: math.lm2:10901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10901)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0df256a5b224574a).

  <a id="reading-method-capi_0df256a5b224574a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec3_addsubs`](../../docs/core_catalog/bindings/math.lm2#L14928)

  **Call shape [`glms_ivec3_addsubs`](../../docs/core_catalog/bindings/math.lm2#L14928):**

  ```lm2
  math.linear\cglm\glms_ivec3_addsubs(input_a input_s input_dest)
  ```

  **Implementation in header:** [ivec3.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-529) · [LMX adapter: math.lm2:14908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14908)

  Source: [ivec3.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-529) · [LMX adapter: math.lm2:14908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14908) · [ivec3.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-522) · [LMX adapter: math.lm2:14908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14908)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_60f1214e5fd89ef8).

  <a id="reading-method-capi_60f1214e5fd89ef8"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L14903)

  **Call shape [`glms_ivec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L14903):**

  ```lm2
  math.linear\cglm\glms_ivec3_clamp(input_v input_minVal input_maxVal)
  ```

  **Implementation in header:** [ivec3.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-706) · [LMX adapter: math.lm2:14892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14892)

  Source: [ivec3.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-706) · [LMX adapter: math.lm2:14892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14892) · [ivec3.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-701) · [LMX adapter: math.lm2:14892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14892)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dbe01074bbeb0b9c).

  <a id="reading-method-capi_dbe01074bbeb0b9c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec3_distance`](../../docs/core_catalog/bindings/math.lm2#L11055)

  **Call shape [`glms_ivec3_distance`](../../docs/core_catalog/bindings/math.lm2#L11055):**

  ```lm2
  math.linear\cglm\glms_ivec3_distance(input_a input_b)
  ```

  **Implementation in header:** [ivec3.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-624) · [LMX adapter: math.lm2:11047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11047)

  Source: [ivec3.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-624) · [LMX adapter: math.lm2:11047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11047) · [ivec3.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-618) · [LMX adapter: math.lm2:11047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11047)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ec3a17f8aef0550b).

  <a id="reading-method-capi_ec3a17f8aef0550b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L11067)

  **Call shape [`glms_ivec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L11067):**

  ```lm2
  math.linear\cglm\glms_ivec3_distance2(input_a input_b)
  ```

  **Implementation in header:** [ivec3.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-611) · [LMX adapter: math.lm2:11059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11059)

  Source: [ivec3.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-611) · [LMX adapter: math.lm2:11059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11059) · [ivec3.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-605) · [LMX adapter: math.lm2:11059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11059)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_574749e61a2a09e2).

  <a id="reading-method-capi_574749e61a2a09e2"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec3_div`](../../docs/core_catalog/bindings/math.lm2#L11001)

  **Call shape [`glms_ivec3_div`](../../docs/core_catalog/bindings/math.lm2#L11001):**

  ```lm2
  math.linear\cglm\glms_ivec3_div(input_a input_b)
  ```

  **Implementation in header:** [ivec3.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-292) · [LMX adapter: math.lm2:10989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10989)

  Source: [ivec3.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-292) · [LMX adapter: math.lm2:10989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10989) · [ivec3.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-286) · [LMX adapter: math.lm2:10989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10989)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b9396b5089d9d1c8).

  <a id="reading-method-capi_b9396b5089d9d1c8"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec3_divs`](../../docs/core_catalog/bindings/math.lm2#L14873)

  **Call shape [`glms_ivec3_divs`](../../docs/core_catalog/bindings/math.lm2#L14873):**

  ```lm2
  math.linear\cglm\glms_ivec3_divs(input_v input_s)
  ```

  **Implementation in header:** [ivec3.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-307) · [LMX adapter: math.lm2:14858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14858)

  Source: [ivec3.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-307) · [LMX adapter: math.lm2:14858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14858) · [ivec3.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-302) · [LMX adapter: math.lm2:14858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14858)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ebfa8d3e8ac5656a).

  <a id="reading-method-capi_ebfa8d3e8ac5656a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec3_dot`](../../docs/core_catalog/bindings/math.lm2#L11075)

  **Call shape [`glms_ivec3_dot`](../../docs/core_catalog/bindings/math.lm2#L11075):**

  ```lm2
  math.linear\cglm\glms_ivec3_dot(input_a input_b)
  ```

  **Implementation in header:** [ivec3.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-158) · [LMX adapter: math.lm2:11059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11059)

  Source: [ivec3.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-158) · [LMX adapter: math.lm2:11059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11059) · [ivec3.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-151) · [LMX adapter: math.lm2:11059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11059)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e68deeff8750fa8a).

  <a id="reading-method-capi_e68deeff8750fa8a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec3_eq`](../../docs/core_catalog/bindings/math.lm2#L14854)

  **Call shape [`glms_ivec3_eq`](../../docs/core_catalog/bindings/math.lm2#L14854):**

  ```lm2
  math.linear\cglm\glms_ivec3_eq(input_v input_val)
  ```

  **Implementation in header:** [ivec3.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-650) · [LMX adapter: math.lm2:14846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14846)

  Source: [ivec3.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-650) · [LMX adapter: math.lm2:14846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14846) · [ivec3.h:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-645) · [LMX adapter: math.lm2:14846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14846)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e94ec4ca15ddee30).

  <a id="reading-method-capi_e94ec4ca15ddee30"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L11043)

  **Call shape [`glms_ivec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L11043):**

  ```lm2
  math.linear\cglm\glms_ivec3_eqv(input_a input_b)
  ```

  **Implementation in header:** [ivec3.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-662) · [LMX adapter: math.lm2:11035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11035)

  Source: [ivec3.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-662) · [LMX adapter: math.lm2:11035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11035) · [ivec3.h:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-657) · [LMX adapter: math.lm2:11035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11035)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_55e0dd213851bef7).

  <a id="reading-method-capi_55e0dd213851bef7"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec3_fill`](../../docs/core_catalog/bindings/math.lm2#L9861)

  **Call shape [`glms_ivec3_fill`](../../docs/core_catalog/bindings/math.lm2#L9861):**

  ```lm2
  math.linear\cglm\glms_ivec3_fill(input_val)
  ```

  **Implementation in header:** [ivec3.h:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-636) · [LMX adapter: math.lm2:9856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9856)

  Source: [ivec3.h:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-636) · [LMX adapter: math.lm2:9856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9856) · [ivec3.h:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-631) · [LMX adapter: math.lm2:9856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9856)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4156aa026a09644a).

  <a id="reading-method-capi_4156aa026a09644a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L10926)

  **Call shape [`glms_ivec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L10926):**

  ```lm2
  math.linear\cglm\glms_ivec3_maxadd(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec3.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-444) · [LMX adapter: math.lm2:10901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10901)

  Source: [ivec3.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-444) · [LMX adapter: math.lm2:10901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10901) · [ivec3.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-437) · [LMX adapter: math.lm2:10901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10901)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fe77667afb46db98).

  <a id="reading-method-capi_fe77667afb46db98"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L10934)

  **Call shape [`glms_ivec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L10934):**

  ```lm2
  math.linear\cglm\glms_ivec3_maxsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec3.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-580) · [LMX adapter: math.lm2:10901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10901)

  Source: [ivec3.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-580) · [LMX adapter: math.lm2:10901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10901) · [ivec3.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-573) · [LMX adapter: math.lm2:10901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10901)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_53ecfd876df7d6c6).

  <a id="reading-method-capi_53ecfd876df7d6c6"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L11007)

  **Call shape [`glms_ivec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L11007):**

  ```lm2
  math.linear\cglm\glms_ivec3_maxv(input_a input_b)
  ```

  **Implementation in header:** [ivec3.h:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-675) · [LMX adapter: math.lm2:10989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10989)

  Source: [ivec3.h:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-675) · [LMX adapter: math.lm2:10989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10989) · [ivec3.h:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-669) · [LMX adapter: math.lm2:10989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10989)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c608326292be055a).

  <a id="reading-method-capi_c608326292be055a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L10942)

  **Call shape [`glms_ivec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L10942):**

  ```lm2
  math.linear\cglm\glms_ivec3_minadd(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec3.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-461) · [LMX adapter: math.lm2:10901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10901)

  Source: [ivec3.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-461) · [LMX adapter: math.lm2:10901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10901) · [ivec3.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-454) · [LMX adapter: math.lm2:10901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10901)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_20e43de99aad01d4).

  <a id="reading-method-capi_20e43de99aad01d4"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L10950)

  **Call shape [`glms_ivec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L10950):**

  ```lm2
  math.linear\cglm\glms_ivec3_minsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec3.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-597) · [LMX adapter: math.lm2:10901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10901)

  Source: [ivec3.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-597) · [LMX adapter: math.lm2:10901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10901) · [ivec3.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-590) · [LMX adapter: math.lm2:10901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10901)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_87b2c09680dfc722).

  <a id="reading-method-capi_87b2c09680dfc722"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec3_minv`](../../docs/core_catalog/bindings/math.lm2#L11013)

  **Call shape [`glms_ivec3_minv`](../../docs/core_catalog/bindings/math.lm2#L11013):**

  ```lm2
  math.linear\cglm\glms_ivec3_minv(input_a input_b)
  ```

  **Implementation in header:** [ivec3.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-690) · [LMX adapter: math.lm2:10989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10989)

  Source: [ivec3.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-690) · [LMX adapter: math.lm2:10989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10989) · [ivec3.h:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-684) · [LMX adapter: math.lm2:10989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10989)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b1df7cc5f98cc18e).

  <a id="reading-method-capi_b1df7cc5f98cc18e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec3_mod`](../../docs/core_catalog/bindings/math.lm2#L11019)

  **Call shape [`glms_ivec3_mod`](../../docs/core_catalog/bindings/math.lm2#L11019):**

  ```lm2
  math.linear\cglm\glms_ivec3_mod(input_a input_b)
  ```

  **Implementation in header:** [ivec3.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-324) · [LMX adapter: math.lm2:10989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10989)

  Source: [ivec3.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-324) · [LMX adapter: math.lm2:10989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10989) · [ivec3.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-318) · [LMX adapter: math.lm2:10989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10989)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4c33ea2ef8d69271).

  <a id="reading-method-capi_4c33ea2ef8d69271"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec3_mul`](../../docs/core_catalog/bindings/math.lm2#L11025)

  **Call shape [`glms_ivec3_mul`](../../docs/core_catalog/bindings/math.lm2#L11025):**

  ```lm2
  math.linear\cglm\glms_ivec3_mul(input_a input_b)
  ```

  **Implementation in header:** [ivec3.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-262) · [LMX adapter: math.lm2:10989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10989)

  Source: [ivec3.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-262) · [LMX adapter: math.lm2:10989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10989) · [ivec3.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-256) · [LMX adapter: math.lm2:10989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10989)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9b4db4a4e8e286c3).

  <a id="reading-method-capi_9b4db4a4e8e286c3"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L10958)

  **Call shape [`glms_ivec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L10958):**

  ```lm2
  math.linear\cglm\glms_ivec3_muladd(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec3.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-410) · [LMX adapter: math.lm2:10901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10901)

  Source: [ivec3.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-410) · [LMX adapter: math.lm2:10901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10901) · [ivec3.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-403) · [LMX adapter: math.lm2:10901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10901)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_549fe0de1d5dd782).

  <a id="reading-method-capi_549fe0de1d5dd782"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L14937)

  **Call shape [`glms_ivec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L14937):**

  ```lm2
  math.linear\cglm\glms_ivec3_muladds(input_a input_s input_dest)
  ```

  **Implementation in header:** [ivec3.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-427) · [LMX adapter: math.lm2:14908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14908)

  Source: [ivec3.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-427) · [LMX adapter: math.lm2:14908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14908) · [ivec3.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-420) · [LMX adapter: math.lm2:14908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14908)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_83b9734749f3b4e4).

  <a id="reading-method-capi_83b9734749f3b4e4"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L10967)

  **Call shape [`glms_ivec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L10967):**

  ```lm2
  math.linear\cglm\glms_ivec3_mulsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec3.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-546) · [LMX adapter: math.lm2:10901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10901)

  Source: [ivec3.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-546) · [LMX adapter: math.lm2:10901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10901) · [ivec3.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-539) · [LMX adapter: math.lm2:10901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10901)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9683c50655de9592).

  <a id="reading-method-capi_9683c50655de9592"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L14946)

  **Call shape [`glms_ivec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L14946):**

  ```lm2
  math.linear\cglm\glms_ivec3_mulsubs(input_a input_s input_dest)
  ```

  **Implementation in header:** [ivec3.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-563) · [LMX adapter: math.lm2:14908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14908)

  Source: [ivec3.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-563) · [LMX adapter: math.lm2:14908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14908) · [ivec3.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-556) · [LMX adapter: math.lm2:14908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14908)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_34ee37956730fc0f).

  <a id="reading-method-capi_34ee37956730fc0f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec3_norm`](../../docs/core_catalog/bindings/math.lm2#L11093)

  **Call shape [`glms_ivec3_norm`](../../docs/core_catalog/bindings/math.lm2#L11093):**

  ```lm2
  math.linear\cglm\glms_ivec3_norm(input_v)
  ```

  **Implementation in header:** [ivec3.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-189) · [LMX adapter: math.lm2:11088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11088)

  Source: [ivec3.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-189) · [LMX adapter: math.lm2:11088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11088) · [ivec3.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-183) · [LMX adapter: math.lm2:11088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11088)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6d32a0a5ae6fcebc).

  <a id="reading-method-capi_6d32a0a5ae6fcebc"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L11099)

  **Call shape [`glms_ivec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L11099):**

  ```lm2
  math.linear\cglm\glms_ivec3_norm2(input_v)
  ```

  **Implementation in header:** [ivec3.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-175) · [LMX adapter: math.lm2:11088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11088)

  Source: [ivec3.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-175) · [LMX adapter: math.lm2:11088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11088) · [ivec3.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-169) · [LMX adapter: math.lm2:11088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11088)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e3839883fc4909a7).

  <a id="reading-method-capi_e3839883fc4909a7"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec3_one`](../../docs/core_catalog/bindings/math.lm2#L23802)

  **Call shape [`glms_ivec3_one`](../../docs/core_catalog/bindings/math.lm2#L23802):**

  ```lm2
  math.linear\cglm\glms_ivec3_one()
  ```

  **Implementation in header:** [ivec3.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-142) · [LMX adapter: math.lm2:23797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23797)

  Source: [ivec3.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-142) · [LMX adapter: math.lm2:23797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23797)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1cd6f9987d7fd5d7).

  <a id="reading-method-capi_1cd6f9987d7fd5d7"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec3_pack`](../../docs/core_catalog/bindings/math.lm2#L14828)

  **Call shape [`glms_ivec3_pack`](../../docs/core_catalog/bindings/math.lm2#L14828):**

  ```lm2
  math.linear\cglm\glms_ivec3_pack(input_dst input_src input_len)
  ```

  **Implementation in header:** [ivec3.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-97) · [LMX adapter: math.lm2:14817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14817)

  Source: [ivec3.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-97) · [LMX adapter: math.lm2:14817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14817) · [ivec3.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-91) · [LMX adapter: math.lm2:14817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14817)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_31ba2fd71c28ed02).

  <a id="reading-method-capi_31ba2fd71c28ed02"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec3_print`](../../docs/core_catalog/bindings/math.lm2#L14812)

  **Call shape [`glms_ivec3_print`](../../docs/core_catalog/bindings/math.lm2#L14812):**

  ```lm2
  math.linear\cglm\glms_ivec3_print(input_vec input_ostream)
  ```

  **Implementation in header:** [io.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-70) · [LMX adapter: math.lm2:14806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14806)

  Source: [io.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-70) · [LMX adapter: math.lm2:14806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14806) · [io.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-70) · [LMX adapter: math.lm2:14806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14806)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d8ddb5be0ac3c7cf).

  <a id="reading-method-capi_d8ddb5be0ac3c7cf"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec3_scale`](../../docs/core_catalog/bindings/math.lm2#L14880)

  **Call shape [`glms_ivec3_scale`](../../docs/core_catalog/bindings/math.lm2#L14880):**

  ```lm2
  math.linear\cglm\glms_ivec3_scale(input_v input_s)
  ```

  **Implementation in header:** [ivec3.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-277) · [LMX adapter: math.lm2:14858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14858)

  Source: [ivec3.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-277) · [LMX adapter: math.lm2:14858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14858) · [ivec3.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-272) · [LMX adapter: math.lm2:14858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14858)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_54eb9903a5581250).

  <a id="reading-method-capi_54eb9903a5581250"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec3_sub`](../../docs/core_catalog/bindings/math.lm2#L11031)

  **Call shape [`glms_ivec3_sub`](../../docs/core_catalog/bindings/math.lm2#L11031):**

  ```lm2
  math.linear\cglm\glms_ivec3_sub(input_a input_b)
  ```

  **Implementation in header:** [ivec3.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-232) · [LMX adapter: math.lm2:10989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10989)

  Source: [ivec3.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-232) · [LMX adapter: math.lm2:10989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10989) · [ivec3.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-226) · [LMX adapter: math.lm2:10989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10989)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4d3055d4f7d7ad99).

  <a id="reading-method-capi_4d3055d4f7d7ad99"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L10976)

  **Call shape [`glms_ivec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L10976):**

  ```lm2
  math.linear\cglm\glms_ivec3_subadd(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec3.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-376) · [LMX adapter: math.lm2:10901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10901)

  Source: [ivec3.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-376) · [LMX adapter: math.lm2:10901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10901) · [ivec3.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-369) · [LMX adapter: math.lm2:10901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10901)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_04590704e13869b5).

  <a id="reading-method-capi_04590704e13869b5"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec3_subadds`](../../docs/core_catalog/bindings/math.lm2#L14955)

  **Call shape [`glms_ivec3_subadds`](../../docs/core_catalog/bindings/math.lm2#L14955):**

  ```lm2
  math.linear\cglm\glms_ivec3_subadds(input_a input_s input_dest)
  ```

  **Implementation in header:** [ivec3.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-393) · [LMX adapter: math.lm2:14908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14908)

  Source: [ivec3.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-393) · [LMX adapter: math.lm2:14908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14908) · [ivec3.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-386) · [LMX adapter: math.lm2:14908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14908)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_24c6ee2bba2e17c1).

  <a id="reading-method-capi_24c6ee2bba2e17c1"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec3_subs`](../../docs/core_catalog/bindings/math.lm2#L14887)

  **Call shape [`glms_ivec3_subs`](../../docs/core_catalog/bindings/math.lm2#L14887):**

  ```lm2
  math.linear\cglm\glms_ivec3_subs(input_v input_s)
  ```

  **Implementation in header:** [ivec3.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-247) · [LMX adapter: math.lm2:14858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14858)

  Source: [ivec3.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-247) · [LMX adapter: math.lm2:14858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14858) · [ivec3.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-242) · [LMX adapter: math.lm2:14858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14858)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e7421cc0064257d7).

  <a id="reading-method-capi_e7421cc0064257d7"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L10985)

  **Call shape [`glms_ivec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L10985):**

  ```lm2
  math.linear\cglm\glms_ivec3_subsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec3.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-478) · [LMX adapter: math.lm2:10901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10901)

  Source: [ivec3.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-478) · [LMX adapter: math.lm2:10901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10901) · [ivec3.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-471) · [LMX adapter: math.lm2:10901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10901)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_16d277ba3bbc26f5).

  <a id="reading-method-capi_16d277ba3bbc26f5"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec3_subsubs`](../../docs/core_catalog/bindings/math.lm2#L14964)

  **Call shape [`glms_ivec3_subsubs`](../../docs/core_catalog/bindings/math.lm2#L14964):**

  ```lm2
  math.linear\cglm\glms_ivec3_subsubs(input_a input_s input_dest)
  ```

  **Implementation in header:** [ivec3.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-495) · [LMX adapter: math.lm2:14908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14908)

  Source: [ivec3.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-495) · [LMX adapter: math.lm2:14908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14908) · [ivec3.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-488) · [LMX adapter: math.lm2:14908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14908)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f51b3a4eb14fe1fd).

  <a id="reading-method-capi_f51b3a4eb14fe1fd"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec3_unpack`](../../docs/core_catalog/bindings/math.lm2#L14547)

  **Call shape [`glms_ivec3_unpack`](../../docs/core_catalog/bindings/math.lm2#L14547):**

  ```lm2
  math.linear\cglm\glms_ivec3_unpack(input_dst input_src input_len)
  ```

  **Implementation in header:** [ivec3.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-114) · [LMX adapter: math.lm2:14536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14536)

  Source: [ivec3.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-114) · [LMX adapter: math.lm2:14536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14536) · [ivec3.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-108) · [LMX adapter: math.lm2:14536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14536)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_375ef378f51dbb9c).

  <a id="reading-method-capi_375ef378f51dbb9c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec3_zero`](../../docs/core_catalog/bindings/math.lm2#L23807)

  **Call shape [`glms_ivec3_zero`](../../docs/core_catalog/bindings/math.lm2#L23807):**

  ```lm2
  math.linear\cglm\glms_ivec3_zero()
  ```

  **Implementation in header:** [ivec3.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-129) · [LMX adapter: math.lm2:23797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23797)

  Source: [ivec3.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-129) · [LMX adapter: math.lm2:23797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23797)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_17443aa362ded5c2).

  <a id="reading-method-capi_17443aa362ded5c2"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

<a id="family-iv4"></a>
### Four-component integer vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v`, `src` | Input vectors of 4 integer components (`ivec4`); array `clamp` modifies it in place, while `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |
| `dst`, `len` | `pack`/`unpack` converts `len` vectors between array and structure representations into `dst`; `mask` selects components for `swizzle`. |

- [`math.linear\glms_ivec4`](../../docs/core_catalog/bindings/math.lm2#L14842)

  init ivec4 using ivec3

  **Result:** destination

  **Call shape [`glms_ivec4`](../../docs/core_catalog/bindings/math.lm2#L14842):**

  ```lm2
  math.linear\cglm\glms_ivec4(input_v3 input_last)
  ```

  <a id="worked-capi_b6e7fd51febd3329"></a>
  **LMX example · `glms_ivec4`**

  Collect the inputs of `glms_ivec4` in one method description.

  ```lm2
  ReadGlmsIvec4:
      v3 :math.linear\cglm\ivec3s
      last :int
      return: math.linear\cglm\ivec4s
      run:
          return: math.linear\cglm\glms_ivec4(v3 last)
  ```

  Calling `run` yields a `ivec4s` value that another method of the same input type can receive.

  **Implementation in header:** [ivec4.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-75) · [LMX adapter: math.lm2:14833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14833)

  Source: [ivec4.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-66) · [LMX adapter: math.lm2:14833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14833) · [ivec4.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-75) · [LMX adapter: math.lm2:14833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14833)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b6e7fd51febd3329).

  <a id="reading-method-capi_b6e7fd51febd3329"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec4_`](../../docs/core_catalog/bindings/math.lm2#L23979)

  pack an array of ivec4 into an array of ivec4s

  **Call shape [`glms_ivec4_`](../../docs/core_catalog/bindings/math.lm2#L23979):**

  ```lm2
  math.linear\cglm\glms_ivec4_(input_arg1)
  ```

  <details>
  <summary>Implementation in header — source variants (32)</summary>

  - [ivec4.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-90) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec4.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-107) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec4.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-122) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec4.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-135) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec4.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-150) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec4.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-165) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec4.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-180) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec4.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-195) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec4.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-210) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec4.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-225) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec4.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-243) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec4.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-260) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec4.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-277) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec4.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-294) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec4.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-311) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec4.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-328) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec4.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-345) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec4.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-362) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec4.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-379) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec4.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-396) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec4.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-413) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec4.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-430) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec4.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-447) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec4.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-464) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec4.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-481) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec4.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-498) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec4.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-512) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec4.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-525) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec4.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-538) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec4.h:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-553) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec4.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-569) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)
  - [ivec4.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-582) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)

  </details>

  Source: [ivec4.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-81) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959) · [ivec4.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-90) · [LMX adapter: math.lm2:23959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23959)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bb5145c17ad5307d).

  <a id="reading-method-capi_bb5145c17ad5307d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec4_abs`](../../docs/core_catalog/bindings/math.lm2#L11577)

  **Call shape [`glms_ivec4_abs`](../../docs/core_catalog/bindings/math.lm2#L11577):**

  ```lm2
  math.linear\cglm\glms_ivec4_abs(input_v)
  ```

  **Implementation in header:** [ivec4.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-582) · [LMX adapter: math.lm2:11572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11572)

  Source: [ivec4.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-582) · [LMX adapter: math.lm2:11572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11572) · [ivec4.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-577) · [LMX adapter: math.lm2:11572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11572)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2c7bd45b9b324170).

  <a id="reading-method-capi_2c7bd45b9b324170"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec4_add`](../../docs/core_catalog/bindings/math.lm2#L11520)

  **Call shape [`glms_ivec4_add`](../../docs/core_catalog/bindings/math.lm2#L11520):**

  ```lm2
  math.linear\cglm\glms_ivec4_add(input_a input_b)
  ```

  **Implementation in header:** [ivec4.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-150) · [LMX adapter: math.lm2:11514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11514)

  Source: [ivec4.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-150) · [LMX adapter: math.lm2:11514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11514) · [ivec4.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-144) · [LMX adapter: math.lm2:11514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11514)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e5702213a24b1ce2).

  <a id="reading-method-capi_e5702213a24b1ce2"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L11434)

  **Call shape [`glms_ivec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L11434):**

  ```lm2
  math.linear\cglm\glms_ivec4_addadd(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec4.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-243) · [LMX adapter: math.lm2:11426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11426)

  Source: [ivec4.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-243) · [LMX adapter: math.lm2:11426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11426) · [ivec4.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-236) · [LMX adapter: math.lm2:11426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11426)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f690030ceddc690b).

  <a id="reading-method-capi_f690030ceddc690b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec4_addadds`](../../docs/core_catalog/bindings/math.lm2#L15261)

  **Call shape [`glms_ivec4_addadds`](../../docs/core_catalog/bindings/math.lm2#L15261):**

  ```lm2
  math.linear\cglm\glms_ivec4_addadds(input_a input_s input_dest)
  ```

  **Implementation in header:** [ivec4.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-260) · [LMX adapter: math.lm2:15250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15250)

  Source: [ivec4.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-260) · [LMX adapter: math.lm2:15250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15250) · [ivec4.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-253) · [LMX adapter: math.lm2:15250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15250)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2c2d5edf65dcde89).

  <a id="reading-method-capi_2c2d5edf65dcde89"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec4_adds`](../../docs/core_catalog/bindings/math.lm2#L15215)

  **Call shape [`glms_ivec4_adds`](../../docs/core_catalog/bindings/math.lm2#L15215):**

  ```lm2
  math.linear\cglm\glms_ivec4_adds(input_v input_s)
  ```

  **Implementation in header:** [ivec4.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-165) · [LMX adapter: math.lm2:15207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15207)

  Source: [ivec4.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-165) · [LMX adapter: math.lm2:15207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15207) · [ivec4.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-160) · [LMX adapter: math.lm2:15207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15207)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_716106faa6929ea5).

  <a id="reading-method-capi_716106faa6929ea5"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L11443)

  **Call shape [`glms_ivec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L11443):**

  ```lm2
  math.linear\cglm\glms_ivec4_addsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec4.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-413) · [LMX adapter: math.lm2:11426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11426)

  Source: [ivec4.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-413) · [LMX adapter: math.lm2:11426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11426) · [ivec4.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-406) · [LMX adapter: math.lm2:11426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11426)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_786bbd368522c6c5).

  <a id="reading-method-capi_786bbd368522c6c5"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec4_addsubs`](../../docs/core_catalog/bindings/math.lm2#L15270)

  **Call shape [`glms_ivec4_addsubs`](../../docs/core_catalog/bindings/math.lm2#L15270):**

  ```lm2
  math.linear\cglm\glms_ivec4_addsubs(input_a input_s input_dest)
  ```

  **Implementation in header:** [ivec4.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-430) · [LMX adapter: math.lm2:15250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15250)

  Source: [ivec4.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-430) · [LMX adapter: math.lm2:15250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15250) · [ivec4.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-423) · [LMX adapter: math.lm2:15250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15250)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_be12bedecf0a3c47).

  <a id="reading-method-capi_be12bedecf0a3c47"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L15245)

  **Call shape [`glms_ivec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L15245):**

  ```lm2
  math.linear\cglm\glms_ivec4_clamp(input_v input_minVal input_maxVal)
  ```

  **Implementation in header:** [ivec4.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-569) · [LMX adapter: math.lm2:15234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15234)

  Source: [ivec4.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-569) · [LMX adapter: math.lm2:15234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15234) · [ivec4.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-564) · [LMX adapter: math.lm2:15234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15234)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9968aeb1b59c423b).

  <a id="reading-method-capi_9968aeb1b59c423b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec4_distance`](../../docs/core_catalog/bindings/math.lm2#L11556)

  **Call shape [`glms_ivec4_distance`](../../docs/core_catalog/bindings/math.lm2#L11556):**

  ```lm2
  math.linear\cglm\glms_ivec4_distance(input_a input_b)
  ```

  **Implementation in header:** [ivec4.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-525) · [LMX adapter: math.lm2:11548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11548)

  Source: [ivec4.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-525) · [LMX adapter: math.lm2:11548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11548) · [ivec4.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-519) · [LMX adapter: math.lm2:11548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11548)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7578ed40e2e2bdb5).

  <a id="reading-method-capi_7578ed40e2e2bdb5"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L11568)

  **Call shape [`glms_ivec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L11568):**

  ```lm2
  math.linear\cglm\glms_ivec4_distance2(input_a input_b)
  ```

  **Implementation in header:** [ivec4.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-512) · [LMX adapter: math.lm2:11560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11560)

  Source: [ivec4.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-512) · [LMX adapter: math.lm2:11560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11560) · [ivec4.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-506) · [LMX adapter: math.lm2:11560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11560)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a82c8f2ca133bf75).

  <a id="reading-method-capi_a82c8f2ca133bf75"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L11451)

  **Call shape [`glms_ivec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L11451):**

  ```lm2
  math.linear\cglm\glms_ivec4_maxadd(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec4.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-345) · [LMX adapter: math.lm2:11426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11426)

  Source: [ivec4.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-345) · [LMX adapter: math.lm2:11426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11426) · [ivec4.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-338) · [LMX adapter: math.lm2:11426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11426)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9a9904c301a412de).

  <a id="reading-method-capi_9a9904c301a412de"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L11459)

  **Call shape [`glms_ivec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L11459):**

  ```lm2
  math.linear\cglm\glms_ivec4_maxsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec4.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-481) · [LMX adapter: math.lm2:11426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11426)

  Source: [ivec4.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-481) · [LMX adapter: math.lm2:11426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11426) · [ivec4.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-474) · [LMX adapter: math.lm2:11426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11426)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_badebb3422fc47e7).

  <a id="reading-method-capi_badebb3422fc47e7"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L11526)

  **Call shape [`glms_ivec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L11526):**

  ```lm2
  math.linear\cglm\glms_ivec4_maxv(input_a input_b)
  ```

  **Implementation in header:** [ivec4.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-538) · [LMX adapter: math.lm2:11514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11514)

  Source: [ivec4.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-538) · [LMX adapter: math.lm2:11514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11514) · [ivec4.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-532) · [LMX adapter: math.lm2:11514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11514)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6eed71288f0307d4).

  <a id="reading-method-capi_6eed71288f0307d4"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L11467)

  **Call shape [`glms_ivec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L11467):**

  ```lm2
  math.linear\cglm\glms_ivec4_minadd(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec4.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-362) · [LMX adapter: math.lm2:11426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11426)

  Source: [ivec4.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-362) · [LMX adapter: math.lm2:11426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11426) · [ivec4.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-355) · [LMX adapter: math.lm2:11426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11426)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3637e7448c3f0b69).

  <a id="reading-method-capi_3637e7448c3f0b69"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L11475)

  **Call shape [`glms_ivec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L11475):**

  ```lm2
  math.linear\cglm\glms_ivec4_minsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec4.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-498) · [LMX adapter: math.lm2:11426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11426)

  Source: [ivec4.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-498) · [LMX adapter: math.lm2:11426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11426) · [ivec4.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-491) · [LMX adapter: math.lm2:11426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11426)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1ca6aedbbed4095b).

  <a id="reading-method-capi_1ca6aedbbed4095b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec4_minv`](../../docs/core_catalog/bindings/math.lm2#L11532)

  **Call shape [`glms_ivec4_minv`](../../docs/core_catalog/bindings/math.lm2#L11532):**

  ```lm2
  math.linear\cglm\glms_ivec4_minv(input_a input_b)
  ```

  **Implementation in header:** [ivec4.h:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-553) · [LMX adapter: math.lm2:11514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11514)

  Source: [ivec4.h:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-553) · [LMX adapter: math.lm2:11514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11514) · [ivec4.h:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-547) · [LMX adapter: math.lm2:11514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11514)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b514b53f019ca002).

  <a id="reading-method-capi_b514b53f019ca002"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec4_mul`](../../docs/core_catalog/bindings/math.lm2#L11538)

  **Call shape [`glms_ivec4_mul`](../../docs/core_catalog/bindings/math.lm2#L11538):**

  ```lm2
  math.linear\cglm\glms_ivec4_mul(input_a input_b)
  ```

  **Implementation in header:** [ivec4.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-210) · [LMX adapter: math.lm2:11514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11514)

  Source: [ivec4.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-210) · [LMX adapter: math.lm2:11514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11514) · [ivec4.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-204) · [LMX adapter: math.lm2:11514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11514)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b8a7f2fc4ec93f09).

  <a id="reading-method-capi_b8a7f2fc4ec93f09"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L11483)

  **Call shape [`glms_ivec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L11483):**

  ```lm2
  math.linear\cglm\glms_ivec4_muladd(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec4.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-311) · [LMX adapter: math.lm2:11426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11426)

  Source: [ivec4.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-311) · [LMX adapter: math.lm2:11426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11426) · [ivec4.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-304) · [LMX adapter: math.lm2:11426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11426)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0a7f404ba499fa82).

  <a id="reading-method-capi_0a7f404ba499fa82"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L15279)

  **Call shape [`glms_ivec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L15279):**

  ```lm2
  math.linear\cglm\glms_ivec4_muladds(input_a input_s input_dest)
  ```

  **Implementation in header:** [ivec4.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-328) · [LMX adapter: math.lm2:15250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15250)

  Source: [ivec4.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-328) · [LMX adapter: math.lm2:15250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15250) · [ivec4.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-321) · [LMX adapter: math.lm2:15250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15250)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7698f12dd6b31dce).

  <a id="reading-method-capi_7698f12dd6b31dce"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L11492)

  **Call shape [`glms_ivec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L11492):**

  ```lm2
  math.linear\cglm\glms_ivec4_mulsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec4.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-447) · [LMX adapter: math.lm2:11426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11426)

  Source: [ivec4.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-447) · [LMX adapter: math.lm2:11426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11426) · [ivec4.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-440) · [LMX adapter: math.lm2:11426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11426)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7adb909e89c13471).

  <a id="reading-method-capi_7adb909e89c13471"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L15288)

  **Call shape [`glms_ivec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L15288):**

  ```lm2
  math.linear\cglm\glms_ivec4_mulsubs(input_a input_s input_dest)
  ```

  **Implementation in header:** [ivec4.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-464) · [LMX adapter: math.lm2:15250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15250)

  Source: [ivec4.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-464) · [LMX adapter: math.lm2:15250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15250) · [ivec4.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-457) · [LMX adapter: math.lm2:15250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15250)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_98948854cad31388).

  <a id="reading-method-capi_98948854cad31388"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec4_one`](../../docs/core_catalog/bindings/math.lm2#L23815)

  **Call shape [`glms_ivec4_one`](../../docs/core_catalog/bindings/math.lm2#L23815):**

  ```lm2
  math.linear\cglm\glms_ivec4_one()
  ```

  **Implementation in header:** [ivec4.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-135) · [LMX adapter: math.lm2:23810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23810)

  Source: [ivec4.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-135) · [LMX adapter: math.lm2:23810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23810)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9de8ca8d56c67faf).

  <a id="reading-method-capi_9de8ca8d56c67faf"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec4_pack`](../../docs/core_catalog/bindings/math.lm2#L15202)

  **Call shape [`glms_ivec4_pack`](../../docs/core_catalog/bindings/math.lm2#L15202):**

  ```lm2
  math.linear\cglm\glms_ivec4_pack(input_dst input_src input_len)
  ```

  **Implementation in header:** [ivec4.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-90) · [LMX adapter: math.lm2:15191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15191)

  Source: [ivec4.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-90) · [LMX adapter: math.lm2:15191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15191) · [ivec4.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-84) · [LMX adapter: math.lm2:15191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15191)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d199febb71634391).

  <a id="reading-method-capi_d199febb71634391"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec4_print`](../../docs/core_catalog/bindings/math.lm2#L15186)

  **Call shape [`glms_ivec4_print`](../../docs/core_catalog/bindings/math.lm2#L15186):**

  ```lm2
  math.linear\cglm\glms_ivec4_print(input_vec input_ostream)
  ```

  **Implementation in header:** [io.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-56) · [LMX adapter: math.lm2:15180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15180)

  Source: [io.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-56) · [LMX adapter: math.lm2:15180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15180) · [io.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-56) · [LMX adapter: math.lm2:15180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15180)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_80afe3662856579e).

  <a id="reading-method-capi_80afe3662856579e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec4_scale`](../../docs/core_catalog/bindings/math.lm2#L15222)

  **Call shape [`glms_ivec4_scale`](../../docs/core_catalog/bindings/math.lm2#L15222):**

  ```lm2
  math.linear\cglm\glms_ivec4_scale(input_v input_s)
  ```

  **Implementation in header:** [ivec4.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-225) · [LMX adapter: math.lm2:15207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15207)

  Source: [ivec4.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-225) · [LMX adapter: math.lm2:15207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15207) · [ivec4.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-220) · [LMX adapter: math.lm2:15207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15207)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_04b2526c38b12994).

  <a id="reading-method-capi_04b2526c38b12994"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec4_sub`](../../docs/core_catalog/bindings/math.lm2#L11544)

  **Call shape [`glms_ivec4_sub`](../../docs/core_catalog/bindings/math.lm2#L11544):**

  ```lm2
  math.linear\cglm\glms_ivec4_sub(input_a input_b)
  ```

  **Implementation in header:** [ivec4.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-180) · [LMX adapter: math.lm2:11514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11514)

  Source: [ivec4.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-180) · [LMX adapter: math.lm2:11514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11514) · [ivec4.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-174) · [LMX adapter: math.lm2:11514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11514)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_53c278f0f54416ae).

  <a id="reading-method-capi_53c278f0f54416ae"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L11501)

  **Call shape [`glms_ivec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L11501):**

  ```lm2
  math.linear\cglm\glms_ivec4_subadd(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec4.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-277) · [LMX adapter: math.lm2:11426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11426)

  Source: [ivec4.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-277) · [LMX adapter: math.lm2:11426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11426) · [ivec4.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-270) · [LMX adapter: math.lm2:11426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11426)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c39dd3244c8af110).

  <a id="reading-method-capi_c39dd3244c8af110"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec4_subadds`](../../docs/core_catalog/bindings/math.lm2#L15297)

  **Call shape [`glms_ivec4_subadds`](../../docs/core_catalog/bindings/math.lm2#L15297):**

  ```lm2
  math.linear\cglm\glms_ivec4_subadds(input_a input_s input_dest)
  ```

  **Implementation in header:** [ivec4.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-294) · [LMX adapter: math.lm2:15250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15250)

  Source: [ivec4.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-294) · [LMX adapter: math.lm2:15250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15250) · [ivec4.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-287) · [LMX adapter: math.lm2:15250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15250)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_70d38c807958e3d2).

  <a id="reading-method-capi_70d38c807958e3d2"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec4_subs`](../../docs/core_catalog/bindings/math.lm2#L15229)

  **Call shape [`glms_ivec4_subs`](../../docs/core_catalog/bindings/math.lm2#L15229):**

  ```lm2
  math.linear\cglm\glms_ivec4_subs(input_v input_s)
  ```

  **Implementation in header:** [ivec4.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-195) · [LMX adapter: math.lm2:15207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15207)

  Source: [ivec4.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-195) · [LMX adapter: math.lm2:15207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15207) · [ivec4.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-190) · [LMX adapter: math.lm2:15207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15207)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_12917d86a2211145).

  <a id="reading-method-capi_12917d86a2211145"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L11510)

  **Call shape [`glms_ivec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L11510):**

  ```lm2
  math.linear\cglm\glms_ivec4_subsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec4.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-379) · [LMX adapter: math.lm2:11426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11426)

  Source: [ivec4.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-379) · [LMX adapter: math.lm2:11426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11426) · [ivec4.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-372) · [LMX adapter: math.lm2:11426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11426)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_99f9b24c5df7b1e9).

  <a id="reading-method-capi_99f9b24c5df7b1e9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec4_subsubs`](../../docs/core_catalog/bindings/math.lm2#L15306)

  **Call shape [`glms_ivec4_subsubs`](../../docs/core_catalog/bindings/math.lm2#L15306):**

  ```lm2
  math.linear\cglm\glms_ivec4_subsubs(input_a input_s input_dest)
  ```

  **Implementation in header:** [ivec4.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-396) · [LMX adapter: math.lm2:15250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15250)

  Source: [ivec4.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-396) · [LMX adapter: math.lm2:15250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15250) · [ivec4.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-389) · [LMX adapter: math.lm2:15250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15250)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f22d54d2be3d6ff0).

  <a id="reading-method-capi_f22d54d2be3d6ff0"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec4_unpack`](../../docs/core_catalog/bindings/math.lm2#L14980)

  **Call shape [`glms_ivec4_unpack`](../../docs/core_catalog/bindings/math.lm2#L14980):**

  ```lm2
  math.linear\cglm\glms_ivec4_unpack(input_dst input_src input_len)
  ```

  **Implementation in header:** [ivec4.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-107) · [LMX adapter: math.lm2:14969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14969)

  Source: [ivec4.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-107) · [LMX adapter: math.lm2:14969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14969) · [ivec4.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-101) · [LMX adapter: math.lm2:14969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14969)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_be7645672f5c410c).

  <a id="reading-method-capi_be7645672f5c410c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ivec4_zero`](../../docs/core_catalog/bindings/math.lm2#L23820)

  **Call shape [`glms_ivec4_zero`](../../docs/core_catalog/bindings/math.lm2#L23820):**

  ```lm2
  math.linear\cglm\glms_ivec4_zero()
  ```

  **Implementation in header:** [ivec4.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-122) · [LMX adapter: math.lm2:23810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23810)

  Source: [ivec4.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-122) · [LMX adapter: math.lm2:23810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23810)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a1d19ee99e4ea579).

  <a id="reading-method-capi_a1d19ee99e4ea579"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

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

- [`math.linear\glms_perlin_vec2`](../../docs/core_catalog/bindings/math.lm2#L25129)

  Classic perlin noise

  **Result:** perlin noise value

  **Call shape [`glms_perlin_vec2`](../../docs/core_catalog/bindings/math.lm2#L25129):**

  ```lm2
  math.linear\cglm\glms_perlin_vec2(input_point)
  ```

  **Implementation in header:** [noise.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fnoise.h&lang=en#line-53) · [LMX adapter: math.lm2:25122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25122)

  Source: [noise.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fnoise.h&lang=en#line-45) · [LMX adapter: math.lm2:25122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25122) · [noise.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fnoise.h&lang=en#line-53) · [LMX adapter: math.lm2:25122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25122)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e7688779b84e8705).

  <a id="reading-method-capi_e7688779b84e8705"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2`](../../docs/core_catalog/bindings/math.lm2#L26971)

  init vec2 using vec2

  **Result:** destination

  **Call shape [`glms_vec2`](../../docs/core_catalog/bindings/math.lm2#L26971):**

  ```lm2
  math.linear\cglm\glms_vec2(input_v3)
  ```

  <a id="worked-capi_66f80bdb67c7950a"></a>
  **LMX example · `glms_vec2`**

  Collect the inputs of `glms_vec2` in one method description.

  ```lm2
  ReadGlmsVec2:
      v3 :math.linear\cglm\vec3s
      return: math.linear\cglm\vec2s
      run:
          return: math.linear\cglm\glms_vec2(v3)
  ```

  Calling `run` yields a `vec2s` value that another method of the same input type can receive.

  **Implementation in header:** [vec2.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-85) · [LMX adapter: math.lm2:26964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26964)

  Source: [vec2.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-77) · [LMX adapter: math.lm2:26964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26964) · [vec2.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-85) · [LMX adapter: math.lm2:26964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26964)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_66f80bdb67c7950a).

  <a id="reading-method-capi_66f80bdb67c7950a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_`](../../docs/core_catalog/bindings/math.lm2#L8800)

  fill a vector with specified value

  **Result:** dest

  **Call shape [`glms_vec2_`](../../docs/core_catalog/bindings/math.lm2#L8800):**

  ```lm2
  math.linear\cglm\glms_vec2_(input_arg1)
  ```

  <details>
  <summary>Implementation in header — source variants (63)</summary>

  - [vec2-ext.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-54) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2-ext.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-68) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2-ext.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-80) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2-ext.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-91) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2-ext.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-103) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2-ext.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-115) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2-ext.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-126) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2-ext.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-149) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2-ext.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-161) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2-ext.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-187) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2-ext.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-201) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2-ext.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-215) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2-ext.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-229) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2-ext.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-244) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2-ext.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-260) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2-ext.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-276) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2-ext.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-290) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2-ext.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-305) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2-ext.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-319) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2-ext.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-332) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-100) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-117) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-132) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-145) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-161) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-177) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-194) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-207) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-220) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-235) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-250) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-265) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-280) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-295) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-310) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-325) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-340) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-357) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-373) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-389) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-405) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-421) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-437) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-453) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-469) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-485) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-501) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-517) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-533) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-546) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-559) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-573) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-588) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-603) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-616) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2.h:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-629) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2.h:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-644) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-660) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2.h:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-677) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2.h:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-692) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-706) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2.h:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-721) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)
  - [vec2.h:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-743) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)

  </details>

  Source: [vec2-ext.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-46) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792) · [vec2-ext.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-54) · [LMX adapter: math.lm2:8792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8792)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b9ad6f4297e968b4).

  <a id="reading-method-capi_b9ad6f4297e968b4"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_abs`](../../docs/core_catalog/bindings/math.lm2#L25138)

  **Call shape [`glms_vec2_abs`](../../docs/core_catalog/bindings/math.lm2#L25138):**

  ```lm2
  math.linear\cglm\glms_vec2_abs(input_v)
  ```

  **Implementation in header:** [vec2-ext.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-201) · [LMX adapter: math.lm2:25133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25133)

  Source: [vec2-ext.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-201) · [LMX adapter: math.lm2:25133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25133) · [vec2-ext.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-196) · [LMX adapter: math.lm2:25133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25133)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9bf7b55cc4bf30d9).

  <a id="reading-method-capi_9bf7b55cc4bf30d9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_add`](../../docs/core_catalog/bindings/math.lm2#L25015)

  **Call shape [`glms_vec2_add`](../../docs/core_catalog/bindings/math.lm2#L25015):**

  ```lm2
  math.linear\cglm\glms_vec2_add(input_a input_b)
  ```

  **Implementation in header:** [vec2.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-220) · [LMX adapter: math.lm2:25009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25009)

  Source: [vec2.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-220) · [LMX adapter: math.lm2:25009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25009) · [vec2.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-214) · [LMX adapter: math.lm2:25009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25009)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c63262bdfbd2df91).

  <a id="reading-method-capi_c63262bdfbd2df91"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L24898)

  **Call shape [`glms_vec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L24898):**

  ```lm2
  math.linear\cglm\glms_vec2_addadd(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec2.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-357) · [LMX adapter: math.lm2:24890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24890)

  Source: [vec2.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-357) · [LMX adapter: math.lm2:24890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24890) · [vec2.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-351) · [LMX adapter: math.lm2:24890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24890)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_29a3ca306e53fa43).

  <a id="reading-method-capi_29a3ca306e53fa43"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_adds`](../../docs/core_catalog/bindings/math.lm2#L19828)

  **Call shape [`glms_vec2_adds`](../../docs/core_catalog/bindings/math.lm2#L19828):**

  ```lm2
  math.linear\cglm\glms_vec2_adds(input_a input_s)
  ```

  **Implementation in header:** [vec2.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-235) · [LMX adapter: math.lm2:19820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19820)

  Source: [vec2.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-235) · [LMX adapter: math.lm2:19820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19820) · [vec2.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-229) · [LMX adapter: math.lm2:19820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19820)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b8e07de14a0ca3a6).

  <a id="reading-method-capi_b8e07de14a0ca3a6"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L24906)

  **Call shape [`glms_vec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L24906):**

  ```lm2
  math.linear\cglm\glms_vec2_addsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec2.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-469) · [LMX adapter: math.lm2:24890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24890)

  Source: [vec2.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-469) · [LMX adapter: math.lm2:24890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24890) · [vec2.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-463) · [LMX adapter: math.lm2:24890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24890)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2853a040e2749551).

  <a id="reading-method-capi_2853a040e2749551"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_center`](../../docs/core_catalog/bindings/math.lm2#L25021)

  **Call shape [`glms_vec2_center`](../../docs/core_catalog/bindings/math.lm2#L25021):**

  ```lm2
  math.linear\cglm\glms_vec2_center(input_a input_b)
  ```

  **Implementation in header:** [vec2.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-588) · [LMX adapter: math.lm2:25009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25009)

  Source: [vec2.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-588) · [LMX adapter: math.lm2:25009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25009) · [vec2.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-582) · [LMX adapter: math.lm2:25009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25009)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_451211045032c1ad).

  <a id="reading-method-capi_451211045032c1ad"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L19930)

  **Call shape [`glms_vec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L19930):**

  ```lm2
  math.linear\cglm\glms_vec2_clamp(input_v input_minVal input_maxVal)
  ```

  **Implementation in header:** [vec2.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-660) · [LMX adapter: math.lm2:19919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19919)

  Source: [vec2.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-660) · [LMX adapter: math.lm2:19919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19919) · [vec2.h:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-655) · [LMX adapter: math.lm2:19919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19919)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e7262b6b427ae35a).

  <a id="reading-method-capi_e7262b6b427ae35a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_complex_conjugate`](../../docs/core_catalog/bindings/math.lm2#L25005)

  **Call shape [`glms_vec2_complex_conjugate`](../../docs/core_catalog/bindings/math.lm2#L25005):**

  ```lm2
  math.linear\cglm\glms_vec2_complex_conjugate(input_a input_dest)
  ```

  **Implementation in header:** [vec2-ext.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-332) · [LMX adapter: math.lm2:24996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24996)

  Source: [vec2-ext.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-332) · [LMX adapter: math.lm2:24996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24996) · [vec2-ext.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-327) · [LMX adapter: math.lm2:24996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24996)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_446a4b0a596caadd).

  <a id="reading-method-capi_446a4b0a596caadd"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_complex_div`](../../docs/core_catalog/bindings/math.lm2#L24917)

  **Call shape [`glms_vec2_complex_div`](../../docs/core_catalog/bindings/math.lm2#L24917):**

  ```lm2
  math.linear\cglm\glms_vec2_complex_div(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec2-ext.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-319) · [LMX adapter: math.lm2:24890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24890)

  Source: [vec2-ext.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-319) · [LMX adapter: math.lm2:24890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24890) · [vec2-ext.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-313) · [LMX adapter: math.lm2:24890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24890)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8b0cc0768307d6b9).

  <a id="reading-method-capi_8b0cc0768307d6b9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_complex_mul`](../../docs/core_catalog/bindings/math.lm2#L24928)

  **Call shape [`glms_vec2_complex_mul`](../../docs/core_catalog/bindings/math.lm2#L24928):**

  ```lm2
  math.linear\cglm\glms_vec2_complex_mul(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec2-ext.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-305) · [LMX adapter: math.lm2:24890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24890)

  Source: [vec2-ext.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-305) · [LMX adapter: math.lm2:24890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24890) · [vec2-ext.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-299) · [LMX adapter: math.lm2:24890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24890)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2da922a1aed3167f).

  <a id="reading-method-capi_2da922a1aed3167f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_cross`](../../docs/core_catalog/bindings/math.lm2#L25083)

  **Call shape [`glms_vec2_cross`](../../docs/core_catalog/bindings/math.lm2#L25083):**

  ```lm2
  math.linear\cglm\glms_vec2_cross(input_a input_b)
  ```

  **Implementation in header:** [vec2.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-177) · [LMX adapter: math.lm2:25075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25075)

  Source: [vec2.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-177) · [LMX adapter: math.lm2:25075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25075) · [vec2.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-170) · [LMX adapter: math.lm2:25075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25075)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7a389e2953773a8c).

  <a id="reading-method-capi_7a389e2953773a8c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_distance`](../../docs/core_catalog/bindings/math.lm2#L25091)

  **Call shape [`glms_vec2_distance`](../../docs/core_catalog/bindings/math.lm2#L25091):**

  ```lm2
  math.linear\cglm\glms_vec2_distance(input_a input_b)
  ```

  **Implementation in header:** [vec2.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-603) · [LMX adapter: math.lm2:25075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25075)

  Source: [vec2.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-603) · [LMX adapter: math.lm2:25075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25075) · [vec2.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-597) · [LMX adapter: math.lm2:25075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25075)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_240adb1a3f987b6f).

  <a id="reading-method-capi_240adb1a3f987b6f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L25099)

  **Call shape [`glms_vec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L25099):**

  ```lm2
  math.linear\cglm\glms_vec2_distance2(input_a input_b)
  ```

  **Implementation in header:** [vec2.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-616) · [LMX adapter: math.lm2:25075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25075)

  Source: [vec2.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-616) · [LMX adapter: math.lm2:25075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25075) · [vec2.h:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-610) · [LMX adapter: math.lm2:25075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25075)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e35a79950647b5dd).

  <a id="reading-method-capi_e35a79950647b5dd"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_div`](../../docs/core_catalog/bindings/math.lm2#L25027)

  **Call shape [`glms_vec2_div`](../../docs/core_catalog/bindings/math.lm2#L25027):**

  ```lm2
  math.linear\cglm\glms_vec2_div(input_a input_b)
  ```

  **Implementation in header:** [vec2.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-325) · [LMX adapter: math.lm2:25009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25009)

  Source: [vec2.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-325) · [LMX adapter: math.lm2:25009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25009) · [vec2.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-319) · [LMX adapter: math.lm2:25009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25009)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a8c4a8ee6c5dacd4).

  <a id="reading-method-capi_a8c4a8ee6c5dacd4"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_divs`](../../docs/core_catalog/bindings/math.lm2#L19835)

  **Call shape [`glms_vec2_divs`](../../docs/core_catalog/bindings/math.lm2#L19835):**

  ```lm2
  math.linear\cglm\glms_vec2_divs(input_a input_s)
  ```

  **Implementation in header:** [vec2.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-340) · [LMX adapter: math.lm2:19820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19820)

  Source: [vec2.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-340) · [LMX adapter: math.lm2:19820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19820) · [vec2.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-334) · [LMX adapter: math.lm2:19820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19820)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_15916f463889a6ac).

  <a id="reading-method-capi_15916f463889a6ac"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_dot`](../../docs/core_catalog/bindings/math.lm2#L25107)

  **Call shape [`glms_vec2_dot`](../../docs/core_catalog/bindings/math.lm2#L25107):**

  ```lm2
  math.linear\cglm\glms_vec2_dot(input_a input_b)
  ```

  **Implementation in header:** [vec2.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-161) · [LMX adapter: math.lm2:25075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25075)

  Source: [vec2.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-161) · [LMX adapter: math.lm2:25075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25075) · [vec2.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-154) · [LMX adapter: math.lm2:25075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25075)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2e98ac174b5f65d8).

  <a id="reading-method-capi_2e98ac174b5f65d8"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_eq`](../../docs/core_catalog/bindings/math.lm2#L19879)

  **Call shape [`glms_vec2_eq`](../../docs/core_catalog/bindings/math.lm2#L19879):**

  ```lm2
  math.linear\cglm\glms_vec2_eq(input_v input_val)
  ```

  **Implementation in header:** [vec2-ext.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-68) · [LMX adapter: math.lm2:19871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19871)

  Source: [vec2-ext.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-68) · [LMX adapter: math.lm2:19871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19871) · [vec2-ext.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-63) · [LMX adapter: math.lm2:19871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19871)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dbd4f2cf5c5395e3).

  <a id="reading-method-capi_dbd4f2cf5c5395e3"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_eq_all`](../../docs/core_catalog/bindings/math.lm2#L25179)

  **Call shape [`glms_vec2_eq_all`](../../docs/core_catalog/bindings/math.lm2#L25179):**

  ```lm2
  math.linear\cglm\glms_vec2_eq_all(input_v)
  ```

  **Implementation in header:** [vec2-ext.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-91) · [LMX adapter: math.lm2:25173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25173)

  Source: [vec2-ext.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-91) · [LMX adapter: math.lm2:25173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25173) · [vec2-ext.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-87) · [LMX adapter: math.lm2:25173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25173)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_844a65f983593474).

  <a id="reading-method-capi_844a65f983593474"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L19887)

  **Call shape [`glms_vec2_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L19887):**

  ```lm2
  math.linear\cglm\glms_vec2_eq_eps(input_v input_val)
  ```

  **Implementation in header:** [vec2-ext.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-80) · [LMX adapter: math.lm2:19871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19871)

  Source: [vec2-ext.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-80) · [LMX adapter: math.lm2:19871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19871) · [vec2-ext.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-75) · [LMX adapter: math.lm2:19871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19871)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0f8df5c981747252).

  <a id="reading-method-capi_0f8df5c981747252"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L25063)

  **Call shape [`glms_vec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L25063):**

  ```lm2
  math.linear\cglm\glms_vec2_eqv(input_a input_b)
  ```

  **Implementation in header:** [vec2-ext.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-103) · [LMX adapter: math.lm2:25055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25055)

  Source: [vec2-ext.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-103) · [LMX adapter: math.lm2:25055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25055) · [vec2-ext.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-98) · [LMX adapter: math.lm2:25055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25055)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e4be5fd895d588db).

  <a id="reading-method-capi_e4be5fd895d588db"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L25071)

  **Call shape [`glms_vec2_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L25071):**

  ```lm2
  math.linear\cglm\glms_vec2_eqv_eps(input_a input_b)
  ```

  **Implementation in header:** [vec2-ext.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-115) · [LMX adapter: math.lm2:25055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25055)

  Source: [vec2-ext.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-115) · [LMX adapter: math.lm2:25055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25055) · [vec2-ext.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-110) · [LMX adapter: math.lm2:25055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25055)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8998b675f55f7c13).

  <a id="reading-method-capi_8998b675f55f7c13"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_fill`](../../docs/core_catalog/bindings/math.lm2#L9734)

  **Call shape [`glms_vec2_fill`](../../docs/core_catalog/bindings/math.lm2#L9734):**

  ```lm2
  math.linear\cglm\glms_vec2_fill(input_val)
  ```

  **Implementation in header:** [vec2-ext.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-54) · [LMX adapter: math.lm2:9729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9729)

  Source: [vec2-ext.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-54) · [LMX adapter: math.lm2:9729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9729) · [vec2-ext.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-49) · [LMX adapter: math.lm2:9729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9729)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b0aed6727f075498).

  <a id="reading-method-capi_b0aed6727f075498"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_floor`](../../docs/core_catalog/bindings/math.lm2#L25144)

  **Call shape [`glms_vec2_floor`](../../docs/core_catalog/bindings/math.lm2#L25144):**

  ```lm2
  math.linear\cglm\glms_vec2_floor(input_v)
  ```

  **Implementation in header:** [vec2-ext.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-229) · [LMX adapter: math.lm2:25133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25133)

  Source: [vec2-ext.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-229) · [LMX adapter: math.lm2:25133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25133) · [vec2-ext.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-224) · [LMX adapter: math.lm2:25133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25133)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_970663e5033b7e5d).

  <a id="reading-method-capi_970663e5033b7e5d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_fract`](../../docs/core_catalog/bindings/math.lm2#L25149)

  **Call shape [`glms_vec2_fract`](../../docs/core_catalog/bindings/math.lm2#L25149):**

  ```lm2
  math.linear\cglm\glms_vec2_fract(input_v)
  ```

  **Implementation in header:** [vec2-ext.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-215) · [LMX adapter: math.lm2:25133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25133)

  Source: [vec2-ext.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-215) · [LMX adapter: math.lm2:25133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25133) · [vec2-ext.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-210) · [LMX adapter: math.lm2:25133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25133)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_65452a45c072f512).

  <a id="reading-method-capi_65452a45c072f512"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_isinf`](../../docs/core_catalog/bindings/math.lm2#L25184)

  **Call shape [`glms_vec2_isinf`](../../docs/core_catalog/bindings/math.lm2#L25184):**

  ```lm2
  math.linear\cglm\glms_vec2_isinf(input_v)
  ```

  **Implementation in header:** [vec2-ext.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-161) · [LMX adapter: math.lm2:25173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25173)

  Source: [vec2-ext.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-161) · [LMX adapter: math.lm2:25173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25173) · [vec2-ext.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-157) · [LMX adapter: math.lm2:25173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25173)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dcaa5e3aaceaef76).

  <a id="reading-method-capi_dcaa5e3aaceaef76"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_isnan`](../../docs/core_catalog/bindings/math.lm2#L25189)

  **Call shape [`glms_vec2_isnan`](../../docs/core_catalog/bindings/math.lm2#L25189):**

  ```lm2
  math.linear\cglm\glms_vec2_isnan(input_v)
  ```

  **Implementation in header:** [vec2-ext.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-149) · [LMX adapter: math.lm2:25173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25173)

  Source: [vec2-ext.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-149) · [LMX adapter: math.lm2:25173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25173) · [vec2-ext.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-145) · [LMX adapter: math.lm2:25173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25173)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d6664421e77b8d10).

  <a id="reading-method-capi_d6664421e77b8d10"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_isvalid`](../../docs/core_catalog/bindings/math.lm2#L25195)

  check if all items are valid number you should only use this in DEBUG mode or very critical asserts

  **Call shape [`glms_vec2_isvalid`](../../docs/core_catalog/bindings/math.lm2#L25195):**

  ```lm2
  math.linear\cglm\glms_vec2_isvalid(input_v)
  ```

  **Implementation in header:** [vec2-ext.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-173) · [LMX adapter: math.lm2:25173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25173)

  Source: [vec2-ext.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-165) · [LMX adapter: math.lm2:25173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25173) · [vec2-ext.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-173) · [LMX adapter: math.lm2:25173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25173)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2f298bb0f68aa142).

  <a id="reading-method-capi_2f298bb0f68aa142"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_lerp`](../../docs/core_catalog/bindings/math.lm2#L19984)

  **Call shape [`glms_vec2_lerp`](../../docs/core_catalog/bindings/math.lm2#L19984):**

  ```lm2
  math.linear\cglm\glms_vec2_lerp(input_from input_to input_t)
  ```

  **Implementation in header:** [vec2.h:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-677) · [LMX adapter: math.lm2:19976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19976)

  Source: [vec2.h:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-677) · [LMX adapter: math.lm2:19976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19976) · [vec2.h:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-670) · [LMX adapter: math.lm2:19976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19976)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5f68f9bfab7dc3f3).

  <a id="reading-method-capi_5f68f9bfab7dc3f3"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_make`](../../docs/core_catalog/bindings/math.lm2#L8757)

  **Call shape [`glms_vec2_make`](../../docs/core_catalog/bindings/math.lm2#L8757):**

  ```lm2
  math.linear\cglm\glms_vec2_make(input_src)
  ```

  **Implementation in header:** [vec2.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-706) · [LMX adapter: math.lm2:8751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8751)

  Source: [vec2.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-706) · [LMX adapter: math.lm2:8751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8751) · [vec2.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-701) · [LMX adapter: math.lm2:8751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8751)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6d3d3f18eb7d7962).

  <a id="reading-method-capi_6d3d3f18eb7d7962"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_max`](../../docs/core_catalog/bindings/math.lm2#L25204)

  **Call shape [`glms_vec2_max`](../../docs/core_catalog/bindings/math.lm2#L25204):**

  ```lm2
  math.linear\cglm\glms_vec2_max(input_v)
  ```

  **Implementation in header:** [vec2-ext.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-126) · [LMX adapter: math.lm2:25199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25199)

  Source: [vec2-ext.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-126) · [LMX adapter: math.lm2:25199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25199) · [vec2-ext.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-122) · [LMX adapter: math.lm2:25199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25199)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_02f65dd15da76318).

  <a id="reading-method-capi_02f65dd15da76318"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L24936)

  **Call shape [`glms_vec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L24936):**

  ```lm2
  math.linear\cglm\glms_vec2_maxadd(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec2.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-421) · [LMX adapter: math.lm2:24890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24890)

  Source: [vec2.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-421) · [LMX adapter: math.lm2:24890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24890) · [vec2.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-415) · [LMX adapter: math.lm2:24890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24890)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_96c19d69469293d3).

  <a id="reading-method-capi_96c19d69469293d3"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L24944)

  **Call shape [`glms_vec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L24944):**

  ```lm2
  math.linear\cglm\glms_vec2_maxsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec2.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-517) · [LMX adapter: math.lm2:24890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24890)

  Source: [vec2.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-517) · [LMX adapter: math.lm2:24890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24890) · [vec2.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-511) · [LMX adapter: math.lm2:24890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24890)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2c00c4a50addf0df).

  <a id="reading-method-capi_2c00c4a50addf0df"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L25033)

  **Call shape [`glms_vec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L25033):**

  ```lm2
  math.linear\cglm\glms_vec2_maxv(input_a input_b)
  ```

  **Implementation in header:** [vec2.h:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-629) · [LMX adapter: math.lm2:25009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25009)

  Source: [vec2.h:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-629) · [LMX adapter: math.lm2:25009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25009) · [vec2.h:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-623) · [LMX adapter: math.lm2:25009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25009)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dd2e188c3e1da98d).

  <a id="reading-method-capi_dd2e188c3e1da98d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_min`](../../docs/core_catalog/bindings/math.lm2#L25210)

  min value of vector

  **Call shape [`glms_vec2_min`](../../docs/core_catalog/bindings/math.lm2#L25210):**

  ```lm2
  math.linear\cglm\glms_vec2_min(input_v)
  ```

  **Implementation in header:** [vec2-ext.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-137) · [LMX adapter: math.lm2:25199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25199)

  Source: [vec2-ext.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-130) · [LMX adapter: math.lm2:25199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25199) · [vec2-ext.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-137) · [LMX adapter: math.lm2:25199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25199)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1867a13ee3c830ec).

  <a id="reading-method-capi_1867a13ee3c830ec"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L24952)

  **Call shape [`glms_vec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L24952):**

  ```lm2
  math.linear\cglm\glms_vec2_minadd(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec2.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-437) · [LMX adapter: math.lm2:24890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24890)

  Source: [vec2.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-437) · [LMX adapter: math.lm2:24890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24890) · [vec2.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-431) · [LMX adapter: math.lm2:24890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24890)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c09e6bb505ad1b81).

  <a id="reading-method-capi_c09e6bb505ad1b81"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L24960)

  **Call shape [`glms_vec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L24960):**

  ```lm2
  math.linear\cglm\glms_vec2_minsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec2.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-533) · [LMX adapter: math.lm2:24890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24890)

  Source: [vec2.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-533) · [LMX adapter: math.lm2:24890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24890) · [vec2.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-527) · [LMX adapter: math.lm2:24890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24890)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_379835b20a6816f4).

  <a id="reading-method-capi_379835b20a6816f4"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_minv`](../../docs/core_catalog/bindings/math.lm2#L25039)

  **Call shape [`glms_vec2_minv`](../../docs/core_catalog/bindings/math.lm2#L25039):**

  ```lm2
  math.linear\cglm\glms_vec2_minv(input_a input_b)
  ```

  **Implementation in header:** [vec2.h:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-644) · [LMX adapter: math.lm2:25009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25009)

  Source: [vec2.h:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-644) · [LMX adapter: math.lm2:25009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25009) · [vec2.h:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-638) · [LMX adapter: math.lm2:25009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25009)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4c04734d61a2e5ab).

  <a id="reading-method-capi_4c04734d61a2e5ab"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_mods`](../../docs/core_catalog/bindings/math.lm2#L19899)

  **Call shape [`glms_vec2_mods`](../../docs/core_catalog/bindings/math.lm2#L19899):**

  ```lm2
  math.linear\cglm\glms_vec2_mods(input_v input_s)
  ```

  **Implementation in header:** [vec2-ext.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-244) · [LMX adapter: math.lm2:19891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19891)

  Source: [vec2-ext.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-244) · [LMX adapter: math.lm2:19891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19891) · [vec2-ext.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-239) · [LMX adapter: math.lm2:19891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19891)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d6085eb278378135).

  <a id="reading-method-capi_d6085eb278378135"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_mul`](../../docs/core_catalog/bindings/math.lm2#L25045)

  **Call shape [`glms_vec2_mul`](../../docs/core_catalog/bindings/math.lm2#L25045):**

  ```lm2
  math.linear\cglm\glms_vec2_mul(input_a input_b)
  ```

  **Implementation in header:** [vec2.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-280) · [LMX adapter: math.lm2:25009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25009)

  Source: [vec2.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-280) · [LMX adapter: math.lm2:25009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25009) · [vec2.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-274) · [LMX adapter: math.lm2:25009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25009)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9b2e5e684a940b83).

  <a id="reading-method-capi_9b2e5e684a940b83"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L24968)

  **Call shape [`glms_vec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L24968):**

  ```lm2
  math.linear\cglm\glms_vec2_muladd(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec2.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-389) · [LMX adapter: math.lm2:24890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24890)

  Source: [vec2.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-389) · [LMX adapter: math.lm2:24890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24890) · [vec2.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-383) · [LMX adapter: math.lm2:24890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24890)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2a9e871aa1eb0468).

  <a id="reading-method-capi_2a9e871aa1eb0468"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L19946)

  **Call shape [`glms_vec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L19946):**

  ```lm2
  math.linear\cglm\glms_vec2_muladds(input_a input_s input_dest)
  ```

  **Implementation in header:** [vec2.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-405) · [LMX adapter: math.lm2:19935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19935)

  Source: [vec2.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-405) · [LMX adapter: math.lm2:19935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19935) · [vec2.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-399) · [LMX adapter: math.lm2:19935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19935)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a2cf06b9cdde0a3e).

  <a id="reading-method-capi_a2cf06b9cdde0a3e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L24976)

  **Call shape [`glms_vec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L24976):**

  ```lm2
  math.linear\cglm\glms_vec2_mulsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec2.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-485) · [LMX adapter: math.lm2:24890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24890)

  Source: [vec2.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-485) · [LMX adapter: math.lm2:24890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24890) · [vec2.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-479) · [LMX adapter: math.lm2:24890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24890)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0ebe9c94a3203416).

  <a id="reading-method-capi_0ebe9c94a3203416"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L19955)

  **Call shape [`glms_vec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L19955):**

  ```lm2
  math.linear\cglm\glms_vec2_mulsubs(input_a input_s input_dest)
  ```

  **Implementation in header:** [vec2.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-501) · [LMX adapter: math.lm2:19935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19935)

  Source: [vec2.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-501) · [LMX adapter: math.lm2:19935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19935) · [vec2.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-495) · [LMX adapter: math.lm2:19935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19935)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fb2718ce7d4af2bc).

  <a id="reading-method-capi_fb2718ce7d4af2bc"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_negate`](../../docs/core_catalog/bindings/math.lm2#L25154)

  **Call shape [`glms_vec2_negate`](../../docs/core_catalog/bindings/math.lm2#L25154):**

  ```lm2
  math.linear\cglm\glms_vec2_negate(input_v)
  ```

  **Implementation in header:** [vec2.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-546) · [LMX adapter: math.lm2:25133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25133)

  Source: [vec2.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-546) · [LMX adapter: math.lm2:25133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25133) · [vec2.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-541) · [LMX adapter: math.lm2:25133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25133)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7579391013c6b047).

  <a id="reading-method-capi_7579391013c6b047"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L25215)

  **Call shape [`glms_vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L25215):**

  ```lm2
  math.linear\cglm\glms_vec2_norm(input_v)
  ```

  **Implementation in header:** [vec2.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-207) · [LMX adapter: math.lm2:25199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25199)

  Source: [vec2.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-207) · [LMX adapter: math.lm2:25199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25199) · [vec2.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-201) · [LMX adapter: math.lm2:25199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25199)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_43d031813649a84e).

  <a id="reading-method-capi_43d031813649a84e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_norm2`](../../docs/core_catalog/bindings/math.lm2#L25221)

  **Call shape [`glms_vec2_norm2`](../../docs/core_catalog/bindings/math.lm2#L25221):**

  ```lm2
  math.linear\cglm\glms_vec2_norm2(input_v)
  ```

  **Implementation in header:** [vec2.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-194) · [LMX adapter: math.lm2:25199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25199)

  Source: [vec2.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-194) · [LMX adapter: math.lm2:25199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25199) · [vec2.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-188) · [LMX adapter: math.lm2:25199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25199)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5ddda5006cd3f2be).

  <a id="reading-method-capi_5ddda5006cd3f2be"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_normalize`](../../docs/core_catalog/bindings/math.lm2#L25159)

  **Call shape [`glms_vec2_normalize`](../../docs/core_catalog/bindings/math.lm2#L25159):**

  ```lm2
  math.linear\cglm\glms_vec2_normalize(input_v)
  ```

  **Implementation in header:** [vec2.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-559) · [LMX adapter: math.lm2:25133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25133)

  Source: [vec2.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-559) · [LMX adapter: math.lm2:25133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25133) · [vec2.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-554) · [LMX adapter: math.lm2:25133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25133)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d0738e2cd1deaeed).

  <a id="reading-method-capi_d0738e2cd1deaeed"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_one`](../../docs/core_catalog/bindings/math.lm2#L23915)

  **Call shape [`glms_vec2_one`](../../docs/core_catalog/bindings/math.lm2#L23915):**

  ```lm2
  math.linear\cglm\glms_vec2_one()
  ```

  **Implementation in header:** [vec2.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-145) · [LMX adapter: math.lm2:23910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23910)

  Source: [vec2.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-145) · [LMX adapter: math.lm2:23910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23910)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0b0143f4f2bbd4b6).

  <a id="reading-method-capi_0b0143f4f2bbd4b6"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_pack`](../../docs/core_catalog/bindings/math.lm2#L19815)

  **Call shape [`glms_vec2_pack`](../../docs/core_catalog/bindings/math.lm2#L19815):**

  ```lm2
  math.linear\cglm\glms_vec2_pack(input_dst input_src input_len)
  ```

  **Implementation in header:** [vec2.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-100) · [LMX adapter: math.lm2:19804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19804)

  Source: [vec2.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-100) · [LMX adapter: math.lm2:19804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19804) · [vec2.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-94) · [LMX adapter: math.lm2:19804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19804)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_af6f4bf1c2fa4fd7).

  <a id="reading-method-capi_af6f4bf1c2fa4fd7"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_print`](../../docs/core_catalog/bindings/math.lm2#L19799)

  **Call shape [`glms_vec2_print`](../../docs/core_catalog/bindings/math.lm2#L19799):**

  ```lm2
  math.linear\cglm\glms_vec2_print(input_vec input_ostream)
  ```

  **Implementation in header:** [io.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-77) · [LMX adapter: math.lm2:19793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19793)

  Source: [io.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-77) · [LMX adapter: math.lm2:19793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19793) · [io.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-77) · [LMX adapter: math.lm2:19793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19793)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bce2e49332aeb36b).

  <a id="reading-method-capi_bce2e49332aeb36b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_reflect`](../../docs/core_catalog/bindings/math.lm2#L25249)

  **Call shape [`glms_vec2_reflect`](../../docs/core_catalog/bindings/math.lm2#L25249):**

  ```lm2
  math.linear\cglm\glms_vec2_reflect(input_v input_n)
  ```

  **Implementation in header:** [vec2.h:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-721) · [LMX adapter: math.lm2:25243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25243)

  Source: [vec2.h:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-721) · [LMX adapter: math.lm2:25243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25243) · [vec2.h:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-721) · [LMX adapter: math.lm2:25243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25243)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_150ee855018e3350).

  <a id="reading-method-capi_150ee855018e3350"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_refract`](../../docs/core_catalog/bindings/math.lm2#L20003)

  **Call shape [`glms_vec2_refract`](../../docs/core_catalog/bindings/math.lm2#L20003):**

  ```lm2
  math.linear\cglm\glms_vec2_refract(input_v input_n input_eta input_dest)
  ```

  **Implementation in header:** [vec2.h:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-743) · [LMX adapter: math.lm2:19989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19989)

  Source: [vec2.h:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-743) · [LMX adapter: math.lm2:19989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19989) · [vec2.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-737) · [LMX adapter: math.lm2:19989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19989)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6bc7bfbeff5edf80).

  <a id="reading-method-capi_6bc7bfbeff5edf80"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_rotate`](../../docs/core_catalog/bindings/math.lm2#L19867)

  **Call shape [`glms_vec2_rotate`](../../docs/core_catalog/bindings/math.lm2#L19867):**

  ```lm2
  math.linear\cglm\glms_vec2_rotate(input_v input_angle)
  ```

  **Implementation in header:** [vec2.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-573) · [LMX adapter: math.lm2:19859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19859)

  Source: [vec2.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-573) · [LMX adapter: math.lm2:19859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19859) · [vec2.h:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-568) · [LMX adapter: math.lm2:19859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19859)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_52b82817fa5f76cc).

  <a id="reading-method-capi_52b82817fa5f76cc"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L19906)

  **Call shape [`glms_vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L19906):**

  ```lm2
  math.linear\cglm\glms_vec2_scale(input_v input_s)
  ```

  **Implementation in header:** [vec2.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-295) · [LMX adapter: math.lm2:19891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19891)

  Source: [vec2.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-295) · [LMX adapter: math.lm2:19891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19891) · [vec2.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-290) · [LMX adapter: math.lm2:19891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19891)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bc9ecc484b4667f8).

  <a id="reading-method-capi_bc9ecc484b4667f8"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_scale_as`](../../docs/core_catalog/bindings/math.lm2#L19914)

  **Call shape [`glms_vec2_scale_as`](../../docs/core_catalog/bindings/math.lm2#L19914):**

  ```lm2
  math.linear\cglm\glms_vec2_scale_as(input_v input_s)
  ```

  **Implementation in header:** [vec2.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-310) · [LMX adapter: math.lm2:19891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19891)

  Source: [vec2.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-310) · [LMX adapter: math.lm2:19891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19891) · [vec2.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-305) · [LMX adapter: math.lm2:19891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19891)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c824c0b0a84a2f1e).

  <a id="reading-method-capi_c824c0b0a84a2f1e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_sign`](../../docs/core_catalog/bindings/math.lm2#L25164)

  **Call shape [`glms_vec2_sign`](../../docs/core_catalog/bindings/math.lm2#L25164):**

  ```lm2
  math.linear\cglm\glms_vec2_sign(input_v)
  ```

  **Implementation in header:** [vec2-ext.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-187) · [LMX adapter: math.lm2:25133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25133)

  Source: [vec2-ext.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-187) · [LMX adapter: math.lm2:25133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25133) · [vec2-ext.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-182) · [LMX adapter: math.lm2:25133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25133)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9aa3cd0b583f7371).

  <a id="reading-method-capi_9aa3cd0b583f7371"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_sqrt`](../../docs/core_catalog/bindings/math.lm2#L25169)

  **Call shape [`glms_vec2_sqrt`](../../docs/core_catalog/bindings/math.lm2#L25169):**

  ```lm2
  math.linear\cglm\glms_vec2_sqrt(input_v)
  ```

  **Implementation in header:** [vec2-ext.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-290) · [LMX adapter: math.lm2:25133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25133)

  Source: [vec2-ext.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-290) · [LMX adapter: math.lm2:25133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25133) · [vec2-ext.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-285) · [LMX adapter: math.lm2:25133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25133)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c307186d531311fc).

  <a id="reading-method-capi_c307186d531311fc"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_step`](../../docs/core_catalog/bindings/math.lm2#L25118)

  **Call shape [`glms_vec2_step`](../../docs/core_catalog/bindings/math.lm2#L25118):**

  ```lm2
  math.linear\cglm\glms_vec2_step(input_edge input_x)
  ```

  **Implementation in header:** [vec2.h:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-692) · [LMX adapter: math.lm2:25111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25111)

  Source: [vec2.h:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-692) · [LMX adapter: math.lm2:25111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25111) · [vec2.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-686) · [LMX adapter: math.lm2:25111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25111)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_12317491c1846fe6).

  <a id="reading-method-capi_12317491c1846fe6"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_stepr`](../../docs/core_catalog/bindings/math.lm2#L19855)

  **Call shape [`glms_vec2_stepr`](../../docs/core_catalog/bindings/math.lm2#L19855):**

  ```lm2
  math.linear\cglm\glms_vec2_stepr(input_edge input_x)
  ```

  **Implementation in header:** [vec2-ext.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-276) · [LMX adapter: math.lm2:19846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19846)

  Source: [vec2-ext.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-276) · [LMX adapter: math.lm2:19846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19846) · [vec2-ext.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-270) · [LMX adapter: math.lm2:19846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19846)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6a73e2f9c73a89bd).

  <a id="reading-method-capi_6a73e2f9c73a89bd"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_steps`](../../docs/core_catalog/bindings/math.lm2#L13967)

  **Call shape [`glms_vec2_steps`](../../docs/core_catalog/bindings/math.lm2#L13967):**

  ```lm2
  math.linear\cglm\glms_vec2_steps(input_edge input_x)
  ```

  **Implementation in header:** [vec2-ext.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-260) · [LMX adapter: math.lm2:13958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13958)

  Source: [vec2-ext.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-260) · [LMX adapter: math.lm2:13958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13958) · [vec2-ext.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-254) · [LMX adapter: math.lm2:13958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13958)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_81c0d7cb70619b4f).

  <a id="reading-method-capi_81c0d7cb70619b4f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L25051)

  **Call shape [`glms_vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L25051):**

  ```lm2
  math.linear\cglm\glms_vec2_sub(input_a input_b)
  ```

  **Implementation in header:** [vec2.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-250) · [LMX adapter: math.lm2:25009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25009)

  Source: [vec2.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-250) · [LMX adapter: math.lm2:25009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25009) · [vec2.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-244) · [LMX adapter: math.lm2:25009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25009)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_319fbc87d2f7c946).

  <a id="reading-method-capi_319fbc87d2f7c946"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L24984)

  **Call shape [`glms_vec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L24984):**

  ```lm2
  math.linear\cglm\glms_vec2_subadd(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec2.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-373) · [LMX adapter: math.lm2:24890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24890)

  Source: [vec2.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-373) · [LMX adapter: math.lm2:24890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24890) · [vec2.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-367) · [LMX adapter: math.lm2:24890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24890)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_19a4351380e847c0).

  <a id="reading-method-capi_19a4351380e847c0"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_subs`](../../docs/core_catalog/bindings/math.lm2#L19842)

  **Call shape [`glms_vec2_subs`](../../docs/core_catalog/bindings/math.lm2#L19842):**

  ```lm2
  math.linear\cglm\glms_vec2_subs(input_a input_s)
  ```

  **Implementation in header:** [vec2.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-265) · [LMX adapter: math.lm2:19820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19820)

  Source: [vec2.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-265) · [LMX adapter: math.lm2:19820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19820) · [vec2.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-259) · [LMX adapter: math.lm2:19820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19820)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2b5851bf44a68274).

  <a id="reading-method-capi_2b5851bf44a68274"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L24992)

  **Call shape [`glms_vec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L24992):**

  ```lm2
  math.linear\cglm\glms_vec2_subsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec2.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-453) · [LMX adapter: math.lm2:24890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24890)

  Source: [vec2.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-453) · [LMX adapter: math.lm2:24890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24890) · [vec2.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-447) · [LMX adapter: math.lm2:24890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24890)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b845c40ba807418d).

  <a id="reading-method-capi_b845c40ba807418d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_unpack`](../../docs/core_catalog/bindings/math.lm2#L19418)

  **Call shape [`glms_vec2_unpack`](../../docs/core_catalog/bindings/math.lm2#L19418):**

  ```lm2
  math.linear\cglm\glms_vec2_unpack(input_dst input_src input_len)
  ```

  **Implementation in header:** [vec2.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-117) · [LMX adapter: math.lm2:19407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19407)

  Source: [vec2.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-117) · [LMX adapter: math.lm2:19407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19407) · [vec2.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-111) · [LMX adapter: math.lm2:19407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19407)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_25b0be152f3f7409).

  <a id="reading-method-capi_25b0be152f3f7409"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_vec2_zero`](../../docs/core_catalog/bindings/math.lm2#L23920)

  **Call shape [`glms_vec2_zero`](../../docs/core_catalog/bindings/math.lm2#L23920):**

  ```lm2
  math.linear\cglm\glms_vec2_zero()
  ```

  **Implementation in header:** [vec2.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-132) · [LMX adapter: math.lm2:23910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23910)

  Source: [vec2.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-132) · [LMX adapter: math.lm2:23910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23910)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_16ea3c649ce85359).

  <a id="reading-method-capi_16ea3c649ce85359"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
