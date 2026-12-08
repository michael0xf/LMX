# Curves and interpolation

Curves and interpolation — the cglm library.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\linear`.

Interpolation computes a value between specified points or states. Linear variants use the segment endpoints; cubic curves additionally use control points or tangents. Easing changes how the interpolation parameter progresses.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lm2) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8980) | Vectors, matrices, quaternions and graphics transforms. |

<a id="purpose-interpolation"></a>
## Curves and interpolation


<a id="family-bezier"></a>
### Bézier and Hermite curves

| Arguments | Meaning and use |
| --- | --- |
| `p0`, `p1` | Curve endpoint values. |
| `c0`, `c1`, `t0`, `t1` | Bézier control values or Hermite endpoint tangents. |
| `s`, `prm` | Curve parameter; 0 and 1 correspond to its endpoints. |

- [`math\linear\bezier`](../../docs/core_catalog/bindings/math.lm2#L9731)

  cubic bezier interpolation

  **Result:** B(s)

  **Call shape [`glm_bezier`](../../docs/core_catalog/bindings/math.lm2#L9731):**

  ```lm2
  math\linear\cglm\bezier(input_s input_p0 input_c0 input_c1 input_p1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [bezier.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbezier.h&lang=en#line-50)

  Source: [bezier.h:29](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/bezier.h#L29) · [bezier.h:50](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/bezier.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_29307a865beabd73).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\decasteljau`](../../docs/core_catalog/bindings/math.lm2#L9693)

  iterative way to solve cubic equation

  **Result:** parameter to use in cubic equation

  **Call shape [`glm_decasteljau`](../../docs/core_catalog/bindings/math.lm2#L9693):**

  ```lm2
  math\linear\cglm\decasteljau(input_prm input_p0 input_c0 input_c1 input_p1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [bezier.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbezier.h&lang=en#line-111)

  Source: [bezier.h:98](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/bezier.h#L98) · [bezier.h:111](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/bezier.h#L111)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3c8ec3f316a0e57c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\hermite`](../../docs/core_catalog/bindings/math.lm2#L9768)

  cubic hermite interpolation

  **Result:** H(s)

  **Call shape [`glm_hermite`](../../docs/core_catalog/bindings/math.lm2#L9768):**

  ```lm2
  math\linear\cglm\hermite(input_s input_p0 input_t0 input_t1 input_p1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [bezier.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbezier.h&lang=en#line-84)

  Source: [bezier.h:62](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/bezier.h#L62) · [bezier.h:84](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/bezier.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7cb92558ae20ff7a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_bezier`](../../docs/core_catalog/bindings/math.lm2#L9740)

  **Call shape [`glmc_bezier`](../../docs/core_catalog/bindings/math.lm2#L9740):**

  ```lm2
  math\linear\cglm\glmc_bezier(input_s input_p0 input_c0 input_c1 input_p1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bezier.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbezier.c&lang=en#line-13)

  Source: [bezier.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/bezier.h#L18) · [bezier.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/bezier.c#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2593c52a3e5822fa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_decasteljau`](../../docs/core_catalog/bindings/math.lm2#L9702)

  **Call shape [`glmc_decasteljau`](../../docs/core_catalog/bindings/math.lm2#L9702):**

  ```lm2
  math\linear\cglm\glmc_decasteljau(input_prm input_p0 input_c0 input_c1 input_p1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bezier.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbezier.c&lang=en#line-25)

  Source: [bezier.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/bezier.h#L26) · [bezier.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/bezier.c#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c8f94be680f2e5cb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_hermite`](../../docs/core_catalog/bindings/math.lm2#L9757)

  **Call shape [`glmc_hermite`](../../docs/core_catalog/bindings/math.lm2#L9757):**

  ```lm2
  math\linear\cglm\glmc_hermite(input_s input_p0 input_t0 input_t1 input_p1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bezier.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbezier.c&lang=en#line-19)

  Source: [bezier.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/bezier.h#L22) · [bezier.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/bezier.c#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fea9dcbbc8083d2e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

<a id="family-easing"></a>
### Easing the parameter

**Arguments:** `t` — Normalized interpolation progress from 0 to 1; the function returns progress adjusted by the chosen easing curve.

- [`math\linear\ease_back_in`](../../docs/core_catalog/bindings/math.lm2#L9831)

  **Call shape [`glm_ease_back_in`](../../docs/core_catalog/bindings/math.lm2#L9831):**

  ```lm2
  math\linear\cglm\ease_back_in(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ease.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-210)

  Source: [ease.h:210](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L210) · [ease.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L210)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9e2c41fc0087091b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_back_inout`](../../docs/core_catalog/bindings/math.lm2#L9836)

  **Call shape [`glm_ease_back_inout`](../../docs/core_catalog/bindings/math.lm2#L9836):**

  ```lm2
  math\linear\cglm\ease_back_inout(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ease.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-233)

  Source: [ease.h:233](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L233) · [ease.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L233)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0ed9529cd1c77d82).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_back_out`](../../docs/core_catalog/bindings/math.lm2#L9841)

  **Call shape [`glm_ease_back_out`](../../docs/core_catalog/bindings/math.lm2#L9841):**

  ```lm2
  math\linear\cglm\ease_back_out(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ease.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-221)

  Source: [ease.h:221](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L221) · [ease.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L221)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_64d4da028fa691a7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_bounce_in`](../../docs/core_catalog/bindings/math.lm2#L9846)

  **Call shape [`glm_ease_bounce_in`](../../docs/core_catalog/bindings/math.lm2#L9846):**

  ```lm2
  math\linear\cglm\ease_bounce_in(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ease.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-304)

  Source: [ease.h:304](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L304) · [ease.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L304)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7ab87f44eb84bfa3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_bounce_inout`](../../docs/core_catalog/bindings/math.lm2#L9851)

  **Call shape [`glm_ease_bounce_inout`](../../docs/core_catalog/bindings/math.lm2#L9851):**

  ```lm2
  math\linear\cglm\ease_bounce_inout(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ease.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-310)

  Source: [ease.h:310](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L310) · [ease.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L310)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_87356b61adac1d88).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_bounce_out`](../../docs/core_catalog/bindings/math.lm2#L9856)

  **Call shape [`glm_ease_bounce_out`](../../docs/core_catalog/bindings/math.lm2#L9856):**

  ```lm2
  math\linear\cglm\ease_bounce_out(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ease.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-283)

  Source: [ease.h:283](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L283) · [ease.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L283)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5888f5fda82b6fc9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_circ_in`](../../docs/core_catalog/bindings/math.lm2#L9861)

  **Call shape [`glm_ease_circ_in`](../../docs/core_catalog/bindings/math.lm2#L9861):**

  ```lm2
  math\linear\cglm\ease_circ_in(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ease.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-189)

  Source: [ease.h:189](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L189) · [ease.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L189)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_340abdb79e1ad28e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_circ_inout`](../../docs/core_catalog/bindings/math.lm2#L9866)

  **Call shape [`glm_ease_circ_inout`](../../docs/core_catalog/bindings/math.lm2#L9866):**

  ```lm2
  math\linear\cglm\ease_circ_inout(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ease.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-201)

  Source: [ease.h:201](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L201) · [ease.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L201)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_079ccb46575d1b17).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_circ_out`](../../docs/core_catalog/bindings/math.lm2#L9871)

  **Call shape [`glm_ease_circ_out`](../../docs/core_catalog/bindings/math.lm2#L9871):**

  ```lm2
  math\linear\cglm\ease_circ_out(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ease.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-195)

  Source: [ease.h:195](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L195) · [ease.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L195)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5ec57a5dcf1bfbc5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_cubic_in`](../../docs/core_catalog/bindings/math.lm2#L9876)

  **Call shape [`glm_ease_cubic_in`](../../docs/core_catalog/bindings/math.lm2#L9876):**

  ```lm2
  math\linear\cglm\ease_cubic_in(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ease.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-63)

  Source: [ease.h:63](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L63) · [ease.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2cafd5ed0cc06366).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_cubic_inout`](../../docs/core_catalog/bindings/math.lm2#L9881)

  **Call shape [`glm_ease_cubic_inout`](../../docs/core_catalog/bindings/math.lm2#L9881):**

  ```lm2
  math\linear\cglm\ease_cubic_inout(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ease.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-77)

  Source: [ease.h:77](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L77) · [ease.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_925b178434509890).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_cubic_out`](../../docs/core_catalog/bindings/math.lm2#L9886)

  **Call shape [`glm_ease_cubic_out`](../../docs/core_catalog/bindings/math.lm2#L9886):**

  ```lm2
  math\linear\cglm\ease_cubic_out(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ease.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-69)

  Source: [ease.h:69](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L69) · [ease.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_200ebe1df9e9bab2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_elast_in`](../../docs/core_catalog/bindings/math.lm2#L9891)

  **Call shape [`glm_ease_elast_in`](../../docs/core_catalog/bindings/math.lm2#L9891):**

  ```lm2
  math\linear\cglm\ease_elast_in(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ease.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-256)

  Source: [ease.h:256](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L256) · [ease.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L256)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e70b55c5bdfecfd9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_elast_inout`](../../docs/core_catalog/bindings/math.lm2#L9896)

  **Call shape [`glm_ease_elast_inout`](../../docs/core_catalog/bindings/math.lm2#L9896):**

  ```lm2
  math\linear\cglm\ease_elast_inout(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ease.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-268)

  Source: [ease.h:268](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L268) · [ease.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L268)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_306451c26a8c5b6e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_elast_out`](../../docs/core_catalog/bindings/math.lm2#L9901)

  **Call shape [`glm_ease_elast_out`](../../docs/core_catalog/bindings/math.lm2#L9901):**

  ```lm2
  math\linear\cglm\ease_elast_out(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ease.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-262)

  Source: [ease.h:262](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L262) · [ease.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L262)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_54046c1deb313fdc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_exp_in`](../../docs/core_catalog/bindings/math.lm2#L9906)

  **Call shape [`glm_ease_exp_in`](../../docs/core_catalog/bindings/math.lm2#L9906):**

  ```lm2
  math\linear\cglm\ease_exp_in(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ease.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-159)

  Source: [ease.h:159](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L159) · [ease.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L159)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4fd640ce85d3e725).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_exp_inout`](../../docs/core_catalog/bindings/math.lm2#L9911)

  **Call shape [`glm_ease_exp_inout`](../../docs/core_catalog/bindings/math.lm2#L9911):**

  ```lm2
  math\linear\cglm\ease_exp_inout(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ease.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-177)

  Source: [ease.h:177](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L177) · [ease.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L177)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_694fde8021ecf69d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_exp_out`](../../docs/core_catalog/bindings/math.lm2#L9916)

  **Call shape [`glm_ease_exp_out`](../../docs/core_catalog/bindings/math.lm2#L9916):**

  ```lm2
  math\linear\cglm\ease_exp_out(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ease.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-168)

  Source: [ease.h:168](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L168) · [ease.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L168)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f6f678a6583d998e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_linear`](../../docs/core_catalog/bindings/math.lm2#L9921)

  **Call shape [`glm_ease_linear`](../../docs/core_catalog/bindings/math.lm2#L9921):**

  ```lm2
  math\linear\cglm\ease_linear(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ease.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-15)

  Source: [ease.h:15](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L15) · [ease.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L15)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6219389120de322e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_quad_in`](../../docs/core_catalog/bindings/math.lm2#L9926)

  **Call shape [`glm_ease_quad_in`](../../docs/core_catalog/bindings/math.lm2#L9926):**

  ```lm2
  math\linear\cglm\ease_quad_in(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ease.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-39)

  Source: [ease.h:39](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L39) · [ease.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9e8d68f8f14c671a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_quad_inout`](../../docs/core_catalog/bindings/math.lm2#L9931)

  **Call shape [`glm_ease_quad_inout`](../../docs/core_catalog/bindings/math.lm2#L9931):**

  ```lm2
  math\linear\cglm\ease_quad_inout(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ease.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-51)

  Source: [ease.h:51](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L51) · [ease.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4c8a501157d1fb0f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_quad_out`](../../docs/core_catalog/bindings/math.lm2#L9936)

  **Call shape [`glm_ease_quad_out`](../../docs/core_catalog/bindings/math.lm2#L9936):**

  ```lm2
  math\linear\cglm\ease_quad_out(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ease.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-45)

  Source: [ease.h:45](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L45) · [ease.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ed96e9c1011e8685).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_quart_in`](../../docs/core_catalog/bindings/math.lm2#L9941)

  **Call shape [`glm_ease_quart_in`](../../docs/core_catalog/bindings/math.lm2#L9941):**

  ```lm2
  math\linear\cglm\ease_quart_in(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ease.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-90)

  Source: [ease.h:90](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L90) · [ease.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7d65f62c22300ab5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_quart_inout`](../../docs/core_catalog/bindings/math.lm2#L9946)

  **Call shape [`glm_ease_quart_inout`](../../docs/core_catalog/bindings/math.lm2#L9946):**

  ```lm2
  math\linear\cglm\ease_quart_inout(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ease.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-108)

  Source: [ease.h:108](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L108) · [ease.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e487cb0bde3c873b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_quart_out`](../../docs/core_catalog/bindings/math.lm2#L9951)

  **Call shape [`glm_ease_quart_out`](../../docs/core_catalog/bindings/math.lm2#L9951):**

  ```lm2
  math\linear\cglm\ease_quart_out(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ease.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-98)

  Source: [ease.h:98](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L98) · [ease.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L98)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_91e7df476906ec14).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_quint_in`](../../docs/core_catalog/bindings/math.lm2#L9956)

  **Call shape [`glm_ease_quint_in`](../../docs/core_catalog/bindings/math.lm2#L9956):**

  ```lm2
  math\linear\cglm\ease_quint_in(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ease.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-124)

  Source: [ease.h:124](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L124) · [ease.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L124)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_af6f3f42da76bc15).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_quint_inout`](../../docs/core_catalog/bindings/math.lm2#L9961)

  **Call shape [`glm_ease_quint_inout`](../../docs/core_catalog/bindings/math.lm2#L9961):**

  ```lm2
  math\linear\cglm\ease_quint_inout(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ease.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-143)

  Source: [ease.h:143](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L143) · [ease.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L143)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e96bd090d2c444ea).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_quint_out`](../../docs/core_catalog/bindings/math.lm2#L9966)

  **Call shape [`glm_ease_quint_out`](../../docs/core_catalog/bindings/math.lm2#L9966):**

  ```lm2
  math\linear\cglm\ease_quint_out(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ease.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-132)

  Source: [ease.h:132](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L132) · [ease.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L132)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_81970078eac2c152).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_sine_in`](../../docs/core_catalog/bindings/math.lm2#L9971)

  **Call shape [`glm_ease_sine_in`](../../docs/core_catalog/bindings/math.lm2#L9971):**

  ```lm2
  math\linear\cglm\ease_sine_in(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ease.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-21)

  Source: [ease.h:21](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L21) · [ease.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d58102802de3b944).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_sine_inout`](../../docs/core_catalog/bindings/math.lm2#L9976)

  **Call shape [`glm_ease_sine_inout`](../../docs/core_catalog/bindings/math.lm2#L9976):**

  ```lm2
  math\linear\cglm\ease_sine_inout(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ease.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-33)

  Source: [ease.h:33](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L33) · [ease.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dff78f579de98bf8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_sine_out`](../../docs/core_catalog/bindings/math.lm2#L9981)

  **Call shape [`glm_ease_sine_out`](../../docs/core_catalog/bindings/math.lm2#L9981):**

  ```lm2
  math\linear\cglm\ease_sine_out(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ease.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=en#line-27)

  Source: [ease.h:27](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L27) · [ease.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/ease.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_994741cc757dff8e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_back_in`](../../docs/core_catalog/bindings/math.lm2#L9986)

  **Call shape [`glmc_ease_back_in`](../../docs/core_catalog/bindings/math.lm2#L9986):**

  ```lm2
  math\linear\cglm\glmc_ease_back_in(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ease.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-145)

  Source: [ease.h:106](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L106) · [ease.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L106)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cb1e642ad4fd998b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_back_inout`](../../docs/core_catalog/bindings/math.lm2#L9991)

  **Call shape [`glmc_ease_back_inout`](../../docs/core_catalog/bindings/math.lm2#L9991):**

  ```lm2
  math\linear\cglm\glmc_ease_back_inout(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ease.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-157)

  Source: [ease.h:114](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L114) · [ease.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1a4a5b878c8802db).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_back_out`](../../docs/core_catalog/bindings/math.lm2#L9996)

  **Call shape [`glmc_ease_back_out`](../../docs/core_catalog/bindings/math.lm2#L9996):**

  ```lm2
  math\linear\cglm\glmc_ease_back_out(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ease.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-151)

  Source: [ease.h:110](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L110) · [ease.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_93a25bf54226322b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_bounce_in`](../../docs/core_catalog/bindings/math.lm2#L10001)

  **Call shape [`glmc_ease_bounce_in`](../../docs/core_catalog/bindings/math.lm2#L10001):**

  ```lm2
  math\linear\cglm\glmc_ease_bounce_in(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ease.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-187)

  Source: [ease.h:134](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L134) · [ease.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L134)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0819e51dedbef0f5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_bounce_inout`](../../docs/core_catalog/bindings/math.lm2#L10006)

  **Call shape [`glmc_ease_bounce_inout`](../../docs/core_catalog/bindings/math.lm2#L10006):**

  ```lm2
  math\linear\cglm\glmc_ease_bounce_inout(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ease.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-193)

  Source: [ease.h:138](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L138) · [ease.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f6c891f0f0bdbc4e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_bounce_out`](../../docs/core_catalog/bindings/math.lm2#L10011)

  **Call shape [`glmc_ease_bounce_out`](../../docs/core_catalog/bindings/math.lm2#L10011):**

  ```lm2
  math\linear\cglm\glmc_ease_bounce_out(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ease.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-181)

  Source: [ease.h:130](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L130) · [ease.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5f71402d3b203029).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_circ_in`](../../docs/core_catalog/bindings/math.lm2#L10016)

  **Call shape [`glmc_ease_circ_in`](../../docs/core_catalog/bindings/math.lm2#L10016):**

  ```lm2
  math\linear\cglm\glmc_ease_circ_in(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ease.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-127)

  Source: [ease.h:94](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L94) · [ease.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L94)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cf932f397cf10ec5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_circ_inout`](../../docs/core_catalog/bindings/math.lm2#L10021)

  **Call shape [`glmc_ease_circ_inout`](../../docs/core_catalog/bindings/math.lm2#L10021):**

  ```lm2
  math\linear\cglm\glmc_ease_circ_inout(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ease.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-139)

  Source: [ease.h:102](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L102) · [ease.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bd0db4061538426e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_circ_out`](../../docs/core_catalog/bindings/math.lm2#L10026)

  **Call shape [`glmc_ease_circ_out`](../../docs/core_catalog/bindings/math.lm2#L10026):**

  ```lm2
  math\linear\cglm\glmc_ease_circ_out(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ease.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-133)

  Source: [ease.h:98](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L98) · [ease.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L98)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f037b60651976f33).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_cubic_in`](../../docs/core_catalog/bindings/math.lm2#L10031)

  **Call shape [`glmc_ease_cubic_in`](../../docs/core_catalog/bindings/math.lm2#L10031):**

  ```lm2
  math\linear\cglm\glmc_ease_cubic_in(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ease.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-55)

  Source: [ease.h:46](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L46) · [ease.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bdc0cd6fbc1fe19e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_cubic_inout`](../../docs/core_catalog/bindings/math.lm2#L10036)

  **Call shape [`glmc_ease_cubic_inout`](../../docs/core_catalog/bindings/math.lm2#L10036):**

  ```lm2
  math\linear\cglm\glmc_ease_cubic_inout(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ease.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-67)

  Source: [ease.h:54](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L54) · [ease.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_87b2da0faa39f9bb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_cubic_out`](../../docs/core_catalog/bindings/math.lm2#L10041)

  **Call shape [`glmc_ease_cubic_out`](../../docs/core_catalog/bindings/math.lm2#L10041):**

  ```lm2
  math\linear\cglm\glmc_ease_cubic_out(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ease.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-61)

  Source: [ease.h:50](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L50) · [ease.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6f88584acbf00fe8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_elast_in`](../../docs/core_catalog/bindings/math.lm2#L10046)

  **Call shape [`glmc_ease_elast_in`](../../docs/core_catalog/bindings/math.lm2#L10046):**

  ```lm2
  math\linear\cglm\glmc_ease_elast_in(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ease.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-163)

  Source: [ease.h:118](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L118) · [ease.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d7a8ee8a67255ec5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_elast_inout`](../../docs/core_catalog/bindings/math.lm2#L10051)

  **Call shape [`glmc_ease_elast_inout`](../../docs/core_catalog/bindings/math.lm2#L10051):**

  ```lm2
  math\linear\cglm\glmc_ease_elast_inout(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ease.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-175)

  Source: [ease.h:126](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L126) · [ease.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_93dd516f62b23c29).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_elast_out`](../../docs/core_catalog/bindings/math.lm2#L10056)

  **Call shape [`glmc_ease_elast_out`](../../docs/core_catalog/bindings/math.lm2#L10056):**

  ```lm2
  math\linear\cglm\glmc_ease_elast_out(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ease.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-169)

  Source: [ease.h:122](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L122) · [ease.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_57e8c03f2c445542).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_exp_in`](../../docs/core_catalog/bindings/math.lm2#L10061)

  **Call shape [`glmc_ease_exp_in`](../../docs/core_catalog/bindings/math.lm2#L10061):**

  ```lm2
  math\linear\cglm\glmc_ease_exp_in(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ease.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-109)

  Source: [ease.h:82](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L82) · [ease.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_508323389f518d34).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_exp_inout`](../../docs/core_catalog/bindings/math.lm2#L10066)

  **Call shape [`glmc_ease_exp_inout`](../../docs/core_catalog/bindings/math.lm2#L10066):**

  ```lm2
  math\linear\cglm\glmc_ease_exp_inout(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ease.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-121)

  Source: [ease.h:90](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L90) · [ease.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6f438f8228377a74).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_exp_out`](../../docs/core_catalog/bindings/math.lm2#L10071)

  **Call shape [`glmc_ease_exp_out`](../../docs/core_catalog/bindings/math.lm2#L10071):**

  ```lm2
  math\linear\cglm\glmc_ease_exp_out(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ease.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-115)

  Source: [ease.h:86](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L86) · [ease.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1f46f6ec7607d258).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_linear`](../../docs/core_catalog/bindings/math.lm2#L10076)

  **Call shape [`glmc_ease_linear`](../../docs/core_catalog/bindings/math.lm2#L10076):**

  ```lm2
  math\linear\cglm\glmc_ease_linear(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ease.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-13)

  Source: [ease.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L18) · [ease.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_818f8db0d319d7c5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_quad_in`](../../docs/core_catalog/bindings/math.lm2#L10081)

  **LMX example:**

  ```lm2
  math\linear\cglm\glmc_ease_quad_in(0.0)
  ```

  Source-grounded example from the component help. Expected result: 0.0. Execution: NOT_RUN.

  **Call shape [`glmc_ease_quad_in`](../../docs/core_catalog/bindings/math.lm2#L10081):**

  ```lm2
  math\linear\cglm\glmc_ease_quad_in(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ease.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-37)

  Source: [ease.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L34) · [ease.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_849d06d403a165fa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_quad_inout`](../../docs/core_catalog/bindings/math.lm2#L10086)

  **Call shape [`glmc_ease_quad_inout`](../../docs/core_catalog/bindings/math.lm2#L10086):**

  ```lm2
  math\linear\cglm\glmc_ease_quad_inout(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ease.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-49)

  Source: [ease.h:42](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L42) · [ease.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dfbf8b6a6aea0863).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_quad_out`](../../docs/core_catalog/bindings/math.lm2#L10091)

  **Call shape [`glmc_ease_quad_out`](../../docs/core_catalog/bindings/math.lm2#L10091):**

  ```lm2
  math\linear\cglm\glmc_ease_quad_out(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ease.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-43)

  Source: [ease.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L38) · [ease.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6e8d9bfc22649a08).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_quart_in`](../../docs/core_catalog/bindings/math.lm2#L10096)

  **Call shape [`glmc_ease_quart_in`](../../docs/core_catalog/bindings/math.lm2#L10096):**

  ```lm2
  math\linear\cglm\glmc_ease_quart_in(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ease.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-73)

  Source: [ease.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L58) · [ease.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c339ed8a1a866186).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_quart_inout`](../../docs/core_catalog/bindings/math.lm2#L10101)

  **Call shape [`glmc_ease_quart_inout`](../../docs/core_catalog/bindings/math.lm2#L10101):**

  ```lm2
  math\linear\cglm\glmc_ease_quart_inout(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ease.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-85)

  Source: [ease.h:66](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L66) · [ease.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bde3b6a92c5d65ef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_quart_out`](../../docs/core_catalog/bindings/math.lm2#L10106)

  **Call shape [`glmc_ease_quart_out`](../../docs/core_catalog/bindings/math.lm2#L10106):**

  ```lm2
  math\linear\cglm\glmc_ease_quart_out(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ease.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-79)

  Source: [ease.h:62](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L62) · [ease.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c1622f648633701c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_quint_in`](../../docs/core_catalog/bindings/math.lm2#L10111)

  **Call shape [`glmc_ease_quint_in`](../../docs/core_catalog/bindings/math.lm2#L10111):**

  ```lm2
  math\linear\cglm\glmc_ease_quint_in(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ease.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-91)

  Source: [ease.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L70) · [ease.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f248b1495f6ba113).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_quint_inout`](../../docs/core_catalog/bindings/math.lm2#L10116)

  **Call shape [`glmc_ease_quint_inout`](../../docs/core_catalog/bindings/math.lm2#L10116):**

  ```lm2
  math\linear\cglm\glmc_ease_quint_inout(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ease.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-103)

  Source: [ease.h:78](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L78) · [ease.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d2c9a7d1df50ea02).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_quint_out`](../../docs/core_catalog/bindings/math.lm2#L10121)

  **Call shape [`glmc_ease_quint_out`](../../docs/core_catalog/bindings/math.lm2#L10121):**

  ```lm2
  math\linear\cglm\glmc_ease_quint_out(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ease.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-97)

  Source: [ease.h:74](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L74) · [ease.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_07bb368566699afc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_sine_in`](../../docs/core_catalog/bindings/math.lm2#L10126)

  **Call shape [`glmc_ease_sine_in`](../../docs/core_catalog/bindings/math.lm2#L10126):**

  ```lm2
  math\linear\cglm\glmc_ease_sine_in(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ease.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-19)

  Source: [ease.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L22) · [ease.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L22)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_377144a400ee514f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_sine_inout`](../../docs/core_catalog/bindings/math.lm2#L10131)

  **Call shape [`glmc_ease_sine_inout`](../../docs/core_catalog/bindings/math.lm2#L10131):**

  ```lm2
  math\linear\cglm\glmc_ease_sine_inout(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ease.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-31)

  Source: [ease.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L30) · [ease.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9cc4a623fe9f428a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_sine_out`](../../docs/core_catalog/bindings/math.lm2#L10136)

  **Call shape [`glmc_ease_sine_out`](../../docs/core_catalog/bindings/math.lm2#L10136):**

  ```lm2
  math\linear\cglm\glmc_ease_sine_out(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ease.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=en#line-25)

  Source: [ease.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L26) · [ease.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/ease.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ba7cbc55a4980a4d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

<a id="example-capi_849d06d403a165fa"></a>
#### Example: `math\linear\glmc_ease_quad_in`

Evaluate quadratic ease-in at 0, 0.5 and 1.

```lm2
Examples:
    usage:
        float: t 0.5
        return: float
        run:
            return: math\linear\glmc_ease_quad_in(t)
```

With these initialized values, the call in CODE is:

```lm2
C99Help_extras_cglm\Examples\usage\run()
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `t` | `0.5` — Interpolation input. |

The check expects the native result: `0.25`.

[LMX example](../../docs/core_catalog/bindings/extras_cglm.help.lm2#L46) · [LMX test](../../docs/core_catalog/bindings/extras_cglm.help.lm2#L58)

Test execution status: `NOT_RUN`.

The source checks cover these cases:

| Arguments | Result |
| --- | --- |
| `0.0` | `0.0` |
| `0.5` | `0.25` |
| `1.0` | `1.0` |

<a id="family-interpolate"></a>
### Interpolation

| Arguments | Meaning and use |
| --- | --- |
| `from`, `to`, `t` | Interpolation endpoints and parameter; 0 selects `from`, 1 selects `to`. |
| `edge0`, `edge1`, `x` | Transition bounds and the `smoothstep` input. |
| `s`, `m`, `c` | Cubic polynomial parameter, 4 × 4 basis matrix and four-component coefficient vector. |

- [`math\linear\lerp`](../../docs/core_catalog/bindings/math.lm2#L9521)

  linear interpolation between two numbers

  **Call shape [`glm_lerp`](../../docs/core_catalog/bindings/math.lm2#L9521):**

  ```lm2
  math\linear\cglm\lerp(input_from input_to input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [util.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-217)

  Source: [util.h:206](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L206) · [util.h:217](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L217)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_744619505f372cd6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\lerpc`](../../docs/core_catalog/bindings/math.lm2#L9529)

  clamped linear interpolation between two numbers

  **Call shape [`glm_lerpc`](../../docs/core_catalog/bindings/math.lm2#L9529):**

  ```lm2
  math\linear\cglm\lerpc(input_from input_to input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [util.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-232)

  Source: [util.h:221](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L221) · [util.h:232](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L232)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e4b83525dc3083b0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\smc`](../../docs/core_catalog/bindings/math.lm2#L14846)

  helper function to calculate S*M*C multiplication for curves

  **Result:** B(s)

  **Call shape [`glm_smc`](../../docs/core_catalog/bindings/math.lm2#L14846):**

  ```lm2
  math\linear\cglm\smc(input_s input_m input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [curve.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcurve.h&lang=en#line-34)

  Source: [curve.h:15](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/curve.h#L15) · [curve.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/curve.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cad37128030a853b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\smooth`](../../docs/core_catalog/bindings/math.lm2#L10142)

  smooth Hermite interpolation

  **Call shape [`glm_smooth`](../../docs/core_catalog/bindings/math.lm2#L10142):**

  ```lm2
  math\linear\cglm\smooth(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [util.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-264)

  Source: [util.h:255](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L255) · [util.h:264](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L264)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3e51ea6d73151c72).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L9537)

  smoothstep interpolation between two numbers

  **Call shape [`glm_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L9537):**

  ```lm2
  math\linear\cglm\smoothinterp(input_from input_to input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [util.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-296)

  Source: [util.h:285](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L285) · [util.h:296](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L296)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fddfe96e24e427dc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L9545)

  clamped smoothstep interpolation between two numbers

  **Call shape [`glm_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L9545):**

  ```lm2
  math\linear\cglm\smoothinterpc(input_from input_to input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [util.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-311)

  Source: [util.h:300](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L300) · [util.h:311](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L311)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e8a3ef94627bef78).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\smoothstep`](../../docs/core_catalog/bindings/math.lm2#L9415)

  threshold function with a smooth transition (according to OpenCL specs)

  **Call shape [`glm_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L9415):**

  ```lm2
  math\linear\cglm\smoothstep(input_edge0 input_edge1 input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [util.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=en#line-279)

  Source: [util.h:268](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L268) · [util.h:279](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L279)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_316578ab151b1047).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_smc`](../../docs/core_catalog/bindings/math.lm2#L14837)

  **Call shape [`glmc_smc`](../../docs/core_catalog/bindings/math.lm2#L14837):**

  ```lm2
  math\linear\cglm\glmc_smc(input_s input_m input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [curve.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcurve.c&lang=en#line-13)

  Source: [curve.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/curve.h#L18) · [curve.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/curve.c#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_35b0e2bfa006d019).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_smc`](../../docs/core_catalog/bindings/math.lm2#L14862)

  helper function to calculate S*M*C multiplication for curves

  **Result:** B(s)

  **Call shape [`glms_smc`](../../docs/core_catalog/bindings/math.lm2#L14862):**

  ```lm2
  math\linear\cglm\glms_smc(input_s input_m input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [curve.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcurve.h&lang=en#line-36)

  Source: [curve.h:17](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/curve.h#L17) · [curve.h:36](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/curve.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_795f1066e669f2e5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
