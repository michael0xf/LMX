# Curves and interpolation

Curves and interpolation — the cglm library.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math.linear`.

Interpolation computes a value between specified points or states. Linear variants use the segment endpoints; cubic curves additionally use control points or tangents. Easing changes how the interpolation parameter progresses.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lm2) · [Example](../../docs/core_catalog/bindings/help/extras_cglm.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8586) | Vectors, matrices, quaternions and graphics transforms. |

<a id="purpose-interpolation"></a>
## Curves and interpolation


<a id="family-bezier"></a>
### Bézier and Hermite curves

| Arguments | Meaning and use |
| --- | --- |
| `p0`, `p1` | Curve endpoint values. |
| `c0`, `c1`, `t0`, `t1` | Bézier control values or Hermite endpoint tangents. |
| `s`, `prm` | Curve parameter; 0 and 1 correspond to its endpoints. |

- [`math.linear\bezier`](../../docs/core_catalog/bindings/math.lm2#L9298)

  cubic bezier interpolation

  **Result:** B(s)

  **Call shape [`glm_bezier`](../../docs/core_catalog/bindings/math.lm2#L9298):**

  ```lm2
  math.linear\cglm\bezier(input_s input_p0 input_c0 input_c1 input_p1)
  ```

  <a id="worked-capi_29307a865beabd73"></a>
  **LMX example · `glm_bezier`**

  Measure how far the result of `bezier` lies from `reference`.

  ```lm2
  float:
      observed := math.linear\cglm\bezier(s p0 c0 c1 p1)
      difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  <details>
  <summary>Details from the library documentation</summary>

  Formula:
  B(s) = P0*(1-s)^3 + 3*C0*s*(1-s)^2 + 3*C1*s^2*(1-s) + P1*s^3

  similar result using matrix:
  B(s) = glm_smc(t, GLM_BEZIER_MAT, (vec4){p0, c0, c1, p1})

  glm_eq(glm_smc(...), glm_bezier(...)) should return TRUE

  </details>

  **Implementation in header:** [bezier.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbezier.h&lang=en#line-50) · [LMX adapter: math.lm2:9287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9287)

  Source: [bezier.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbezier.h&lang=en#line-29) · [LMX adapter: math.lm2:9287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9287) · [bezier.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbezier.h&lang=en#line-50) · [LMX adapter: math.lm2:9287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9287)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_29307a865beabd73).

  <a id="reading-method-capi_29307a865beabd73"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\decasteljau`](../../docs/core_catalog/bindings/math.lm2#L9264)

  iterative way to solve cubic equation

  **Result:** parameter to use in cubic equation

  **Call shape [`glm_decasteljau`](../../docs/core_catalog/bindings/math.lm2#L9264):**

  ```lm2
  math.linear\cglm\decasteljau(input_prm input_p0 input_c0 input_c1 input_p1)
  ```

  **Implementation in header:** [bezier.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbezier.h&lang=en#line-111) · [LMX adapter: math.lm2:9253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9253)

  Source: [bezier.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbezier.h&lang=en#line-98) · [LMX adapter: math.lm2:9253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9253) · [bezier.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbezier.h&lang=en#line-111) · [LMX adapter: math.lm2:9253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9253)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3c8ec3f316a0e57c).

  <a id="reading-method-capi_3c8ec3f316a0e57c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\hermite`](../../docs/core_catalog/bindings/math.lm2#L9331)

  cubic hermite interpolation

  **Result:** H(s)

  **Call shape [`glm_hermite`](../../docs/core_catalog/bindings/math.lm2#L9331):**

  ```lm2
  math.linear\cglm\hermite(input_s input_p0 input_t0 input_t1 input_p1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Formula:
  H(s) = P0*(2*s^3 - 3*s^2 + 1) + T0*(s^3 - 2*s^2 + s)
  + P1*(-2*s^3 + 3*s^2) + T1*(s^3 - s^2)

  similar result using matrix:
  H(s) = glm_smc(t, GLM_HERMITE_MAT, (vec4){p0, p1, c0, c1})

  glm_eq(glm_smc(...), glm_hermite(...)) should return TRUE

  </details>

  **Implementation in header:** [bezier.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbezier.h&lang=en#line-84) · [LMX adapter: math.lm2:9311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9311)

  Source: [bezier.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbezier.h&lang=en#line-62) · [LMX adapter: math.lm2:9311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9311) · [bezier.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbezier.h&lang=en#line-84) · [LMX adapter: math.lm2:9311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9311)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7cb92558ae20ff7a).

  <a id="reading-method-capi_7cb92558ae20ff7a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_bezier`](../../docs/core_catalog/bindings/math.lm2#L9307)

  **Call shape [`glmc_bezier`](../../docs/core_catalog/bindings/math.lm2#L9307):**

  ```lm2
  math.linear\cglm\glmc_bezier(input_s input_p0 input_c0 input_c1 input_p1)
  ```

  **C implementation:** [bezier.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbezier.c&lang=en#line-13)

  Source: [bezier.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbezier.h&lang=en#line-18) · [LMX adapter: math.lm2:9287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9287) · [bezier.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbezier.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2593c52a3e5822fa).

  <a id="reading-method-capi_2593c52a3e5822fa"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_decasteljau`](../../docs/core_catalog/bindings/math.lm2#L9273)

  **Call shape [`glmc_decasteljau`](../../docs/core_catalog/bindings/math.lm2#L9273):**

  ```lm2
  math.linear\cglm\glmc_decasteljau(input_prm input_p0 input_c0 input_c1 input_p1)
  ```

  **C implementation:** [bezier.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbezier.c&lang=en#line-25)

  Source: [bezier.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbezier.h&lang=en#line-26) · [LMX adapter: math.lm2:9253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9253) · [bezier.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbezier.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c8f94be680f2e5cb).

  <a id="reading-method-capi_c8f94be680f2e5cb"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_hermite`](../../docs/core_catalog/bindings/math.lm2#L9320)

  **Call shape [`glmc_hermite`](../../docs/core_catalog/bindings/math.lm2#L9320):**

  ```lm2
  math.linear\cglm\glmc_hermite(input_s input_p0 input_t0 input_t1 input_p1)
  ```

  **C implementation:** [bezier.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbezier.c&lang=en#line-19)

  Source: [bezier.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbezier.h&lang=en#line-22) · [LMX adapter: math.lm2:9311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9311) · [bezier.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbezier.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fea9dcbbc8083d2e).

  <a id="reading-method-capi_fea9dcbbc8083d2e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

<a id="family-easing"></a>
### Easing the parameter

**Arguments:** `t` — Normalized interpolation progress from 0 to 1; the function returns progress adjusted by the chosen easing curve.

- [`math.linear\ease_back_in`](../../docs/core_catalog/bindings/math.lm2#L9386)

  **Call shape [`glm_ease_back_in`](../../docs/core_catalog/bindings/math.lm2#L9386):**

  ```lm2
  math.linear\cglm\ease_back_in(input_t)
  ```

  **Implementation in header:** [ease.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-210) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  Source: [ease.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-210) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-210) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9e2c41fc0087091b).

  <a id="reading-method-capi_9e2c41fc0087091b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ease_back_inout`](../../docs/core_catalog/bindings/math.lm2#L9391)

  **Call shape [`glm_ease_back_inout`](../../docs/core_catalog/bindings/math.lm2#L9391):**

  ```lm2
  math.linear\cglm\ease_back_inout(input_t)
  ```

  **Implementation in header:** [ease.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-233) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  Source: [ease.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-233) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-233) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0ed9529cd1c77d82).

  <a id="reading-method-capi_0ed9529cd1c77d82"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ease_back_out`](../../docs/core_catalog/bindings/math.lm2#L9396)

  **Call shape [`glm_ease_back_out`](../../docs/core_catalog/bindings/math.lm2#L9396):**

  ```lm2
  math.linear\cglm\ease_back_out(input_t)
  ```

  **Implementation in header:** [ease.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-221) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  Source: [ease.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-221) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-221) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_64d4da028fa691a7).

  <a id="reading-method-capi_64d4da028fa691a7"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ease_bounce_in`](../../docs/core_catalog/bindings/math.lm2#L9401)

  **Call shape [`glm_ease_bounce_in`](../../docs/core_catalog/bindings/math.lm2#L9401):**

  ```lm2
  math.linear\cglm\ease_bounce_in(input_t)
  ```

  **Implementation in header:** [ease.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-304) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  Source: [ease.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-304) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-304) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7ab87f44eb84bfa3).

  <a id="reading-method-capi_7ab87f44eb84bfa3"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ease_bounce_inout`](../../docs/core_catalog/bindings/math.lm2#L9406)

  **Call shape [`glm_ease_bounce_inout`](../../docs/core_catalog/bindings/math.lm2#L9406):**

  ```lm2
  math.linear\cglm\ease_bounce_inout(input_t)
  ```

  **Implementation in header:** [ease.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-310) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  Source: [ease.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-310) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-310) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_87356b61adac1d88).

  <a id="reading-method-capi_87356b61adac1d88"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ease_bounce_out`](../../docs/core_catalog/bindings/math.lm2#L9411)

  **Call shape [`glm_ease_bounce_out`](../../docs/core_catalog/bindings/math.lm2#L9411):**

  ```lm2
  math.linear\cglm\ease_bounce_out(input_t)
  ```

  **Implementation in header:** [ease.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-283) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  Source: [ease.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-283) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-283) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5888f5fda82b6fc9).

  <a id="reading-method-capi_5888f5fda82b6fc9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ease_circ_in`](../../docs/core_catalog/bindings/math.lm2#L9416)

  **Call shape [`glm_ease_circ_in`](../../docs/core_catalog/bindings/math.lm2#L9416):**

  ```lm2
  math.linear\cglm\ease_circ_in(input_t)
  ```

  **Implementation in header:** [ease.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-189) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  Source: [ease.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-189) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-189) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_340abdb79e1ad28e).

  <a id="reading-method-capi_340abdb79e1ad28e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ease_circ_inout`](../../docs/core_catalog/bindings/math.lm2#L9421)

  **Call shape [`glm_ease_circ_inout`](../../docs/core_catalog/bindings/math.lm2#L9421):**

  ```lm2
  math.linear\cglm\ease_circ_inout(input_t)
  ```

  **Implementation in header:** [ease.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-201) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  Source: [ease.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-201) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-201) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_079ccb46575d1b17).

  <a id="reading-method-capi_079ccb46575d1b17"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ease_circ_out`](../../docs/core_catalog/bindings/math.lm2#L9426)

  **Call shape [`glm_ease_circ_out`](../../docs/core_catalog/bindings/math.lm2#L9426):**

  ```lm2
  math.linear\cglm\ease_circ_out(input_t)
  ```

  **Implementation in header:** [ease.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-195) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  Source: [ease.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-195) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-195) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5ec57a5dcf1bfbc5).

  <a id="reading-method-capi_5ec57a5dcf1bfbc5"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ease_cubic_in`](../../docs/core_catalog/bindings/math.lm2#L9431)

  **Call shape [`glm_ease_cubic_in`](../../docs/core_catalog/bindings/math.lm2#L9431):**

  ```lm2
  math.linear\cglm\ease_cubic_in(input_t)
  ```

  **Implementation in header:** [ease.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-63) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  Source: [ease.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-63) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-63) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2cafd5ed0cc06366).

  <a id="reading-method-capi_2cafd5ed0cc06366"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ease_cubic_inout`](../../docs/core_catalog/bindings/math.lm2#L9436)

  **Call shape [`glm_ease_cubic_inout`](../../docs/core_catalog/bindings/math.lm2#L9436):**

  ```lm2
  math.linear\cglm\ease_cubic_inout(input_t)
  ```

  **Implementation in header:** [ease.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-77) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  Source: [ease.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-77) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-77) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_925b178434509890).

  <a id="reading-method-capi_925b178434509890"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ease_cubic_out`](../../docs/core_catalog/bindings/math.lm2#L9441)

  **Call shape [`glm_ease_cubic_out`](../../docs/core_catalog/bindings/math.lm2#L9441):**

  ```lm2
  math.linear\cglm\ease_cubic_out(input_t)
  ```

  **Implementation in header:** [ease.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-69) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  Source: [ease.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-69) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-69) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_200ebe1df9e9bab2).

  <a id="reading-method-capi_200ebe1df9e9bab2"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ease_elast_in`](../../docs/core_catalog/bindings/math.lm2#L9446)

  **Call shape [`glm_ease_elast_in`](../../docs/core_catalog/bindings/math.lm2#L9446):**

  ```lm2
  math.linear\cglm\ease_elast_in(input_t)
  ```

  **Implementation in header:** [ease.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-256) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  Source: [ease.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-256) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-256) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e70b55c5bdfecfd9).

  <a id="reading-method-capi_e70b55c5bdfecfd9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ease_elast_inout`](../../docs/core_catalog/bindings/math.lm2#L9451)

  **Call shape [`glm_ease_elast_inout`](../../docs/core_catalog/bindings/math.lm2#L9451):**

  ```lm2
  math.linear\cglm\ease_elast_inout(input_t)
  ```

  **Implementation in header:** [ease.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-268) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  Source: [ease.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-268) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-268) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_306451c26a8c5b6e).

  <a id="reading-method-capi_306451c26a8c5b6e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ease_elast_out`](../../docs/core_catalog/bindings/math.lm2#L9456)

  **Call shape [`glm_ease_elast_out`](../../docs/core_catalog/bindings/math.lm2#L9456):**

  ```lm2
  math.linear\cglm\ease_elast_out(input_t)
  ```

  **Implementation in header:** [ease.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-262) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  Source: [ease.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-262) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-262) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_54046c1deb313fdc).

  <a id="reading-method-capi_54046c1deb313fdc"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ease_exp_in`](../../docs/core_catalog/bindings/math.lm2#L9461)

  **Call shape [`glm_ease_exp_in`](../../docs/core_catalog/bindings/math.lm2#L9461):**

  ```lm2
  math.linear\cglm\ease_exp_in(input_t)
  ```

  <a id="worked-capi_4fd640ce85d3e725"></a>
  **LMX example · `glm_ease_exp_in`**

  An animation travels 320 pixels. How far does exponential easing move the object by the midpoint?

  ```lm2
  float:
      elapsed := 0.5, pixels := 320.0 * math.linear\cglm\ease_exp_in(elapsed)
  ```

  It covers 1/32 of the distance, or 10 pixels. Most movement happens in the second half.

  **Implementation in header:** [ease.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-159) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  Source: [ease.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-159) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-159) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4fd640ce85d3e725).

  <a id="reading-method-capi_4fd640ce85d3e725"></a>

  [Explore: How powers, roots and trigonometry connect numerical quantities](../read.html?doc=html/reading/elementary-functions.en.md&lang=en)

- [`math.linear\ease_exp_inout`](../../docs/core_catalog/bindings/math.lm2#L9466)

  **Call shape [`glm_ease_exp_inout`](../../docs/core_catalog/bindings/math.lm2#L9466):**

  ```lm2
  math.linear\cglm\ease_exp_inout(input_t)
  ```

  **Implementation in header:** [ease.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-177) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  Source: [ease.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-177) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-177) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_694fde8021ecf69d).

  <a id="reading-method-capi_694fde8021ecf69d"></a>

  [Explore: How powers, roots and trigonometry connect numerical quantities](../read.html?doc=html/reading/elementary-functions.en.md&lang=en)

- [`math.linear\ease_exp_out`](../../docs/core_catalog/bindings/math.lm2#L9471)

  **Call shape [`glm_ease_exp_out`](../../docs/core_catalog/bindings/math.lm2#L9471):**

  ```lm2
  math.linear\cglm\ease_exp_out(input_t)
  ```

  **Implementation in header:** [ease.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-168) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  Source: [ease.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-168) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-168) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f6f678a6583d998e).

  <a id="reading-method-capi_f6f678a6583d998e"></a>

  [Explore: How powers, roots and trigonometry connect numerical quantities](../read.html?doc=html/reading/elementary-functions.en.md&lang=en)

- [`math.linear\ease_linear`](../../docs/core_catalog/bindings/math.lm2#L9476)

  **Call shape [`glm_ease_linear`](../../docs/core_catalog/bindings/math.lm2#L9476):**

  ```lm2
  math.linear\cglm\ease_linear(input_t)
  ```

  **Implementation in header:** [ease.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-15) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  Source: [ease.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-15) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-15) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6219389120de322e).

  <a id="reading-method-capi_6219389120de322e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ease_quad_in`](../../docs/core_catalog/bindings/math.lm2#L9481)

  **Call shape [`glm_ease_quad_in`](../../docs/core_catalog/bindings/math.lm2#L9481):**

  ```lm2
  math.linear\cglm\ease_quad_in(input_t)
  ```

  **Implementation in header:** [ease.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-39) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  Source: [ease.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-39) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-39) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9e8d68f8f14c671a).

  <a id="reading-method-capi_9e8d68f8f14c671a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ease_quad_inout`](../../docs/core_catalog/bindings/math.lm2#L9486)

  **Call shape [`glm_ease_quad_inout`](../../docs/core_catalog/bindings/math.lm2#L9486):**

  ```lm2
  math.linear\cglm\ease_quad_inout(input_t)
  ```

  **Implementation in header:** [ease.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-51) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  Source: [ease.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-51) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-51) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4c8a501157d1fb0f).

  <a id="reading-method-capi_4c8a501157d1fb0f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ease_quad_out`](../../docs/core_catalog/bindings/math.lm2#L9491)

  **Call shape [`glm_ease_quad_out`](../../docs/core_catalog/bindings/math.lm2#L9491):**

  ```lm2
  math.linear\cglm\ease_quad_out(input_t)
  ```

  **Implementation in header:** [ease.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-45) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  Source: [ease.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-45) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-45) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ed96e9c1011e8685).

  <a id="reading-method-capi_ed96e9c1011e8685"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ease_quart_in`](../../docs/core_catalog/bindings/math.lm2#L9496)

  **Call shape [`glm_ease_quart_in`](../../docs/core_catalog/bindings/math.lm2#L9496):**

  ```lm2
  math.linear\cglm\ease_quart_in(input_t)
  ```

  **Implementation in header:** [ease.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-90) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  Source: [ease.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-90) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-90) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7d65f62c22300ab5).

  <a id="reading-method-capi_7d65f62c22300ab5"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ease_quart_inout`](../../docs/core_catalog/bindings/math.lm2#L9501)

  **Call shape [`glm_ease_quart_inout`](../../docs/core_catalog/bindings/math.lm2#L9501):**

  ```lm2
  math.linear\cglm\ease_quart_inout(input_t)
  ```

  **Implementation in header:** [ease.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-108) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  Source: [ease.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-108) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-108) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e487cb0bde3c873b).

  <a id="reading-method-capi_e487cb0bde3c873b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ease_quart_out`](../../docs/core_catalog/bindings/math.lm2#L9506)

  **Call shape [`glm_ease_quart_out`](../../docs/core_catalog/bindings/math.lm2#L9506):**

  ```lm2
  math.linear\cglm\ease_quart_out(input_t)
  ```

  **Implementation in header:** [ease.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-98) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  Source: [ease.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-98) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-98) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_91e7df476906ec14).

  <a id="reading-method-capi_91e7df476906ec14"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ease_quint_in`](../../docs/core_catalog/bindings/math.lm2#L9511)

  **Call shape [`glm_ease_quint_in`](../../docs/core_catalog/bindings/math.lm2#L9511):**

  ```lm2
  math.linear\cglm\ease_quint_in(input_t)
  ```

  **Implementation in header:** [ease.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-124) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  Source: [ease.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-124) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-124) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_af6f3f42da76bc15).

  <a id="reading-method-capi_af6f3f42da76bc15"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ease_quint_inout`](../../docs/core_catalog/bindings/math.lm2#L9516)

  **Call shape [`glm_ease_quint_inout`](../../docs/core_catalog/bindings/math.lm2#L9516):**

  ```lm2
  math.linear\cglm\ease_quint_inout(input_t)
  ```

  **Implementation in header:** [ease.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-143) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  Source: [ease.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-143) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-143) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e96bd090d2c444ea).

  <a id="reading-method-capi_e96bd090d2c444ea"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ease_quint_out`](../../docs/core_catalog/bindings/math.lm2#L9521)

  **Call shape [`glm_ease_quint_out`](../../docs/core_catalog/bindings/math.lm2#L9521):**

  ```lm2
  math.linear\cglm\ease_quint_out(input_t)
  ```

  **Implementation in header:** [ease.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-132) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  Source: [ease.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-132) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-132) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_81970078eac2c152).

  <a id="reading-method-capi_81970078eac2c152"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ease_sine_in`](../../docs/core_catalog/bindings/math.lm2#L9526)

  **Call shape [`glm_ease_sine_in`](../../docs/core_catalog/bindings/math.lm2#L9526):**

  ```lm2
  math.linear\cglm\ease_sine_in(input_t)
  ```

  **Implementation in header:** [ease.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-21) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  Source: [ease.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-21) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-21) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d58102802de3b944).

  <a id="reading-method-capi_d58102802de3b944"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ease_sine_inout`](../../docs/core_catalog/bindings/math.lm2#L9531)

  **Call shape [`glm_ease_sine_inout`](../../docs/core_catalog/bindings/math.lm2#L9531):**

  ```lm2
  math.linear\cglm\ease_sine_inout(input_t)
  ```

  **Implementation in header:** [ease.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-33) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  Source: [ease.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-33) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-33) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dff78f579de98bf8).

  <a id="reading-method-capi_dff78f579de98bf8"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ease_sine_out`](../../docs/core_catalog/bindings/math.lm2#L9536)

  **Call shape [`glm_ease_sine_out`](../../docs/core_catalog/bindings/math.lm2#L9536):**

  ```lm2
  math.linear\cglm\ease_sine_out(input_t)
  ```

  **Implementation in header:** [ease.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-27) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  Source: [ease.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-27) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-27) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_994741cc757dff8e).

  <a id="reading-method-capi_994741cc757dff8e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ease_back_in`](../../docs/core_catalog/bindings/math.lm2#L9541)

  **Call shape [`glmc_ease_back_in`](../../docs/core_catalog/bindings/math.lm2#L9541):**

  ```lm2
  math.linear\cglm\glmc_ease_back_in(input_t)
  ```

  **C implementation:** [ease.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-145)

  Source: [ease.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-106) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-106) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cb1e642ad4fd998b).

  <a id="reading-method-capi_cb1e642ad4fd998b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ease_back_inout`](../../docs/core_catalog/bindings/math.lm2#L9546)

  **Call shape [`glmc_ease_back_inout`](../../docs/core_catalog/bindings/math.lm2#L9546):**

  ```lm2
  math.linear\cglm\glmc_ease_back_inout(input_t)
  ```

  **C implementation:** [ease.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-157)

  Source: [ease.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-114) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-114) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1a4a5b878c8802db).

  <a id="reading-method-capi_1a4a5b878c8802db"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ease_back_out`](../../docs/core_catalog/bindings/math.lm2#L9551)

  **Call shape [`glmc_ease_back_out`](../../docs/core_catalog/bindings/math.lm2#L9551):**

  ```lm2
  math.linear\cglm\glmc_ease_back_out(input_t)
  ```

  **C implementation:** [ease.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-151)

  Source: [ease.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-110) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-110) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_93a25bf54226322b).

  <a id="reading-method-capi_93a25bf54226322b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ease_bounce_in`](../../docs/core_catalog/bindings/math.lm2#L9556)

  **Call shape [`glmc_ease_bounce_in`](../../docs/core_catalog/bindings/math.lm2#L9556):**

  ```lm2
  math.linear\cglm\glmc_ease_bounce_in(input_t)
  ```

  **C implementation:** [ease.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-187)

  Source: [ease.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-134) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-134) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0819e51dedbef0f5).

  <a id="reading-method-capi_0819e51dedbef0f5"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ease_bounce_inout`](../../docs/core_catalog/bindings/math.lm2#L9561)

  **Call shape [`glmc_ease_bounce_inout`](../../docs/core_catalog/bindings/math.lm2#L9561):**

  ```lm2
  math.linear\cglm\glmc_ease_bounce_inout(input_t)
  ```

  **C implementation:** [ease.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-193)

  Source: [ease.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-138) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-138) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f6c891f0f0bdbc4e).

  <a id="reading-method-capi_f6c891f0f0bdbc4e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ease_bounce_out`](../../docs/core_catalog/bindings/math.lm2#L9566)

  **Call shape [`glmc_ease_bounce_out`](../../docs/core_catalog/bindings/math.lm2#L9566):**

  ```lm2
  math.linear\cglm\glmc_ease_bounce_out(input_t)
  ```

  **C implementation:** [ease.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-181)

  Source: [ease.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-130) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-130) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5f71402d3b203029).

  <a id="reading-method-capi_5f71402d3b203029"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ease_circ_in`](../../docs/core_catalog/bindings/math.lm2#L9571)

  **Call shape [`glmc_ease_circ_in`](../../docs/core_catalog/bindings/math.lm2#L9571):**

  ```lm2
  math.linear\cglm\glmc_ease_circ_in(input_t)
  ```

  **C implementation:** [ease.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-127)

  Source: [ease.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-94) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-94) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cf932f397cf10ec5).

  <a id="reading-method-capi_cf932f397cf10ec5"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ease_circ_inout`](../../docs/core_catalog/bindings/math.lm2#L9576)

  **Call shape [`glmc_ease_circ_inout`](../../docs/core_catalog/bindings/math.lm2#L9576):**

  ```lm2
  math.linear\cglm\glmc_ease_circ_inout(input_t)
  ```

  **C implementation:** [ease.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-139)

  Source: [ease.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-102) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-102) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bd0db4061538426e).

  <a id="reading-method-capi_bd0db4061538426e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ease_circ_out`](../../docs/core_catalog/bindings/math.lm2#L9581)

  **Call shape [`glmc_ease_circ_out`](../../docs/core_catalog/bindings/math.lm2#L9581):**

  ```lm2
  math.linear\cglm\glmc_ease_circ_out(input_t)
  ```

  **C implementation:** [ease.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-133)

  Source: [ease.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-98) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-98) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f037b60651976f33).

  <a id="reading-method-capi_f037b60651976f33"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ease_cubic_in`](../../docs/core_catalog/bindings/math.lm2#L9586)

  **Call shape [`glmc_ease_cubic_in`](../../docs/core_catalog/bindings/math.lm2#L9586):**

  ```lm2
  math.linear\cglm\glmc_ease_cubic_in(input_t)
  ```

  **C implementation:** [ease.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-55)

  Source: [ease.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-46) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-46) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bdc0cd6fbc1fe19e).

  <a id="reading-method-capi_bdc0cd6fbc1fe19e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ease_cubic_inout`](../../docs/core_catalog/bindings/math.lm2#L9591)

  **Call shape [`glmc_ease_cubic_inout`](../../docs/core_catalog/bindings/math.lm2#L9591):**

  ```lm2
  math.linear\cglm\glmc_ease_cubic_inout(input_t)
  ```

  **C implementation:** [ease.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-67)

  Source: [ease.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-54) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-54) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_87b2da0faa39f9bb).

  <a id="reading-method-capi_87b2da0faa39f9bb"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ease_cubic_out`](../../docs/core_catalog/bindings/math.lm2#L9596)

  **Call shape [`glmc_ease_cubic_out`](../../docs/core_catalog/bindings/math.lm2#L9596):**

  ```lm2
  math.linear\cglm\glmc_ease_cubic_out(input_t)
  ```

  **C implementation:** [ease.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-61)

  Source: [ease.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-50) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-50) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6f88584acbf00fe8).

  <a id="reading-method-capi_6f88584acbf00fe8"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ease_elast_in`](../../docs/core_catalog/bindings/math.lm2#L9601)

  **Call shape [`glmc_ease_elast_in`](../../docs/core_catalog/bindings/math.lm2#L9601):**

  ```lm2
  math.linear\cglm\glmc_ease_elast_in(input_t)
  ```

  **C implementation:** [ease.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-163)

  Source: [ease.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-118) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-118) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d7a8ee8a67255ec5).

  <a id="reading-method-capi_d7a8ee8a67255ec5"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ease_elast_inout`](../../docs/core_catalog/bindings/math.lm2#L9606)

  **Call shape [`glmc_ease_elast_inout`](../../docs/core_catalog/bindings/math.lm2#L9606):**

  ```lm2
  math.linear\cglm\glmc_ease_elast_inout(input_t)
  ```

  **C implementation:** [ease.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-175)

  Source: [ease.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-126) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-126) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_93dd516f62b23c29).

  <a id="reading-method-capi_93dd516f62b23c29"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ease_elast_out`](../../docs/core_catalog/bindings/math.lm2#L9611)

  **Call shape [`glmc_ease_elast_out`](../../docs/core_catalog/bindings/math.lm2#L9611):**

  ```lm2
  math.linear\cglm\glmc_ease_elast_out(input_t)
  ```

  **C implementation:** [ease.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-169)

  Source: [ease.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-122) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-122) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_57e8c03f2c445542).

  <a id="reading-method-capi_57e8c03f2c445542"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ease_exp_in`](../../docs/core_catalog/bindings/math.lm2#L9616)

  **Call shape [`glmc_ease_exp_in`](../../docs/core_catalog/bindings/math.lm2#L9616):**

  ```lm2
  math.linear\cglm\glmc_ease_exp_in(input_t)
  ```

  **C implementation:** [ease.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-109)

  Source: [ease.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-82) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-82) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_508323389f518d34).

  <a id="reading-method-capi_508323389f518d34"></a>

  [Explore: How powers, roots and trigonometry connect numerical quantities](../read.html?doc=html/reading/elementary-functions.en.md&lang=en)

- [`math.linear\glmc_ease_exp_inout`](../../docs/core_catalog/bindings/math.lm2#L9621)

  **Call shape [`glmc_ease_exp_inout`](../../docs/core_catalog/bindings/math.lm2#L9621):**

  ```lm2
  math.linear\cglm\glmc_ease_exp_inout(input_t)
  ```

  **C implementation:** [ease.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-121)

  Source: [ease.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-90) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-90) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6f438f8228377a74).

  <a id="reading-method-capi_6f438f8228377a74"></a>

  [Explore: How powers, roots and trigonometry connect numerical quantities](../read.html?doc=html/reading/elementary-functions.en.md&lang=en)

- [`math.linear\glmc_ease_exp_out`](../../docs/core_catalog/bindings/math.lm2#L9626)

  **Call shape [`glmc_ease_exp_out`](../../docs/core_catalog/bindings/math.lm2#L9626):**

  ```lm2
  math.linear\cglm\glmc_ease_exp_out(input_t)
  ```

  **C implementation:** [ease.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-115)

  Source: [ease.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-86) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-86) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1f46f6ec7607d258).

  <a id="reading-method-capi_1f46f6ec7607d258"></a>

  [Explore: How powers, roots and trigonometry connect numerical quantities](../read.html?doc=html/reading/elementary-functions.en.md&lang=en)

- [`math.linear\glmc_ease_linear`](../../docs/core_catalog/bindings/math.lm2#L9631)

  **Call shape [`glmc_ease_linear`](../../docs/core_catalog/bindings/math.lm2#L9631):**

  ```lm2
  math.linear\cglm\glmc_ease_linear(input_t)
  ```

  **C implementation:** [ease.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-13)

  Source: [ease.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-18) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-18) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_818f8db0d319d7c5).

  <a id="reading-method-capi_818f8db0d319d7c5"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ease_quad_in`](../../docs/core_catalog/bindings/math.lm2#L9636)

  **LMX example:**

  ```lm2
  math.linear\cglm\glmc_ease_quad_in(0.0)
  ```

  Expected result — `0.0`.

  **Call shape [`glmc_ease_quad_in`](../../docs/core_catalog/bindings/math.lm2#L9636):**

  ```lm2
  math.linear\cglm\glmc_ease_quad_in(input_t)
  ```

  **C implementation:** [ease.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-37)

  Source: [ease.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-34) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-34) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_849d06d403a165fa).

  <a id="reading-method-capi_849d06d403a165fa"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ease_quad_inout`](../../docs/core_catalog/bindings/math.lm2#L9641)

  **Call shape [`glmc_ease_quad_inout`](../../docs/core_catalog/bindings/math.lm2#L9641):**

  ```lm2
  math.linear\cglm\glmc_ease_quad_inout(input_t)
  ```

  **C implementation:** [ease.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-49)

  Source: [ease.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-42) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-42) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dfbf8b6a6aea0863).

  <a id="reading-method-capi_dfbf8b6a6aea0863"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ease_quad_out`](../../docs/core_catalog/bindings/math.lm2#L9646)

  **Call shape [`glmc_ease_quad_out`](../../docs/core_catalog/bindings/math.lm2#L9646):**

  ```lm2
  math.linear\cglm\glmc_ease_quad_out(input_t)
  ```

  **C implementation:** [ease.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-43)

  Source: [ease.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-38) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-38) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6e8d9bfc22649a08).

  <a id="reading-method-capi_6e8d9bfc22649a08"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ease_quart_in`](../../docs/core_catalog/bindings/math.lm2#L9651)

  **Call shape [`glmc_ease_quart_in`](../../docs/core_catalog/bindings/math.lm2#L9651):**

  ```lm2
  math.linear\cglm\glmc_ease_quart_in(input_t)
  ```

  **C implementation:** [ease.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-73)

  Source: [ease.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-58) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-58) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c339ed8a1a866186).

  <a id="reading-method-capi_c339ed8a1a866186"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ease_quart_inout`](../../docs/core_catalog/bindings/math.lm2#L9656)

  **Call shape [`glmc_ease_quart_inout`](../../docs/core_catalog/bindings/math.lm2#L9656):**

  ```lm2
  math.linear\cglm\glmc_ease_quart_inout(input_t)
  ```

  **C implementation:** [ease.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-85)

  Source: [ease.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-66) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-66) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bde3b6a92c5d65ef).

  <a id="reading-method-capi_bde3b6a92c5d65ef"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ease_quart_out`](../../docs/core_catalog/bindings/math.lm2#L9661)

  **Call shape [`glmc_ease_quart_out`](../../docs/core_catalog/bindings/math.lm2#L9661):**

  ```lm2
  math.linear\cglm\glmc_ease_quart_out(input_t)
  ```

  **C implementation:** [ease.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-79)

  Source: [ease.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-62) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-62) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c1622f648633701c).

  <a id="reading-method-capi_c1622f648633701c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ease_quint_in`](../../docs/core_catalog/bindings/math.lm2#L9666)

  **Call shape [`glmc_ease_quint_in`](../../docs/core_catalog/bindings/math.lm2#L9666):**

  ```lm2
  math.linear\cglm\glmc_ease_quint_in(input_t)
  ```

  **C implementation:** [ease.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-91)

  Source: [ease.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-70) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-70) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f248b1495f6ba113).

  <a id="reading-method-capi_f248b1495f6ba113"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ease_quint_inout`](../../docs/core_catalog/bindings/math.lm2#L9671)

  **Call shape [`glmc_ease_quint_inout`](../../docs/core_catalog/bindings/math.lm2#L9671):**

  ```lm2
  math.linear\cglm\glmc_ease_quint_inout(input_t)
  ```

  **C implementation:** [ease.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-103)

  Source: [ease.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-78) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-78) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d2c9a7d1df50ea02).

  <a id="reading-method-capi_d2c9a7d1df50ea02"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ease_quint_out`](../../docs/core_catalog/bindings/math.lm2#L9676)

  **Call shape [`glmc_ease_quint_out`](../../docs/core_catalog/bindings/math.lm2#L9676):**

  ```lm2
  math.linear\cglm\glmc_ease_quint_out(input_t)
  ```

  **C implementation:** [ease.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-97)

  Source: [ease.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-74) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-74) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_07bb368566699afc).

  <a id="reading-method-capi_07bb368566699afc"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ease_sine_in`](../../docs/core_catalog/bindings/math.lm2#L9681)

  **Call shape [`glmc_ease_sine_in`](../../docs/core_catalog/bindings/math.lm2#L9681):**

  ```lm2
  math.linear\cglm\glmc_ease_sine_in(input_t)
  ```

  **C implementation:** [ease.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-19)

  Source: [ease.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-22) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-22) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_377144a400ee514f).

  <a id="reading-method-capi_377144a400ee514f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ease_sine_inout`](../../docs/core_catalog/bindings/math.lm2#L9686)

  **Call shape [`glmc_ease_sine_inout`](../../docs/core_catalog/bindings/math.lm2#L9686):**

  ```lm2
  math.linear\cglm\glmc_ease_sine_inout(input_t)
  ```

  **C implementation:** [ease.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-31)

  Source: [ease.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-30) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-30) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9cc4a623fe9f428a).

  <a id="reading-method-capi_9cc4a623fe9f428a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ease_sine_out`](../../docs/core_catalog/bindings/math.lm2#L9691)

  **Call shape [`glmc_ease_sine_out`](../../docs/core_catalog/bindings/math.lm2#L9691):**

  ```lm2
  math.linear\cglm\glmc_ease_sine_out(input_t)
  ```

  **C implementation:** [ease.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-25)

  Source: [ease.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-26) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [ease.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=en#line-26) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ba7cbc55a4980a4d).

  <a id="reading-method-capi_ba7cbc55a4980a4d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

<a id="example-capi_849d06d403a165fa"></a>
#### LMX example · `glmc_ease_quad_in`

A point travels 100 pixels with quadratic easing. Find its position halfway through the time interval.

```lm2
AnimatedPosition:
    return: float
    run:
        float:
            time := 0.5, progress := math.linear\cglm\glmc_ease_quad_in(time)
        return: progress * 100.0
```

At half the time it has covered a quarter of the distance, so its position is 25 pixels.

[`glmc_ease_quad_in`](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_849d06d403a165fa) · [Reference inputs](../../docs/core_catalog/bindings/extras_cglm.help.lm2#L46) · [Call check](../../docs/core_catalog/bindings/extras_cglm.help.lm2#L58)

**Practical examples**

- [A progress scale with bounded endpoints](../../docs/core_catalog/bindings/help/extras_cglm.md#scenario-cglm-bounded-progress)
- [Smooth movement between two positions](../../docs/core_catalog/bindings/help/extras_cglm.md#scenario-cglm-smooth-motion)

<a id="family-interpolate"></a>
### Interpolation

| Arguments | Meaning and use |
| --- | --- |
| `from`, `to`, `t` | Interpolation endpoints and parameter; 0 selects `from`, 1 selects `to`. |
| `edge0`, `edge1`, `x` | Transition bounds and the `smoothstep` input. |
| `s`, `m`, `c` | Cubic polynomial parameter, 4 × 4 basis matrix and four-component coefficient vector. |

- [`math.linear\lerp`](../../docs/core_catalog/bindings/math.lm2#L9101)

  linear interpolation between two numbers

  **Call shape [`glm_lerp`](../../docs/core_catalog/bindings/math.lm2#L9101):**

  ```lm2
  math.linear\cglm\lerp(input_from input_to input_t)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  formula:  from + t * (to - from)

  </details>

  **Implementation in header:** [util.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-217) · [LMX adapter: math.lm2:9093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9093)

  Source: [util.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-206) · [LMX adapter: math.lm2:9093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9093) · [util.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-217) · [LMX adapter: math.lm2:9093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9093)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_744619505f372cd6).

  <a id="reading-method-capi_744619505f372cd6"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\lerpc`](../../docs/core_catalog/bindings/math.lm2#L9109)

  clamped linear interpolation between two numbers

  **Call shape [`glm_lerpc`](../../docs/core_catalog/bindings/math.lm2#L9109):**

  ```lm2
  math.linear\cglm\lerpc(input_from input_to input_t)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  formula:  from + t * (to - from)

  </details>

  **Implementation in header:** [util.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-232) · [LMX adapter: math.lm2:9093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9093)

  Source: [util.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-221) · [LMX adapter: math.lm2:9093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9093) · [util.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-232) · [LMX adapter: math.lm2:9093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9093)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e4b83525dc3083b0).

  <a id="reading-method-capi_e4b83525dc3083b0"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\smc`](../../docs/core_catalog/bindings/math.lm2#L13899)

  helper function to calculate S*M*C multiplication for curves

  **Result:** B(s)

  **Call shape [`glm_smc`](../../docs/core_catalog/bindings/math.lm2#L13899):**

  ```lm2
  math.linear\cglm\smc(input_s input_m input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function does not encourage you to use SMC,
  instead it is a helper if you use SMC.

  if you want to specify S as vector then use more generic glm_mat4_rmc() func.

  Example usage:
  B(s) = glm_smc(s, GLM_BEZIER_MAT, (vec4){p0, c0, c1, p1})

  </details>

  **Implementation in header:** [curve.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcurve.h&lang=en#line-34) · [LMX adapter: math.lm2:13881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13881)

  Source: [curve.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcurve.h&lang=en#line-15) · [LMX adapter: math.lm2:13881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13881) · [curve.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcurve.h&lang=en#line-34) · [LMX adapter: math.lm2:13881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13881)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cad37128030a853b).

  <a id="reading-method-capi_cad37128030a853b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\smooth`](../../docs/core_catalog/bindings/math.lm2#L9697)

  smooth Hermite interpolation

  **Call shape [`glm_smooth`](../../docs/core_catalog/bindings/math.lm2#L9697):**

  ```lm2
  math.linear\cglm\smooth(input_t)
  ```

  <a id="worked-capi_3e51ea6d73151c72"></a>
  **LMX example · `glm_smooth`**

  Find the midpoint of a smooth transition.

  ```lm2
  float:
      t := 0.5, weight := math.linear\cglm\smooth(t)
  ```

  At `t = 0.5` the weight is 0.5.

  <details>
  <summary>Details from the library documentation</summary>

  formula:  t^2 * (3-2t)

  </details>

  **Implementation in header:** [util.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-264) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  Source: [util.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-255) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381) · [util.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-264) · [LMX adapter: math.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3e51ea6d73151c72).

  <a id="reading-method-capi_3e51ea6d73151c72"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L9117)

  smoothstep interpolation between two numbers

  **Call shape [`glm_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L9117):**

  ```lm2
  math.linear\cglm\smoothinterp(input_from input_to input_t)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  formula:  from + smoothstep(t) * (to - from)

  </details>

  **Implementation in header:** [util.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-296) · [LMX adapter: math.lm2:9093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9093)

  Source: [util.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-285) · [LMX adapter: math.lm2:9093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9093) · [util.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-296) · [LMX adapter: math.lm2:9093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9093)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fddfe96e24e427dc).

  <a id="reading-method-capi_fddfe96e24e427dc"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L9125)

  clamped smoothstep interpolation between two numbers

  **Call shape [`glm_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L9125):**

  ```lm2
  math.linear\cglm\smoothinterpc(input_from input_to input_t)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  formula:  from + smoothstep(t) * (to - from)

  </details>

  **Implementation in header:** [util.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-311) · [LMX adapter: math.lm2:9093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9093)

  Source: [util.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-300) · [LMX adapter: math.lm2:9093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9093) · [util.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-311) · [LMX adapter: math.lm2:9093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9093)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e8a3ef94627bef78).

  <a id="reading-method-capi_e8a3ef94627bef78"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\smoothstep`](../../docs/core_catalog/bindings/math.lm2#L9003)

  threshold function with a smooth transition (according to OpenCL specs)

  **Call shape [`glm_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L9003):**

  ```lm2
  math.linear\cglm\smoothstep(input_edge0 input_edge1 input_x)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  formula:  t^2 * (3-2t)

  </details>

  **Implementation in header:** [util.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-279) · [LMX adapter: math.lm2:8995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8995)

  Source: [util.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-268) · [LMX adapter: math.lm2:8995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8995) · [util.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-279) · [LMX adapter: math.lm2:8995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8995)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_316578ab151b1047).

  <a id="reading-method-capi_316578ab151b1047"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

  <a id="scenario-cglm-smooth-motion"></a>
  **Smooth movement between two positions**

  Move an object from position 10 to position 30 in four seconds. After one second, a quarter of the time has elapsed. smoothstep reshapes that fraction for a gentle start and finish; lerp maps it to a position.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"

  SmoothMotion:
      return: int
      run:
          float:
              elapsed := 1.0
              duration := 4.0
              fraction := math.linear\smoothstep(0.0 1.0 elapsed / duration)
              position := math.linear\lerp(10.0 30.0 fraction)
          standard.assert(fraction = 0.15625)
          standard.assert(position = 13.125)
          standard.assert(math.linear\lerp(10.0 30.0 math.linear\smoothstep(0.0 1.0 0.0)) = 10.0)
          standard.assert(math.linear\lerp(10.0 30.0 math.linear\smoothstep(0.0 1.0 1.0)) = 30.0)
          standard.puts("fraction = 0.15625; position = 13.125")
          return: 0
  ```

  After one second, the path fraction is 0.15625 and the position is 13.125. The interval endpoints give exactly 10 and 30.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcglm-smooth-motion.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcglm-smooth-motion.lm3&lang=en&ref=main#line-1)

- [`math.linear\glmc_smc`](../../docs/core_catalog/bindings/math.lm2#L13890)

  **Call shape [`glmc_smc`](../../docs/core_catalog/bindings/math.lm2#L13890):**

  ```lm2
  math.linear\cglm\glmc_smc(input_s input_m input_c)
  ```

  **C implementation:** [curve.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcurve.c&lang=en#line-13)

  Source: [curve.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcurve.h&lang=en#line-18) · [LMX adapter: math.lm2:13881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13881) · [curve.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcurve.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_35b0e2bfa006d019).

  <a id="reading-method-capi_35b0e2bfa006d019"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_smc`](../../docs/core_catalog/bindings/math.lm2#L13915)

  helper function to calculate S*M*C multiplication for curves

  **Result:** B(s)

  **Call shape [`glms_smc`](../../docs/core_catalog/bindings/math.lm2#L13915):**

  ```lm2
  math.linear\cglm\glms_smc(input_s input_m input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function does not encourage you to use SMC,
  instead it is a helper if you use SMC.

  if you want to specify S as vector then use more generic glm_mat4_rmc() func.

  Example usage:
  B(s) = glm_smc(s, GLM_BEZIER_MAT, (vec4){p0, c0, c1, p1})

  </details>

  **Implementation in header:** [curve.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcurve.h&lang=en#line-36) · [LMX adapter: math.lm2:13904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13904)

  Source: [curve.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcurve.h&lang=en#line-17) · [LMX adapter: math.lm2:13904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13904) · [curve.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcurve.h&lang=en#line-36) · [LMX adapter: math.lm2:13904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13904)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_795f1066e669f2e5).

  <a id="reading-method-capi_795f1066e669f2e5"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
