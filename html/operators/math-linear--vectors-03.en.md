# Vectors — 3

Vectors — the cglm library.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\linear`.

Vector operations are grouped by component count. `dot` returns a scalar; three-dimensional `cross` returns a cross product, while its two-dimensional form returns `a₀b₁ − a₁b₀`. The `glm_`, `glmc_` and `glms_` variants provide different forms of the same interface families.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lm2) · [Example](../../docs/core_catalog/bindings/help/extras_cglm.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8826) | Vectors, matrices, quaternions and graphics transforms. |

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

- [`math\linear\glmc_vec3_rotate`](../../docs/core_catalog/bindings/math.lm2#L21138)

  **Call shape [`glmc_vec3_rotate`](../../docs/core_catalog/bindings/math.lm2#L21138):**

  ```lm2
  math\linear\cglm\glmc_vec3_rotate(input_v input_angle input_axis)
  ```

  **C implementation:** [vec3.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-235)

  Source: [vec3.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-174) · [LMX adapter: math.lm2:21130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21130) · [vec3.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-235)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_964137407eab76a3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:174 (cglm: glmc_vec3_rotate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-174) · [LMX adapter: math.lm2:21130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21130)

- [`math\linear\glmc_vec3_rotate_m3`](../../docs/core_catalog/bindings/math.lm2#L16654)

  **Call shape [`glmc_vec3_rotate_m3`](../../docs/core_catalog/bindings/math.lm2#L16654):**

  ```lm2
  math\linear\cglm\glmc_vec3_rotate_m3(input_m input_v input_dest)
  ```

  **C implementation:** [vec3.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-247)

  Source: [vec3.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-182) · [LMX adapter: math.lm2:16640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16640) · [vec3.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-247)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fcc05bff28d8dd8b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:182 (cglm: glmc_vec3_rotate_m3)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-182) · [LMX adapter: math.lm2:16640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16640)

- [`math\linear\glmc_vec3_rotate_m4`](../../docs/core_catalog/bindings/math.lm2#L18560)

  **Call shape [`glmc_vec3_rotate_m4`](../../docs/core_catalog/bindings/math.lm2#L18560):**

  ```lm2
  math\linear\cglm\glmc_vec3_rotate_m4(input_m input_v input_dest)
  ```

  **C implementation:** [vec3.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-241)

  Source: [vec3.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-178) · [LMX adapter: math.lm2:18553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18553) · [vec3.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-241)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4ed622c3e0088806).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:178 (cglm: glmc_vec3_rotate_m4)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-178) · [LMX adapter: math.lm2:18553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18553)

- [`math\linear\glmc_vec3_scale`](../../docs/core_catalog/bindings/math.lm2#L21172)

  **Call shape [`glmc_vec3_scale`](../../docs/core_catalog/bindings/math.lm2#L21172):**

  ```lm2
  math\linear\cglm\glmc_vec3_scale(input_v input_s input_dest)
  ```

  **C implementation:** [vec3.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-121)

  Source: [vec3.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-98) · [LMX adapter: math.lm2:21150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21150) · [vec3.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-121)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_735e8dfb2745dae5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:98 (cglm: glmc_vec3_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-98) · [LMX adapter: math.lm2:21150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21150)

- [`math\linear\glmc_vec3_scale_as`](../../docs/core_catalog/bindings/math.lm2#L21179)

  **Call shape [`glmc_vec3_scale_as`](../../docs/core_catalog/bindings/math.lm2#L21179):**

  ```lm2
  math\linear\cglm\glmc_vec3_scale_as(input_v input_s input_dest)
  ```

  **C implementation:** [vec3.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-127)

  Source: [vec3.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-102) · [LMX adapter: math.lm2:21150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21150) · [vec3.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-127)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_81497592774d5bec).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:102 (cglm: glmc_vec3_scale_as)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-102) · [LMX adapter: math.lm2:21150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21150)

- [`math\linear\glmc_vec3_sign`](../../docs/core_catalog/bindings/math.lm2#L26682)

  **Call shape [`glmc_vec3_sign`](../../docs/core_catalog/bindings/math.lm2#L26682):**

  ```lm2
  math\linear\cglm\glmc_vec3_sign(input_v input_dest)
  ```

  **C implementation:** [vec3.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-429)

  Source: [vec3.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-316) · [LMX adapter: math.lm2:26641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26641) · [vec3.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-316) · [LMX adapter: math.lm2:26641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26641)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2436e875cd71af0b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:316 (cglm: glmc_vec3_sign)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-316) · [LMX adapter: math.lm2:26641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26641)

- [`math\linear\glmc_vec3_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L21652)

  **Call shape [`glmc_vec3_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L21652):**

  ```lm2
  math\linear\cglm\glmc_vec3_smoothinterp(input_from input_to input_t input_dest)
  ```

  **C implementation:** [vec3.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-331)

  Source: [vec3.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-250) · [LMX adapter: math.lm2:21611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21611) · [vec3.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-331)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_09a80e002ee4a5cb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:250 (cglm: glmc_vec3_smoothinterp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-250) · [LMX adapter: math.lm2:21611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21611)

- [`math\linear\glmc_vec3_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L21660)

  **Call shape [`glmc_vec3_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L21660):**

  ```lm2
  math\linear\cglm\glmc_vec3_smoothinterpc(input_from input_to input_t input_dest)
  ```

  **C implementation:** [vec3.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-337)

  Source: [vec3.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-254) · [LMX adapter: math.lm2:21611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21611) · [vec3.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-337)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8d95072ebc15df79).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:254 (cglm: glmc_vec3_smoothinterpc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-254) · [LMX adapter: math.lm2:21611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21611)

- [`math\linear\glmc_vec3_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L26564)

  **Call shape [`glmc_vec3_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L26564):**

  ```lm2
  math\linear\cglm\glmc_vec3_smoothstep(input_edge0 input_edge1 input_x input_dest)
  ```

  **C implementation:** [vec3.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-325)

  Source: [vec3.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-246) · [LMX adapter: math.lm2:26557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26557) · [vec3.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-325)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f31c9550d7777fd0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:246 (cglm: glmc_vec3_smoothstep)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-246) · [LMX adapter: math.lm2:26557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26557)

- [`math\linear\glmc_vec3_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L14156)

  **Call shape [`glmc_vec3_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L14156):**

  ```lm2
  math\linear\cglm\glmc_vec3_smoothstep_uni(input_edge0 input_edge1 input_x input_dest)
  ```

  **C implementation:** [vec3.c:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-319)

  Source: [vec3.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-242) · [LMX adapter: math.lm2:14148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14148) · [vec3.c:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-319)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8407edb77b5b75b9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:242 (cglm: glmc_vec3_smoothstep_uni)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-242) · [LMX adapter: math.lm2:14148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14148)

- [`math\linear\glmc_vec3_sqrt`](../../docs/core_catalog/bindings/math.lm2#L26688)

  **Call shape [`glmc_vec3_sqrt`](../../docs/core_catalog/bindings/math.lm2#L26688):**

  ```lm2
  math\linear\cglm\glmc_vec3_sqrt(input_v input_dest)
  ```

  **C implementation:** [vec3.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-477)

  Source: [vec3.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-348) · [LMX adapter: math.lm2:26641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26641) · [vec3.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-477)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_76d5ac459b8ffab1).

  **Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:348 (cglm: glmc_vec3_sqrt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-348) · [LMX adapter: math.lm2:26641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26641)

- [`math\linear\glmc_vec3_step`](../../docs/core_catalog/bindings/math.lm2#L26583)

  **Call shape [`glmc_vec3_step`](../../docs/core_catalog/bindings/math.lm2#L26583):**

  ```lm2
  math\linear\cglm\glmc_vec3_step(input_edge input_x input_dest)
  ```

  **C implementation:** [vec3.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-313)

  Source: [vec3.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-238) · [LMX adapter: math.lm2:26577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26577) · [vec3.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-313)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_344bf0c75fc12e4c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:238 (cglm: glmc_vec3_step)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-238) · [LMX adapter: math.lm2:26577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26577)

- [`math\linear\glmc_vec3_stepr`](../../docs/core_catalog/bindings/math.lm2#L21118)

  **Call shape [`glmc_vec3_stepr`](../../docs/core_catalog/bindings/math.lm2#L21118):**

  ```lm2
  math\linear\cglm\glmc_vec3_stepr(input_edge input_x input_dest)
  ```

  **C implementation:** [vec3.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-465)

  Source: [vec3.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-340) · [LMX adapter: math.lm2:21110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21110) · [vec3.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-465)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1042a9970e967c1e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:340 (cglm: glmc_vec3_stepr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-340) · [LMX adapter: math.lm2:21110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21110)

- [`math\linear\glmc_vec3_steps`](../../docs/core_catalog/bindings/math.lm2#L14574)

  **Call shape [`glmc_vec3_steps`](../../docs/core_catalog/bindings/math.lm2#L14574):**

  ```lm2
  math\linear\cglm\glmc_vec3_steps(input_edge input_x input_dest)
  ```

  **C implementation:** [vec3.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-459)

  Source: [vec3.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-336) · [LMX adapter: math.lm2:14567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14567) · [vec3.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-459)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a7612204faf84174).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:336 (cglm: glmc_vec3_steps)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-336) · [LMX adapter: math.lm2:14567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14567)

- [`math\linear\glmc_vec3_sub`](../../docs/core_catalog/bindings/math.lm2#L26219)

  **Call shape [`glmc_vec3_sub`](../../docs/core_catalog/bindings/math.lm2#L26219):**

  ```lm2
  math\linear\cglm\glmc_vec3_sub(input_a input_b input_dest)
  ```

  **C implementation:** [vec3.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-103)

  Source: [vec3.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-86) · [LMX adapter: math.lm2:26101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26101) · [vec3.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-103)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_288b7c39893b1cf3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:86 (cglm: glmc_vec3_sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-86) · [LMX adapter: math.lm2:26101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26101)

- [`math\linear\glmc_vec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L26226)

  **Call shape [`glmc_vec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L26226):**

  ```lm2
  math\linear\cglm\glmc_vec3_subadd(input_a input_b input_dest)
  ```

  **C implementation:** [vec3.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-151)

  Source: [vec3.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-118) · [LMX adapter: math.lm2:26101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26101) · [vec3.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-151)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_87f2481e73a86c33).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:118 (cglm: glmc_vec3_subadd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-118) · [LMX adapter: math.lm2:26101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26101)

- [`math\linear\glmc_vec3_subs`](../../docs/core_catalog/bindings/math.lm2#L21186)

  **Call shape [`glmc_vec3_subs`](../../docs/core_catalog/bindings/math.lm2#L21186):**

  ```lm2
  math\linear\cglm\glmc_vec3_subs(input_v input_s input_dest)
  ```

  **C implementation:** [vec3.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-109)

  Source: [vec3.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-90) · [LMX adapter: math.lm2:21150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21150) · [vec3.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-109)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_965923029aaf254d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:90 (cglm: glmc_vec3_subs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-90) · [LMX adapter: math.lm2:21150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21150)

- [`math\linear\glmc_vec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L26233)

  **Call shape [`glmc_vec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L26233):**

  ```lm2
  math\linear\cglm\glmc_vec3_subsub(input_a input_b input_dest)
  ```

  **C implementation:** [vec3.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-181)

  Source: [vec3.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-138) · [LMX adapter: math.lm2:26101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26101) · [vec3.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-181)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8ef0175dd6b3adee).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:138 (cglm: glmc_vec3_subsub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-138) · [LMX adapter: math.lm2:26101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26101)

- [`math\linear\glmc_vec3_swap`](../../docs/core_catalog/bindings/math.lm2#L26520)

  **Call shape [`glmc_vec3_swap`](../../docs/core_catalog/bindings/math.lm2#L26520):**

  ```lm2
  math\linear\cglm\glmc_vec3_swap(input_a input_b)
  ```

  **C implementation:** [vec3.c:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-507)

  Source: [vec3.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-368) · [LMX adapter: math.lm2:26515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26515) · [vec3.c:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-507)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1ce9085f46df01ef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:368 (cglm: glmc_vec3_swap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-368) · [LMX adapter: math.lm2:26515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26515)

- [`math\linear\glmc_vec3_swizzle`](../../docs/core_catalog/bindings/math.lm2#L21295)

  **Call shape [`glmc_vec3_swizzle`](../../docs/core_catalog/bindings/math.lm2#L21295):**

  ```lm2
  math\linear\cglm\glmc_vec3_swizzle(input_v input_mask input_dest)
  ```

  **C implementation:** [vec3.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-343)

  Source: [vec3.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-258) · [LMX adapter: math.lm2:21287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21287) · [vec3.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-343)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c6be6c68a339fe57).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:258 (cglm: glmc_vec3_swizzle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-258) · [LMX adapter: math.lm2:21287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21287)

- [`math\linear\glmc_vec3_zero`](../../docs/core_catalog/bindings/math.lm2#L26944)

  **Call shape [`glmc_vec3_zero`](../../docs/core_catalog/bindings/math.lm2#L26944):**

  ```lm2
  math\linear\cglm\glmc_vec3_zero(input_v)
  ```

  **C implementation:** [vec3.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-25)

  Source: [vec3.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-34) · [LMX adapter: math.lm2:26925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26925) · [vec3.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9ba35fcde2634a75).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec3.h:34 (cglm: glmc_vec3_zero)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=en#line-34) · [LMX adapter: math.lm2:26925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26925)

- [`math\linear\glms_cross`](../../docs/core_catalog/bindings/math.lm2#L27083)

  vec3 cross product

  **Result:** destination

  **Call shape [`glms_cross`](../../docs/core_catalog/bindings/math.lm2#L27083):**

  ```lm2
  math\linear\cglm\glms_cross(input_a input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this is just convenient wrapper

  </details>

  **Implementation in header:** [vec3.h:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1012) · [LMX adapter: math.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27075)

  Source: [vec3.h:1001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1001) · [LMX adapter: math.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27075) · [vec3.h:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1012) · [LMX adapter: math.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27075)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_171dfead5822f570).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cross product](https://en.wikipedia.org/wiki/Cross_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_dot`](../../docs/core_catalog/bindings/math.lm2#L27177)

  vec3 dot product

  **Result:** dot product

  **Call shape [`glms_dot`](../../docs/core_catalog/bindings/math.lm2#L27177):**

  ```lm2
  math\linear\cglm\glms_dot(input_a input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this is just convenient wrapper

  </details>

  **Implementation in header:** [vec3.h:1029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1029) · [LMX adapter: math.lm2:27169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27169)

  Source: [vec3.h:1018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1018) · [LMX adapter: math.lm2:27169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27169) · [vec3.h:1029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1029) · [LMX adapter: math.lm2:27169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27169)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_30ae0ea4f7fa0edb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Dot product](https://en.wikipedia.org/wiki/Dot_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_normalize`](../../docs/core_catalog/bindings/math.lm2#L27622)

  normalize vec3 and store result in same vec

  **Result:** normalized vector

  **Call shape [`glms_normalize`](../../docs/core_catalog/bindings/math.lm2#L27622):**

  ```lm2
  math\linear\cglm\glms_normalize(input_v)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this is just convenient wrapper

  </details>

  **Implementation in header:** [vec3.h:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1043) · [LMX adapter: math.lm2:27615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27615)

  Source: [vec3.h:1033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1033) · [LMX adapter: math.lm2:27615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27615) · [vec3.h:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1043) · [LMX adapter: math.lm2:27615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27615)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b91dd39bad6795c8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_perlin_vec3`](../../docs/core_catalog/bindings/math.lm2#L27601)

  Classic perlin noise

  **Result:** perlin noise value

  **Call shape [`glms_perlin_vec3`](../../docs/core_catalog/bindings/math.lm2#L27601):**

  ```lm2
  math\linear\cglm\glms_perlin_vec3(input_point)
  ```

  **Implementation in header:** [noise.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fnoise.h&lang=en#line-41) · [LMX adapter: math.lm2:27594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27594)

  Source: [noise.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fnoise.h&lang=en#line-33) · [LMX adapter: math.lm2:27594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27594) · [noise.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fnoise.h&lang=en#line-41) · [LMX adapter: math.lm2:27594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27594)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a4b46fc31a5dac65).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec3`](../../docs/core_catalog/bindings/math.lm2#L29063)

  init vec3 using vec4

  **Result:** destination

  **Call shape [`glms_vec3`](../../docs/core_catalog/bindings/math.lm2#L29063):**

  ```lm2
  math\linear\cglm\glms_vec3(input_v4)
  ```

  <a id="worked-capi_ee95f5079bdaa764"></a>
  **LMX example · `glms_vec3`**

  Collect the inputs of `glms_vec3` in one method description.

  ```lm2
  ReadGlmsVec3:
      math\linear\cglm\vec4s: v4
      return: math\linear\cglm\vec3s
      run:
          return: math\linear\cglm\glms_vec3(v4)
  ```

  Calling `run` yields a `vec3s` value that another method of the same input type can receive.

  **Implementation in header:** [vec3.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-121) · [LMX adapter: math.lm2:29056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29056)

  Source: [vec3.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-113) · [LMX adapter: math.lm2:29056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29056) · [vec3.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-121) · [LMX adapter: math.lm2:29056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29056)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ee95f5079bdaa764).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec3_`](../../docs/core_catalog/bindings/math.lm2#L8864)

  **Call shape [`glms_vec3_`](../../docs/core_catalog/bindings/math.lm2#L8864):**

  ```lm2
  math\linear\cglm\glms_vec3_(input_arg1)
  ```

  <details>
  <summary>Implementation in header — source variants (83)</summary>

  - [applesimd.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=en#line-118) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3-ext.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-56) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3-ext.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-70) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3-ext.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-84) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3-ext.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-96) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3-ext.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-107) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3-ext.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-119) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3-ext.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-131) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3-ext.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-142) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3-ext.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-153) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3-ext.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-165) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3-ext.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-177) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3-ext.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-189) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3-ext.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-203) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3-ext.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-217) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3-ext.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-231) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3-ext.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-245) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3-ext.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-260) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3-ext.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-276) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3-ext.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-292) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3-ext.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-307) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3-ext.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-319) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-136) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-153) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-168) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-181) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-197) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-214) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-227) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-247) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-266) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-279) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-294) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-309) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-324) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-339) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-354) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-369) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-384) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-399) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-416) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-432) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-448) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-464) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-480) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-496) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-512) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-528) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-544) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-560) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-576) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-592) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-605) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-618) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-631) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-645) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-660) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-676) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-690) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-710) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-725) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-740) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-755) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-770) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-783) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-796) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-811) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-825) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-841) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-858) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-876) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-894) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-912) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-927) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-943) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-959) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-977) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-995) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:1059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1059) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:1073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1073) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:1091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1091) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1106) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)
  - [vec3.h:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=en#line-1128) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)

  </details>

  Source: [applesimd.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=en#line-118) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857) · [applesimd.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=en#line-118) · [LMX adapter: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8857)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_eb0e0e52f27d13e2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec3_abs`](../../docs/core_catalog/bindings/math.lm2#L27627)

  **Call shape [`glms_vec3_abs`](../../docs/core_catalog/bindings/math.lm2#L27627):**

  ```lm2
  math\linear\cglm\glms_vec3_abs(input_v)
  ```

  **Implementation in header:** [vec3-ext.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-217) · [LMX adapter: math.lm2:27615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27615)

  Source: [vec3-ext.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-217) · [LMX adapter: math.lm2:27615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27615) · [vec3-ext.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=en#line-212) · [LMX adapter: math.lm2:27615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27615)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_457aef206fa9b61d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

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

- [`math\linear\glmc_vec4`](../../docs/core_catalog/bindings/math.lm2#L21248)

  DEPRECATED! use _copy, _ucopy versions

  **Call shape [`glmc_vec4`](../../docs/core_catalog/bindings/math.lm2#L21248):**

  ```lm2
  math\linear\cglm\glmc_vec4(input_v3 input_last input_dest)
  ```

  **C implementation:** [vec4.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-13)

  Source: [vec4.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-16) · [LMX adapter: math.lm2:21239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21239) · [vec4.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-27) · [LMX adapter: math.lm2:21239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21239)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7abc67b1d9d5bdfe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:27 (cglm: glmc_vec4)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-27) · [LMX adapter: math.lm2:21239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21239)

- [`math\linear\glmc_vec4_abs`](../../docs/core_catalog/bindings/math.lm2#L28409)

  **Call shape [`glmc_vec4_abs`](../../docs/core_catalog/bindings/math.lm2#L28409):**

  ```lm2
  math\linear\cglm\glmc_vec4_abs(input_v input_dest)
  ```

  **C implementation:** [vec4.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-399)

  Source: [vec4.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-297) · [LMX adapter: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28404) · [vec4.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-399)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b7a370573d7036a3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:297 (cglm: glmc_vec4_abs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-297) · [LMX adapter: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28404)

- [`math\linear\glmc_vec4_add`](../../docs/core_catalog/bindings/math.lm2#L27937)

  **Call shape [`glmc_vec4_add`](../../docs/core_catalog/bindings/math.lm2#L27937):**

  ```lm2
  math\linear\cglm\glmc_vec4_add(input_a input_b input_dest)
  ```

  **C implementation:** [vec4.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-91)

  Source: [vec4.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-79) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931) · [vec4.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-91)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_eb8f1c253eceeb05).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:79 (cglm: glmc_vec4_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-79) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931)

- [`math\linear\glmc_vec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L27944)

  **Call shape [`glmc_vec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L27944):**

  ```lm2
  math\linear\cglm\glmc_vec4_addadd(input_a input_b input_dest)
  ```

  **C implementation:** [vec4.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-145)

  Source: [vec4.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-115) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931) · [vec4.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-145)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_70b7c1060c9be319).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:115 (cglm: glmc_vec4_addadd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-115) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931)

- [`math\linear\glmc_vec4_adds`](../../docs/core_catalog/bindings/math.lm2#L23277)

  **Call shape [`glmc_vec4_adds`](../../docs/core_catalog/bindings/math.lm2#L23277):**

  ```lm2
  math\linear\cglm\glmc_vec4_adds(input_v input_s input_dest)
  ```

  **C implementation:** [vec4.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-97)

  Source: [vec4.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-83) · [LMX adapter: math.lm2:23269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23269) · [vec4.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-97)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a7bcb48e265017aa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:83 (cglm: glmc_vec4_adds)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-83) · [LMX adapter: math.lm2:23269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23269)

- [`math\linear\glmc_vec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L27951)

  **Call shape [`glmc_vec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L27951):**

  ```lm2
  math\linear\cglm\glmc_vec4_addsub(input_a input_b input_dest)
  ```

  **C implementation:** [vec4.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-187)

  Source: [vec4.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-143) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931) · [vec4.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-187)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0612415b6a0c0534).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:143 (cglm: glmc_vec4_addsub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-143) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931)

- [`math\linear\glmc_vec4_broadcast`](../../docs/core_catalog/bindings/math.lm2#L14650)

  **Call shape [`glmc_vec4_broadcast`](../../docs/core_catalog/bindings/math.lm2#L14650):**

  ```lm2
  math\linear\cglm\glmc_vec4_broadcast(input_val input_d)
  ```

  **C implementation:** [vec4.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-321)

  Source: [vec4.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-245) · [LMX adapter: math.lm2:14644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14644) · [vec4.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-321)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4a681f264ac3ddfe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:245 (cglm: glmc_vec4_broadcast)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-245) · [LMX adapter: math.lm2:14644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14644)

- [`math\linear\glmc_vec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L23201)

  **Call shape [`glmc_vec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L23201):**

  ```lm2
  math\linear\cglm\glmc_vec4_clamp(input_v input_minVal input_maxVal)
  ```

  **C implementation:** [vec4.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-253)

  Source: [vec4.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-187) · [LMX adapter: math.lm2:23194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23194) · [vec4.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-253)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_093785655921f3c1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:187 (cglm: glmc_vec4_clamp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-187) · [LMX adapter: math.lm2:23194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23194)

- [`math\linear\glmc_vec4_copy`](../../docs/core_catalog/bindings/math.lm2#L28415)

  **Call shape [`glmc_vec4_copy`](../../docs/core_catalog/bindings/math.lm2#L28415):**

  ```lm2
  math\linear\cglm\glmc_vec4_copy(input_v input_dest)
  ```

  **C implementation:** [vec4.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-37)

  Source: [vec4.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-43) · [LMX adapter: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28404) · [vec4.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bf94e7c58306287c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:43 (cglm: glmc_vec4_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-43) · [LMX adapter: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28404)

- [`math\linear\glmc_vec4_copy3`](../../docs/core_catalog/bindings/math.lm2#L23487)

  **Call shape [`glmc_vec4_copy3`](../../docs/core_catalog/bindings/math.lm2#L23487):**

  ```lm2
  math\linear\cglm\glmc_vec4_copy3(input_v input_dest)
  ```

  **C implementation:** [vec4.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-31)

  Source: [vec4.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-39) · [LMX adapter: math.lm2:23481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23481) · [vec4.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2a3a672e6225e5b1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:39 (cglm: glmc_vec4_copy3)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-39) · [LMX adapter: math.lm2:23481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23481)

- [`math\linear\glmc_vec4_cubic`](../../docs/core_catalog/bindings/math.lm2#L14633)

  **Call shape [`glmc_vec4_cubic`](../../docs/core_catalog/bindings/math.lm2#L14633):**

  ```lm2
  math\linear\cglm\glmc_vec4_cubic(input_s input_dest)
  ```

  **C implementation:** [vec4.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-301)

  Source: [vec4.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-231) · [LMX adapter: math.lm2:14627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14627) · [vec4.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-301)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_28ce63fe2b4eb443).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:231 (cglm: glmc_vec4_cubic)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-231) · [LMX adapter: math.lm2:14627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14627)

- [`math\linear\glmc_vec4_distance`](../../docs/core_catalog/bindings/math.lm2#L28191)

  **Call shape [`glmc_vec4_distance`](../../docs/core_catalog/bindings/math.lm2#L28191):**

  ```lm2
  math\linear\cglm\glmc_vec4_distance(input_a input_b)
  ```

  **C implementation:** [vec4.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-229)

  Source: [vec4.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-171) · [LMX adapter: math.lm2:28185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28185) · [vec4.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-229)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6b8660890fe1ebab).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:171 (cglm: glmc_vec4_distance)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-171) · [LMX adapter: math.lm2:28185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28185)

- [`math\linear\glmc_vec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L28197)

  **Call shape [`glmc_vec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L28197):**

  ```lm2
  math\linear\cglm\glmc_vec4_distance2(input_a input_b)
  ```

  **C implementation:** [vec4.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-235)

  Source: [vec4.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-175) · [LMX adapter: math.lm2:28185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28185) · [vec4.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-235)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_654da458de57a833).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:175 (cglm: glmc_vec4_distance2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-175) · [LMX adapter: math.lm2:28185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28185)

- [`math\linear\glmc_vec4_div`](../../docs/core_catalog/bindings/math.lm2#L27958)

  **Call shape [`glmc_vec4_div`](../../docs/core_catalog/bindings/math.lm2#L27958):**

  ```lm2
  math\linear\cglm\glmc_vec4_div(input_a input_b input_dest)
  ```

  **C implementation:** [vec4.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-133)

  Source: [vec4.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-107) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931) · [vec4.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-133)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_872bf3768b6ef37a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:107 (cglm: glmc_vec4_div)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-107) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931)

- [`math\linear\glmc_vec4_divs`](../../docs/core_catalog/bindings/math.lm2#L23284)

  **Call shape [`glmc_vec4_divs`](../../docs/core_catalog/bindings/math.lm2#L23284):**

  ```lm2
  math\linear\cglm\glmc_vec4_divs(input_v input_s input_dest)
  ```

  **C implementation:** [vec4.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-139)

  Source: [vec4.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-111) · [LMX adapter: math.lm2:23269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23269) · [vec4.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-139)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1c63d790a8e8c865).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:111 (cglm: glmc_vec4_divs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-111) · [LMX adapter: math.lm2:23269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23269)

- [`math\linear\glmc_vec4_dot`](../../docs/core_catalog/bindings/math.lm2#L28203)

  **Call shape [`glmc_vec4_dot`](../../docs/core_catalog/bindings/math.lm2#L28203):**

  ```lm2
  math\linear\cglm\glmc_vec4_dot(input_a input_b)
  ```

  **C implementation:** [vec4.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-49)

  Source: [vec4.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-51) · [LMX adapter: math.lm2:28185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28185) · [vec4.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_47a0e10dffdf4d3f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Dot product](https://en.wikipedia.org/wiki/Dot_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:51 (cglm: glmc_vec4_dot)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-51) · [LMX adapter: math.lm2:28185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28185)

- [`math\linear\glmc_vec4_eq`](../../docs/core_catalog/bindings/math.lm2#L23166)

  **Call shape [`glmc_vec4_eq`](../../docs/core_catalog/bindings/math.lm2#L23166):**

  ```lm2
  math\linear\cglm\glmc_vec4_eq(input_v input_val)
  ```

  **C implementation:** [vec4.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-333)

  Source: [vec4.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-253) · [LMX adapter: math.lm2:23159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23159) · [vec4.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-333)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9247743fad1448da).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:253 (cglm: glmc_vec4_eq)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-253) · [LMX adapter: math.lm2:23159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23159)

- [`math\linear\glmc_vec4_eq_all`](../../docs/core_catalog/bindings/math.lm2#L28664)

  **Call shape [`glmc_vec4_eq_all`](../../docs/core_catalog/bindings/math.lm2#L28664):**

  ```lm2
  math\linear\cglm\glmc_vec4_eq_all(input_v)
  ```

  **C implementation:** [vec4.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-345)

  Source: [vec4.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-261) · [LMX adapter: math.lm2:28659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28659) · [vec4.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-345)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_df679d6c7ca2af79).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:261 (cglm: glmc_vec4_eq_all)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-261) · [LMX adapter: math.lm2:28659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28659)

- [`math\linear\glmc_vec4_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L23172)

  **Call shape [`glmc_vec4_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L23172):**

  ```lm2
  math\linear\cglm\glmc_vec4_eq_eps(input_v input_val)
  ```

  **C implementation:** [vec4.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-339)

  Source: [vec4.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-257) · [LMX adapter: math.lm2:23159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23159) · [vec4.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-339)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_de05b05dd4737db1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:257 (cglm: glmc_vec4_eq_eps)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-257) · [LMX adapter: math.lm2:23159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23159)

- [`math\linear\glmc_vec4_eqv`](../../docs/core_catalog/bindings/math.lm2#L28237)

  **Call shape [`glmc_vec4_eqv`](../../docs/core_catalog/bindings/math.lm2#L28237):**

  ```lm2
  math\linear\cglm\glmc_vec4_eqv(input_a input_b)
  ```

  **C implementation:** [vec4.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-351)

  Source: [vec4.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-265) · [LMX adapter: math.lm2:28231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28231) · [vec4.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-351)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_753ce1edf96f2be2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:265 (cglm: glmc_vec4_eqv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-265) · [LMX adapter: math.lm2:28231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28231)

- [`math\linear\glmc_vec4_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L28243)

  **Call shape [`glmc_vec4_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L28243):**

  ```lm2
  math\linear\cglm\glmc_vec4_eqv_eps(input_a input_b)
  ```

  **C implementation:** [vec4.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-357)

  Source: [vec4.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-269) · [LMX adapter: math.lm2:28231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28231) · [vec4.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-357)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3c0d13c571132bfa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:269 (cglm: glmc_vec4_eqv_eps)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-269) · [LMX adapter: math.lm2:28231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28231)

- [`math\linear\glmc_vec4_fill`](../../docs/core_catalog/bindings/math.lm2#L23182)

  **Call shape [`glmc_vec4_fill`](../../docs/core_catalog/bindings/math.lm2#L23182):**

  ```lm2
  math\linear\cglm\glmc_vec4_fill(input_v input_val)
  ```

  **C implementation:** [vec4.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-327)

  Source: [vec4.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-249) · [LMX adapter: math.lm2:23176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23176) · [vec4.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-327)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7ac50038683f8e7b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:249 (cglm: glmc_vec4_fill)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-249) · [LMX adapter: math.lm2:23176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23176)

- [`math\linear\glmc_vec4_floor`](../../docs/core_catalog/bindings/math.lm2#L28421)

  **Call shape [`glmc_vec4_floor`](../../docs/core_catalog/bindings/math.lm2#L28421):**

  ```lm2
  math\linear\cglm\glmc_vec4_floor(input_v input_dest)
  ```

  **C implementation:** [vec4.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-411)

  Source: [vec4.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-305) · [LMX adapter: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28404) · [vec4.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-411)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7ef7e7102f70738d).

  **Further reading:** [DevDocs: floor (related C operation)](https://devdocs.io/c/numeric/math/floor) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:305 (cglm: glmc_vec4_floor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-305) · [LMX adapter: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28404)

- [`math\linear\glmc_vec4_fract`](../../docs/core_catalog/bindings/math.lm2#L28427)

  **Call shape [`glmc_vec4_fract`](../../docs/core_catalog/bindings/math.lm2#L28427):**

  ```lm2
  math\linear\cglm\glmc_vec4_fract(input_v input_dest)
  ```

  **C implementation:** [vec4.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-405)

  Source: [vec4.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-301) · [LMX adapter: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28404) · [vec4.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-405)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d05777e907140571).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:301 (cglm: glmc_vec4_fract)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-301) · [LMX adapter: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28404)

- [`math\linear\glmc_vec4_hadd`](../../docs/core_catalog/bindings/math.lm2#L28575)

  **Call shape [`glmc_vec4_hadd`](../../docs/core_catalog/bindings/math.lm2#L28575):**

  ```lm2
  math\linear\cglm\glmc_vec4_hadd(input_v)
  ```

  **C implementation:** [vec4.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-435)

  Source: [vec4.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-321) · [LMX adapter: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28570) · [vec4.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-435)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_383f8d715e9ae223).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:321 (cglm: glmc_vec4_hadd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-321) · [LMX adapter: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28570)

- [`math\linear\glmc_vec4_isinf`](../../docs/core_catalog/bindings/math.lm2#L28669)

  **Call shape [`glmc_vec4_isinf`](../../docs/core_catalog/bindings/math.lm2#L28669):**

  ```lm2
  math\linear\cglm\glmc_vec4_isinf(input_v)
  ```

  **C implementation:** [vec4.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-381)

  Source: [vec4.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-285) · [LMX adapter: math.lm2:28659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28659) · [vec4.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8e084092172a529c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:285 (cglm: glmc_vec4_isinf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-285) · [LMX adapter: math.lm2:28659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28659)

- [`math\linear\glmc_vec4_isnan`](../../docs/core_catalog/bindings/math.lm2#L28674)

  **Call shape [`glmc_vec4_isnan`](../../docs/core_catalog/bindings/math.lm2#L28674):**

  ```lm2
  math\linear\cglm\glmc_vec4_isnan(input_v)
  ```

  **C implementation:** [vec4.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-375)

  Source: [vec4.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-281) · [LMX adapter: math.lm2:28659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28659) · [vec4.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-375)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e57b22321bd2fbda).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:281 (cglm: glmc_vec4_isnan)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-281) · [LMX adapter: math.lm2:28659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28659)

- [`math\linear\glmc_vec4_isvalid`](../../docs/core_catalog/bindings/math.lm2#L28679)

  **Call shape [`glmc_vec4_isvalid`](../../docs/core_catalog/bindings/math.lm2#L28679):**

  ```lm2
  math\linear\cglm\glmc_vec4_isvalid(input_v)
  ```

  <a id="worked-capi_d60e330e61617168"></a>
  **LMX example · `glmc_vec4_isvalid`**

  Record the answer from `glmc_vec4_isvalid` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := math\linear\cglm\glmc_vec4_isvalid(v)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [vec4.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-387)

  Source: [vec4.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-289) · [LMX adapter: math.lm2:28659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28659) · [vec4.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-387)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d60e330e61617168).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:289 (cglm: glmc_vec4_isvalid)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-289) · [LMX adapter: math.lm2:28659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28659)

- [`math\linear\glmc_vec4_lerp`](../../docs/core_catalog/bindings/math.lm2#L23501)

  **Call shape [`glmc_vec4_lerp`](../../docs/core_catalog/bindings/math.lm2#L23501):**

  ```lm2
  math\linear\cglm\glmc_vec4_lerp(input_from input_to input_t input_dest)
  ```

  **C implementation:** [vec4.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-259)

  Source: [vec4.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-191) · [LMX adapter: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23492) · [vec4.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-259)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a5761f866583cb62).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:191 (cglm: glmc_vec4_lerp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-191) · [LMX adapter: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23492)

- [`math\linear\glmc_vec4_lerpc`](../../docs/core_catalog/bindings/math.lm2#L23509)

  **Call shape [`glmc_vec4_lerpc`](../../docs/core_catalog/bindings/math.lm2#L23509):**

  ```lm2
  math\linear\cglm\glmc_vec4_lerpc(input_from input_to input_t input_dest)
  ```

  **C implementation:** [vec4.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-265)

  Source: [vec4.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-195) · [LMX adapter: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23492) · [vec4.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-265)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3580faa2788ad989).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:195 (cglm: glmc_vec4_lerpc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-195) · [LMX adapter: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23492)

- [`math\linear\glmc_vec4_make`](../../docs/core_catalog/bindings/math.lm2#L13585)

  **Call shape [`glmc_vec4_make`](../../docs/core_catalog/bindings/math.lm2#L13585):**

  ```lm2
  math\linear\cglm\glmc_vec4_make(input_src input_dest)
  ```

  **C implementation:** [vec4.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-447)

  Source: [vec4.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-329) · [LMX adapter: math.lm2:13579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13579) · [vec4.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-447)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_da30287bc14efbf0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:329 (cglm: glmc_vec4_make)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-329) · [LMX adapter: math.lm2:13579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13579)

- [`math\linear\glmc_vec4_max`](../../docs/core_catalog/bindings/math.lm2#L28580)

  **Call shape [`glmc_vec4_max`](../../docs/core_catalog/bindings/math.lm2#L28580):**

  ```lm2
  math\linear\cglm\glmc_vec4_max(input_v)
  ```

  **C implementation:** [vec4.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-363)

  Source: [vec4.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-273) · [LMX adapter: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28570) · [vec4.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-363)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_35c9f5a8e265324c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:273 (cglm: glmc_vec4_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-273) · [LMX adapter: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28570)

- [`math\linear\glmc_vec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L27965)

  **Call shape [`glmc_vec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L27965):**

  ```lm2
  math\linear\cglm\glmc_vec4_maxadd(input_a input_b input_dest)
  ```

  **C implementation:** [vec4.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-169)

  Source: [vec4.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-131) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931) · [vec4.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-169)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dedafefc066bc40f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:131 (cglm: glmc_vec4_maxadd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-131) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931)

- [`math\linear\glmc_vec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L27972)

  **Call shape [`glmc_vec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L27972):**

  ```lm2
  math\linear\cglm\glmc_vec4_maxsub(input_a input_b input_dest)
  ```

  **C implementation:** [vec4.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-205)

  Source: [vec4.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-155) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931) · [vec4.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-205)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_89511c50fdec2535).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:155 (cglm: glmc_vec4_maxsub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-155) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931)

- [`math\linear\glmc_vec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L27979)

  **Call shape [`glmc_vec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L27979):**

  ```lm2
  math\linear\cglm\glmc_vec4_maxv(input_a input_b input_dest)
  ```

  **C implementation:** [vec4.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-241)

  Source: [vec4.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-179) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931) · [vec4.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-241)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_28ff990343845ef3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:179 (cglm: glmc_vec4_maxv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-179) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931)

- [`math\linear\glmc_vec4_min`](../../docs/core_catalog/bindings/math.lm2#L28585)

  **Call shape [`glmc_vec4_min`](../../docs/core_catalog/bindings/math.lm2#L28585):**

  ```lm2
  math\linear\cglm\glmc_vec4_min(input_v)
  ```

  **C implementation:** [vec4.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-369)

  Source: [vec4.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-277) · [LMX adapter: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28570) · [vec4.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-369)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e9b62fdebe0beda5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:277 (cglm: glmc_vec4_min)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-277) · [LMX adapter: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28570)

- [`math\linear\glmc_vec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L27986)

  **Call shape [`glmc_vec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L27986):**

  ```lm2
  math\linear\cglm\glmc_vec4_minadd(input_a input_b input_dest)
  ```

  **C implementation:** [vec4.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-175)

  Source: [vec4.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-135) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931) · [vec4.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-175)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3beffdc7eb6e4e12).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:135 (cglm: glmc_vec4_minadd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-135) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931)

- [`math\linear\glmc_vec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L27993)

  **Call shape [`glmc_vec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L27993):**

  ```lm2
  math\linear\cglm\glmc_vec4_minsub(input_a input_b input_dest)
  ```

  **C implementation:** [vec4.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-211)

  Source: [vec4.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-159) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931) · [vec4.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-211)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4b9d64131fcd64f3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:159 (cglm: glmc_vec4_minsub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-159) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931)

- [`math\linear\glmc_vec4_minv`](../../docs/core_catalog/bindings/math.lm2#L28000)

  **Call shape [`glmc_vec4_minv`](../../docs/core_catalog/bindings/math.lm2#L28000):**

  ```lm2
  math\linear\cglm\glmc_vec4_minv(input_a input_b input_dest)
  ```

  **C implementation:** [vec4.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-247)

  Source: [vec4.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-183) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931) · [vec4.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-247)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_13293f96e3f00005).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:183 (cglm: glmc_vec4_minv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-183) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931)

- [`math\linear\glmc_vec4_mix`](../../docs/core_catalog/bindings/math.lm2#L23517)

  **Call shape [`glmc_vec4_mix`](../../docs/core_catalog/bindings/math.lm2#L23517):**

  ```lm2
  math\linear\cglm\glmc_vec4_mix(input_from input_to input_t input_dest)
  ```

  **Implementation in header:** [vec4.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-199) · [LMX adapter: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23492)

  Source: [vec4.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-199) · [LMX adapter: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23492) · [vec4.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-199) · [LMX adapter: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23492)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0e7755162fbe26d7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:199 (cglm: glmc_vec4_mix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-199) · [LMX adapter: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23492)

- [`math\linear\glmc_vec4_mixc`](../../docs/core_catalog/bindings/math.lm2#L23525)

  **Call shape [`glmc_vec4_mixc`](../../docs/core_catalog/bindings/math.lm2#L23525):**

  ```lm2
  math\linear\cglm\glmc_vec4_mixc(input_from input_to input_t input_dest)
  ```

  **Implementation in header:** [vec4.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-205) · [LMX adapter: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23492)

  Source: [vec4.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-205) · [LMX adapter: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23492) · [vec4.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-205) · [LMX adapter: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23492)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9daeeaef6d273018).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:205 (cglm: glmc_vec4_mixc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-205) · [LMX adapter: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23492)

- [`math\linear\glmc_vec4_mods`](../../docs/core_catalog/bindings/math.lm2#L23291)

  **Call shape [`glmc_vec4_mods`](../../docs/core_catalog/bindings/math.lm2#L23291):**

  ```lm2
  math\linear\cglm\glmc_vec4_mods(input_v input_s input_dest)
  ```

  **C implementation:** [vec4.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-417)

  Source: [vec4.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-309) · [LMX adapter: math.lm2:23269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23269) · [vec4.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-417)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ec50f2ab641d64cb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:309 (cglm: glmc_vec4_mods)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-309) · [LMX adapter: math.lm2:23269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23269)

- [`math\linear\glmc_vec4_mul`](../../docs/core_catalog/bindings/math.lm2#L28269)

  **Call shape [`glmc_vec4_mul`](../../docs/core_catalog/bindings/math.lm2#L28269):**

  ```lm2
  math\linear\cglm\glmc_vec4_mul(input_a input_b input_d)
  ```

  **C implementation:** [vec4.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-115)

  Source: [vec4.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-95) · [LMX adapter: math.lm2:28263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28263) · [vec4.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-115)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ff313e58121f2b77).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:95 (cglm: glmc_vec4_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-95) · [LMX adapter: math.lm2:28263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28263)

- [`math\linear\glmc_vec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L28007)

  **Call shape [`glmc_vec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L28007):**

  ```lm2
  math\linear\cglm\glmc_vec4_muladd(input_a input_b input_dest)
  ```

  **C implementation:** [vec4.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-157)

  Source: [vec4.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-123) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931) · [vec4.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-157)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fa1221f6b1a4a580).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:123 (cglm: glmc_vec4_muladd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-123) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931)

- [`math\linear\glmc_vec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L23222)

  **Call shape [`glmc_vec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L23222):**

  ```lm2
  math\linear\cglm\glmc_vec4_muladds(input_a input_s input_dest)
  ```

  **C implementation:** [vec4.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-163)

  Source: [vec4.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-127) · [LMX adapter: math.lm2:23214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23214) · [vec4.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-163)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fe7346e73a5dd8d9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:127 (cglm: glmc_vec4_muladds)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-127) · [LMX adapter: math.lm2:23214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23214)

- [`math\linear\glmc_vec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L28014)

  **Call shape [`glmc_vec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L28014):**

  ```lm2
  math\linear\cglm\glmc_vec4_mulsub(input_a input_b input_dest)
  ```

  **C implementation:** [vec4.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-193)

  Source: [vec4.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-147) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931) · [vec4.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-193)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7170537208da2085).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:147 (cglm: glmc_vec4_mulsub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-147) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931)

- [`math\linear\glmc_vec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L23229)

  **Call shape [`glmc_vec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L23229):**

  ```lm2
  math\linear\cglm\glmc_vec4_mulsubs(input_a input_s input_dest)
  ```

  **C implementation:** [vec4.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-199)

  Source: [vec4.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-151) · [LMX adapter: math.lm2:23214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23214) · [vec4.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-199)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ee3531dbdafa897f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:151 (cglm: glmc_vec4_mulsubs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-151) · [LMX adapter: math.lm2:23214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23214)

- [`math\linear\glmc_vec4_mulv`](../../docs/core_catalog/bindings/math.lm2#L28277)

  ext

  **Call shape [`glmc_vec4_mulv`](../../docs/core_catalog/bindings/math.lm2#L28277):**

  ```lm2
  math\linear\cglm\glmc_vec4_mulv(input_a input_b input_d)
  ```

  **C implementation:** [vec4.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-315)

  Source: [vec4.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-311) · [vec4.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-237) · [LMX adapter: math.lm2:28263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28263)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7b3d811911805cba).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:241 (cglm: glmc_vec4_mulv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-241) · [LMX adapter: math.lm2:28263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28263)

- [`math\linear\glmc_vec4_negate`](../../docs/core_catalog/bindings/math.lm2#L28698)

  **Call shape [`glmc_vec4_negate`](../../docs/core_catalog/bindings/math.lm2#L28698):**

  ```lm2
  math\linear\cglm\glmc_vec4_negate(input_v)
  ```

  **C implementation:** [vec4.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-217)

  Source: [vec4.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-163) · [LMX adapter: math.lm2:28694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28694) · [vec4.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-217)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_062589d4f16cfa65).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:163 (cglm: glmc_vec4_negate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-163) · [LMX adapter: math.lm2:28694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28694)

- [`math\linear\glmc_vec4_negate_to`](../../docs/core_catalog/bindings/math.lm2#L28433)

  **Call shape [`glmc_vec4_negate_to`](../../docs/core_catalog/bindings/math.lm2#L28433):**

  ```lm2
  math\linear\cglm\glmc_vec4_negate_to(input_v input_dest)
  ```

  **C implementation:** [vec4.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-223)

  Source: [vec4.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-167) · [LMX adapter: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28404) · [vec4.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-223)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c1d342b731dd817d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:167 (cglm: glmc_vec4_negate_to)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-167) · [LMX adapter: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28404)

- [`math\linear\glmc_vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L28590)

  **Call shape [`glmc_vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L28590):**

  ```lm2
  math\linear\cglm\glmc_vec4_norm(input_v)
  ```

  **C implementation:** [vec4.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-55)

  Source: [vec4.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-55) · [LMX adapter: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28570) · [vec4.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-55)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8bf9eddad400e29a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:55 (cglm: glmc_vec4_norm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-55) · [LMX adapter: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28570)

- [`math\linear\glmc_vec4_norm2`](../../docs/core_catalog/bindings/math.lm2#L28595)

  **Call shape [`glmc_vec4_norm2`](../../docs/core_catalog/bindings/math.lm2#L28595):**

  ```lm2
  math\linear\cglm\glmc_vec4_norm2(input_v)
  ```

  **C implementation:** [vec4.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-73)

  Source: [vec4.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-59) · [LMX adapter: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28570) · [vec4.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-73)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_185c16506eb04bec).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:59 (cglm: glmc_vec4_norm2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-59) · [LMX adapter: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28570)

- [`math\linear\glmc_vec4_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L28600)

  **Call shape [`glmc_vec4_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L28600):**

  ```lm2
  math\linear\cglm\glmc_vec4_norm_inf(input_v)
  ```

  **C implementation:** [vec4.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-85)

  Source: [vec4.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-67) · [LMX adapter: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28570) · [vec4.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-85)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fd6c26a8b2f52a89).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:67 (cglm: glmc_vec4_norm_inf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-67) · [LMX adapter: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28570)

- [`math\linear\glmc_vec4_norm_one`](../../docs/core_catalog/bindings/math.lm2#L28605)

  **Call shape [`glmc_vec4_norm_one`](../../docs/core_catalog/bindings/math.lm2#L28605):**

  ```lm2
  math\linear\cglm\glmc_vec4_norm_one(input_v)
  ```

  **C implementation:** [vec4.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-79)

  Source: [vec4.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-63) · [LMX adapter: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28570) · [vec4.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-79)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5c95d9efc60a1e33).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:63 (cglm: glmc_vec4_norm_one)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-63) · [LMX adapter: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28570)

- [`math\linear\glmc_vec4_normalize`](../../docs/core_catalog/bindings/math.lm2#L28703)

  **Call shape [`glmc_vec4_normalize`](../../docs/core_catalog/bindings/math.lm2#L28703):**

  ```lm2
  math\linear\cglm\glmc_vec4_normalize(input_v)
  ```

  **C implementation:** [vec4.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-67)

  Source: [vec4.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-75) · [LMX adapter: math.lm2:28694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28694) · [vec4.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-67)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e2bd0d138650146d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:75 (cglm: glmc_vec4_normalize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-75) · [LMX adapter: math.lm2:28694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28694)

- [`math\linear\glmc_vec4_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L28439)

  **Call shape [`glmc_vec4_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L28439):**

  ```lm2
  math\linear\cglm\glmc_vec4_normalize_to(input_v input_dest)
  ```

  **C implementation:** [vec4.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-61)

  Source: [vec4.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-71) · [LMX adapter: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28404) · [vec4.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-61)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bd7bb17ff8a315d9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:71 (cglm: glmc_vec4_normalize_to)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-71) · [LMX adapter: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28404)

- [`math\linear\glmc_vec4_one`](../../docs/core_catalog/bindings/math.lm2#L28708)

  **Call shape [`glmc_vec4_one`](../../docs/core_catalog/bindings/math.lm2#L28708):**

  ```lm2
  math\linear\cglm\glmc_vec4_one(input_v)
  ```

  **C implementation:** [vec4.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-25)

  Source: [vec4.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-35) · [LMX adapter: math.lm2:28694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28694) · [vec4.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_10a25949cc0b395b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:35 (cglm: glmc_vec4_one)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-35) · [LMX adapter: math.lm2:28694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28694)

- [`math\linear\glmc_vec4_print`](../../docs/core_catalog/bindings/math.lm2#L23129)

  **Call shape [`glmc_vec4_print`](../../docs/core_catalog/bindings/math.lm2#L23129):**

  ```lm2
  math\linear\cglm\glmc_vec4_print(input_vec input_ostream)
  ```

  **C implementation:** [io.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fio.c&lang=en#line-29)

  Source: [io.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fio.h&lang=en#line-30) · [LMX adapter: math.lm2:23123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23123) · [io.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fio.h&lang=en#line-30) · [LMX adapter: math.lm2:23123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23123)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_01817173fa9dc0d3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L28530)

  **Call shape [`glmc_vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L28530):**

  ```lm2
  math\linear\cglm\glmc_vec4_reflect(input_v input_n input_dest)
  ```

  **C implementation:** [vec4.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-453)

  Source: [vec4.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-333) · [LMX adapter: math.lm2:28524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28524) · [vec4.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-453)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5a065f13e1bd52d5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:333 (cglm: glmc_vec4_reflect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-333) · [LMX adapter: math.lm2:28524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28524)

- [`math\linear\glmc_vec4_refract`](../../docs/core_catalog/bindings/math.lm2#L23625)

  **Call shape [`glmc_vec4_refract`](../../docs/core_catalog/bindings/math.lm2#L23625):**

  ```lm2
  math\linear\cglm\glmc_vec4_refract(input_v input_n input_eta input_dest)
  ```

  **C implementation:** [vec4.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-459)

  Source: [vec4.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-337) · [LMX adapter: math.lm2:23615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23615) · [vec4.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-459)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_579c21bfb3b70999).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:337 (cglm: glmc_vec4_refract)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-337) · [LMX adapter: math.lm2:23615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23615)

- [`math\linear\glmc_vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L23298)

  **Call shape [`glmc_vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L23298):**

  ```lm2
  math\linear\cglm\glmc_vec4_scale(input_v input_s input_dest)
  ```

  **C implementation:** [vec4.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-121)

  Source: [vec4.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-99) · [LMX adapter: math.lm2:23269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23269) · [vec4.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-121)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4e2ab882f79caca6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:99 (cglm: glmc_vec4_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-99) · [LMX adapter: math.lm2:23269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23269)

- [`math\linear\glmc_vec4_scale_as`](../../docs/core_catalog/bindings/math.lm2#L23305)

  **Call shape [`glmc_vec4_scale_as`](../../docs/core_catalog/bindings/math.lm2#L23305):**

  ```lm2
  math\linear\cglm\glmc_vec4_scale_as(input_v input_s input_dest)
  ```

  **C implementation:** [vec4.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-127)

  Source: [vec4.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-103) · [LMX adapter: math.lm2:23269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23269) · [vec4.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-127)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e1686c00d6674e51).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:103 (cglm: glmc_vec4_scale_as)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-103) · [LMX adapter: math.lm2:23269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23269)

- [`math\linear\glmc_vec4_sign`](../../docs/core_catalog/bindings/math.lm2#L28445)

  **Call shape [`glmc_vec4_sign`](../../docs/core_catalog/bindings/math.lm2#L28445):**

  ```lm2
  math\linear\cglm\glmc_vec4_sign(input_v input_dest)
  ```

  **C implementation:** [vec4.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-393)

  Source: [vec4.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-293) · [LMX adapter: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28404) · [vec4.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-293) · [LMX adapter: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28404)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_97709c87fb4bc107).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:293 (cglm: glmc_vec4_sign)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-293) · [LMX adapter: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28404)

- [`math\linear\glmc_vec4_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L23533)

  **Call shape [`glmc_vec4_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L23533):**

  ```lm2
  math\linear\cglm\glmc_vec4_smoothinterp(input_from input_to input_t input_dest)
  ```

  **C implementation:** [vec4.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-289)

  Source: [vec4.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-223) · [LMX adapter: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23492) · [vec4.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-289)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a4b49599ccaa9800).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:223 (cglm: glmc_vec4_smoothinterp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-223) · [LMX adapter: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23492)

- [`math\linear\glmc_vec4_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L23541)

  **Call shape [`glmc_vec4_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L23541):**

  ```lm2
  math\linear\cglm\glmc_vec4_smoothinterpc(input_from input_to input_t input_dest)
  ```

  **C implementation:** [vec4.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-295)

  Source: [vec4.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-227) · [LMX adapter: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23492) · [vec4.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-295)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_20561a6fb5eb230f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:227 (cglm: glmc_vec4_smoothinterpc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-227) · [LMX adapter: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23492)

- [`math\linear\glmc_vec4_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L28288)

  **Call shape [`glmc_vec4_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L28288):**

  ```lm2
  math\linear\cglm\glmc_vec4_smoothstep(input_edge0 input_edge1 input_x input_dest)
  ```

  **C implementation:** [vec4.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-283)

  Source: [vec4.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-219) · [LMX adapter: math.lm2:28281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28281) · [vec4.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-283)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1641ef5cb9b02d10).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:219 (cglm: glmc_vec4_smoothstep)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-219) · [LMX adapter: math.lm2:28281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28281)

- [`math\linear\glmc_vec4_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L14194)

  **Call shape [`glmc_vec4_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L14194):**

  ```lm2
  math\linear\cglm\glmc_vec4_smoothstep_uni(input_edge0 input_edge1 input_x input_dest)
  ```

  **C implementation:** [vec4.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-277)

  Source: [vec4.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-215) · [LMX adapter: math.lm2:14186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14186) · [vec4.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-277)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d50d945646880e16).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:215 (cglm: glmc_vec4_smoothstep_uni)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-215) · [LMX adapter: math.lm2:14186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14186)

- [`math\linear\glmc_vec4_sqrt`](../../docs/core_catalog/bindings/math.lm2#L28451)

  **Call shape [`glmc_vec4_sqrt`](../../docs/core_catalog/bindings/math.lm2#L28451):**

  ```lm2
  math\linear\cglm\glmc_vec4_sqrt(input_v input_dest)
  ```

  **C implementation:** [vec4.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-441)

  Source: [vec4.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-325) · [LMX adapter: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28404) · [vec4.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-441)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b810d97b29be37d3).

  **Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:325 (cglm: glmc_vec4_sqrt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-325) · [LMX adapter: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28404)

- [`math\linear\glmc_vec4_step`](../../docs/core_catalog/bindings/math.lm2#L28307)

  **Call shape [`glmc_vec4_step`](../../docs/core_catalog/bindings/math.lm2#L28307):**

  ```lm2
  math\linear\cglm\glmc_vec4_step(input_edge input_x input_dest)
  ```

  **C implementation:** [vec4.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-271)

  Source: [vec4.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-211) · [LMX adapter: math.lm2:28301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28301) · [vec4.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-271)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4657ec759c1b2d8b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:211 (cglm: glmc_vec4_step)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-211) · [LMX adapter: math.lm2:28301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28301)

- [`math\linear\glmc_vec4_stepr`](../../docs/core_catalog/bindings/math.lm2#L23257)

  **Call shape [`glmc_vec4_stepr`](../../docs/core_catalog/bindings/math.lm2#L23257):**

  ```lm2
  math\linear\cglm\glmc_vec4_stepr(input_edge input_x input_dest)
  ```

  **C implementation:** [vec4.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-429)

  Source: [vec4.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-317) · [LMX adapter: math.lm2:23249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23249) · [vec4.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-429)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a55f284599e472cf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:317 (cglm: glmc_vec4_stepr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-317) · [LMX adapter: math.lm2:23249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23249)

- [`math\linear\glmc_vec4_steps`](../../docs/core_catalog/bindings/math.lm2#L14669)

  **Call shape [`glmc_vec4_steps`](../../docs/core_catalog/bindings/math.lm2#L14669):**

  ```lm2
  math\linear\cglm\glmc_vec4_steps(input_edge input_x input_dest)
  ```

  **C implementation:** [vec4.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-423)

  Source: [vec4.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-313) · [LMX adapter: math.lm2:14662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14662) · [vec4.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-423)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_31b299ade369b05f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:313 (cglm: glmc_vec4_steps)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-313) · [LMX adapter: math.lm2:14662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14662)

- [`math\linear\glmc_vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L28021)

  **Call shape [`glmc_vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L28021):**

  ```lm2
  math\linear\cglm\glmc_vec4_sub(input_a input_b input_dest)
  ```

  **C implementation:** [vec4.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-103)

  Source: [vec4.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-87) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931) · [vec4.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-103)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_06647fe36487f62e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:87 (cglm: glmc_vec4_sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-87) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931)

- [`math\linear\glmc_vec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L28028)

  **Call shape [`glmc_vec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L28028):**

  ```lm2
  math\linear\cglm\glmc_vec4_subadd(input_a input_b input_dest)
  ```

  **C implementation:** [vec4.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-151)

  Source: [vec4.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-119) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931) · [vec4.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-151)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a0e3bd7d530605da).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:119 (cglm: glmc_vec4_subadd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-119) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931)

- [`math\linear\glmc_vec4_subs`](../../docs/core_catalog/bindings/math.lm2#L23312)

  **Call shape [`glmc_vec4_subs`](../../docs/core_catalog/bindings/math.lm2#L23312):**

  ```lm2
  math\linear\cglm\glmc_vec4_subs(input_v input_s input_dest)
  ```

  **C implementation:** [vec4.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-109)

  Source: [vec4.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-91) · [LMX adapter: math.lm2:23269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23269) · [vec4.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-109)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_263acc641d3bf3ca).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:91 (cglm: glmc_vec4_subs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-91) · [LMX adapter: math.lm2:23269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23269)

- [`math\linear\glmc_vec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L28035)

  **Call shape [`glmc_vec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L28035):**

  ```lm2
  math\linear\cglm\glmc_vec4_subsub(input_a input_b input_dest)
  ```

  **C implementation:** [vec4.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-181)

  Source: [vec4.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-139) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931) · [vec4.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-181)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cab26d2e4f219397).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:139 (cglm: glmc_vec4_subsub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-139) · [LMX adapter: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27931)

- [`math\linear\glmc_vec4_swap`](../../docs/core_catalog/bindings/math.lm2#L28252)

  **Call shape [`glmc_vec4_swap`](../../docs/core_catalog/bindings/math.lm2#L28252):**

  ```lm2
  math\linear\cglm\glmc_vec4_swap(input_a input_b)
  ```

  **C implementation:** [vec4.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-465)

  Source: [vec4.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-341) · [LMX adapter: math.lm2:28247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28247) · [vec4.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-465)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_821563afe1916533).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:341 (cglm: glmc_vec4_swap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-341) · [LMX adapter: math.lm2:28247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28247)

- [`math\linear\glmc_vec4_swizzle`](../../docs/core_catalog/bindings/math.lm2#L23373)

  **Call shape [`glmc_vec4_swizzle`](../../docs/core_catalog/bindings/math.lm2#L23373):**

  ```lm2
  math\linear\cglm\glmc_vec4_swizzle(input_v input_mask input_dest)
  ```

  **C implementation:** [vec4.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-307)

  Source: [vec4.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-235) · [LMX adapter: math.lm2:23365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23365) · [vec4.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-307)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_490d4bc32a314fc3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:235 (cglm: glmc_vec4_swizzle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-235) · [LMX adapter: math.lm2:23365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23365)

- [`math\linear\glmc_vec4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L28457)

  **Call shape [`glmc_vec4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L28457):**

  ```lm2
  math\linear\cglm\glmc_vec4_ucopy(input_v input_dest)
  ```

  **C implementation:** [vec4.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-43)

  Source: [vec4.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-47) · [LMX adapter: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28404) · [vec4.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a0ebfb9678c0f564).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:47 (cglm: glmc_vec4_ucopy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-47) · [LMX adapter: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28404)

- [`math\linear\glmc_vec4_zero`](../../docs/core_catalog/bindings/math.lm2#L28713)

  **Call shape [`glmc_vec4_zero`](../../docs/core_catalog/bindings/math.lm2#L28713):**

  ```lm2
  math\linear\cglm\glmc_vec4_zero(input_v)
  ```

  **C implementation:** [vec4.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-19)

  Source: [vec4.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-31) · [LMX adapter: math.lm2:28694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28694) · [vec4.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0f72216fc6f39b60).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [C source: vec4.h:31 (cglm: glmc_vec4_zero)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=en#line-31) · [LMX adapter: math.lm2:28694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28694)

- [`math\linear\glms_perlin_vec4`](../../docs/core_catalog/bindings/math.lm2#L28969)

  Classic perlin noise

  **Result:** perlin noise value

  **Call shape [`glms_perlin_vec4`](../../docs/core_catalog/bindings/math.lm2#L28969):**

  ```lm2
  math\linear\cglm\glms_perlin_vec4(input_point)
  ```

  **Implementation in header:** [noise.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fnoise.h&lang=en#line-29) · [LMX adapter: math.lm2:28962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28962)

  Source: [noise.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fnoise.h&lang=en#line-21) · [LMX adapter: math.lm2:28962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28962) · [noise.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fnoise.h&lang=en#line-29) · [LMX adapter: math.lm2:28962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28962)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_47e0082feda965bf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_plane_normalize`](../../docs/core_catalog/bindings/math.lm2#L28958)

  normalizes a plane

  **Result:** normalized plane

  **Call shape [`glms_plane_normalize`](../../docs/core_catalog/bindings/math.lm2#L28958):**

  ```lm2
  math\linear\cglm\glms_plane_normalize(input_plane)
  ```

  **Implementation in header:** [plane.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fplane.h&lang=en#line-35) · [LMX adapter: math.lm2:28951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28951)

  Source: [plane.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fplane.h&lang=en#line-27) · [LMX adapter: math.lm2:28951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28951) · [plane.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fplane.h&lang=en#line-35) · [LMX adapter: math.lm2:28951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28951)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d4960171311af15a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

<a id="family-iv2"></a>
### Two-component integer vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v`, `src` | Input vectors of 2 integer components (`ivec2`); array `clamp` modifies it in place, while `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |
| `dst`, `len` | `pack`/`unpack` converts `len` vectors between array and structure representations into `dst`; `mask` selects components for `swizzle`. |

- [`math\linear\glms_ivec2`](../../docs/core_catalog/bindings/math.lm2#L10161)

  init ivec2 using ivec3 or ivec4

  **Result:** destination

  **Call shape [`glms_ivec2`](../../docs/core_catalog/bindings/math.lm2#L10161):**

  ```lm2
  math\linear\cglm\glms_ivec2(input_v)
  ```

  <a id="worked-capi_813038b6eb65600d"></a>
  **LMX example · `glms_ivec2`**

  Collect the inputs of `glms_ivec2` in one method description.

  ```lm2
  ReadGlmsIvec2:
      @int: v
      return: math\linear\cglm\ivec2s
      run:
          return: math\linear\cglm\glms_ivec2(v)
  ```

  Calling `run` yields a `ivec2s` value that another method of the same input type can receive.

  **Implementation in header:** [ivec2.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-82) · [LMX adapter: math.lm2:10154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10154)

  Source: [ivec2.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-74) · [LMX adapter: math.lm2:10154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10154) · [ivec2.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-82) · [LMX adapter: math.lm2:10154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10154)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_813038b6eb65600d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_`](../../docs/core_catalog/bindings/math.lm2#L24554)

  pack an array of ivec2 into an array of ivec2s

  **Call shape [`glms_ivec2_`](../../docs/core_catalog/bindings/math.lm2#L24554):**

  ```lm2
  math\linear\cglm\glms_ivec2_(input_arg1)
  ```

  <details>
  <summary>Implementation in header — source variants (40)</summary>

  - [ivec2.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-97) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec2.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-114) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec2.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-129) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec2.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-142) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec2.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-158) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec2.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-174) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec2.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-187) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec2.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-202) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec2.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-217) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec2.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-232) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec2.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-247) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec2.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-262) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec2.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-277) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec2.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-292) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec2.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-307) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec2.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-325) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec2.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-342) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec2.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-359) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec2.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-376) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec2.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-393) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec2.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-410) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec2.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-427) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec2.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-444) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec2.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-461) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec2.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-478) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec2.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-495) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec2.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-512) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec2.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-529) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec2.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-546) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec2.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-563) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec2.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-580) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec2.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-594) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec2.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-607) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec2.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-619) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec2.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-633) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec2.h:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-645) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec2.h:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-658) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec2.h:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-673) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec2.h:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-689) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec2.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-702) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)

  </details>

  Source: [ivec2.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-88) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548) · [ivec2.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-97) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_438349d0c6cb00f8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_abs`](../../docs/core_catalog/bindings/math.lm2#L10782)

  **Call shape [`glms_ivec2_abs`](../../docs/core_catalog/bindings/math.lm2#L10782):**

  ```lm2
  math\linear\cglm\glms_ivec2_abs(input_v)
  ```

  **Implementation in header:** [ivec2.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-702) · [LMX adapter: math.lm2:10777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10777)

  Source: [ivec2.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-702) · [LMX adapter: math.lm2:10777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10777) · [ivec2.h:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-697) · [LMX adapter: math.lm2:10777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10777)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_80ad61ca3ee96454).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_add`](../../docs/core_catalog/bindings/math.lm2#L10685)

  **Call shape [`glms_ivec2_add`](../../docs/core_catalog/bindings/math.lm2#L10685):**

  ```lm2
  math\linear\cglm\glms_ivec2_add(input_a input_b)
  ```

  **Implementation in header:** [ivec2.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-187) · [LMX adapter: math.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10679)

  Source: [ivec2.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-187) · [LMX adapter: math.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10679) · [ivec2.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-181) · [LMX adapter: math.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10679)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_56ec08dd59e2946b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L10599)

  **Call shape [`glms_ivec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L10599):**

  ```lm2
  math\linear\cglm\glms_ivec2_addadd(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec2.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-325) · [LMX adapter: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10591)

  Source: [ivec2.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-325) · [LMX adapter: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10591) · [ivec2.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-318) · [LMX adapter: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10591)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1a6020b99d6f3833).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_addadds`](../../docs/core_catalog/bindings/math.lm2#L15063)

  **Call shape [`glms_ivec2_addadds`](../../docs/core_catalog/bindings/math.lm2#L15063):**

  ```lm2
  math\linear\cglm\glms_ivec2_addadds(input_a input_s input_dest)
  ```

  **Implementation in header:** [ivec2.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-342) · [LMX adapter: math.lm2:15052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15052)

  Source: [ivec2.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-342) · [LMX adapter: math.lm2:15052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15052) · [ivec2.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-335) · [LMX adapter: math.lm2:15052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15052)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ec51f6bc7a165ca5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_adds`](../../docs/core_catalog/bindings/math.lm2#L15010)

  **Call shape [`glms_ivec2_adds`](../../docs/core_catalog/bindings/math.lm2#L15010):**

  ```lm2
  math\linear\cglm\glms_ivec2_adds(input_v input_s)
  ```

  **Implementation in header:** [ivec2.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-202) · [LMX adapter: math.lm2:15002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15002)

  Source: [ivec2.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-202) · [LMX adapter: math.lm2:15002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15002) · [ivec2.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-197) · [LMX adapter: math.lm2:15002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15002)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2ec57a150c8401d9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L10608)

  **Call shape [`glms_ivec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L10608):**

  ```lm2
  math\linear\cglm\glms_ivec2_addsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec2.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-495) · [LMX adapter: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10591)

  Source: [ivec2.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-495) · [LMX adapter: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10591) · [ivec2.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-488) · [LMX adapter: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10591)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5857271aa4084c5e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_addsubs`](../../docs/core_catalog/bindings/math.lm2#L15072)

  **Call shape [`glms_ivec2_addsubs`](../../docs/core_catalog/bindings/math.lm2#L15072):**

  ```lm2
  math\linear\cglm\glms_ivec2_addsubs(input_a input_s input_dest)
  ```

  **Implementation in header:** [ivec2.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-512) · [LMX adapter: math.lm2:15052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15052)

  Source: [ivec2.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-512) · [LMX adapter: math.lm2:15052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15052) · [ivec2.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-505) · [LMX adapter: math.lm2:15052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15052)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1097ab0ae85b3c2b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L15047)

  **Call shape [`glms_ivec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L15047):**

  ```lm2
  math\linear\cglm\glms_ivec2_clamp(input_v input_minVal input_maxVal)
  ```

  **Implementation in header:** [ivec2.h:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-689) · [LMX adapter: math.lm2:15036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15036)

  Source: [ivec2.h:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-689) · [LMX adapter: math.lm2:15036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15036) · [ivec2.h:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-684) · [LMX adapter: math.lm2:15036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15036)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9af7ebd3e4a4442b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_cross`](../../docs/core_catalog/bindings/math.lm2#L10757)

  **Call shape [`glms_ivec2_cross`](../../docs/core_catalog/bindings/math.lm2#L10757):**

  ```lm2
  math\linear\cglm\glms_ivec2_cross(input_a input_b)
  ```

  **Implementation in header:** [ivec2.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-174) · [LMX adapter: math.lm2:10749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10749)

  Source: [ivec2.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-174) · [LMX adapter: math.lm2:10749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10749) · [ivec2.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-167) · [LMX adapter: math.lm2:10749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10749)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bede2ee9c3fc43b2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cross product](https://en.wikipedia.org/wiki/Cross_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_distance`](../../docs/core_catalog/bindings/math.lm2#L10745)

  **Call shape [`glms_ivec2_distance`](../../docs/core_catalog/bindings/math.lm2#L10745):**

  ```lm2
  math\linear\cglm\glms_ivec2_distance(input_a input_b)
  ```

  **Implementation in header:** [ivec2.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-607) · [LMX adapter: math.lm2:10737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10737)

  Source: [ivec2.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-607) · [LMX adapter: math.lm2:10737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10737) · [ivec2.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-601) · [LMX adapter: math.lm2:10737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10737)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b72871360feb2e70).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L10765)

  **Call shape [`glms_ivec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L10765):**

  ```lm2
  math\linear\cglm\glms_ivec2_distance2(input_a input_b)
  ```

  **Implementation in header:** [ivec2.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-594) · [LMX adapter: math.lm2:10749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10749)

  Source: [ivec2.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-594) · [LMX adapter: math.lm2:10749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10749) · [ivec2.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-588) · [LMX adapter: math.lm2:10749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10749)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e2c6ef968e5a03f9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_div`](../../docs/core_catalog/bindings/math.lm2#L10691)

  **Call shape [`glms_ivec2_div`](../../docs/core_catalog/bindings/math.lm2#L10691):**

  ```lm2
  math\linear\cglm\glms_ivec2_div(input_a input_b)
  ```

  **Implementation in header:** [ivec2.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-277) · [LMX adapter: math.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10679)

  Source: [ivec2.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-277) · [LMX adapter: math.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10679) · [ivec2.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-271) · [LMX adapter: math.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10679)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dd3dafd4f19f5b2c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_divs`](../../docs/core_catalog/bindings/math.lm2#L15017)

  **Call shape [`glms_ivec2_divs`](../../docs/core_catalog/bindings/math.lm2#L15017):**

  ```lm2
  math\linear\cglm\glms_ivec2_divs(input_v input_s)
  ```

  **Implementation in header:** [ivec2.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-292) · [LMX adapter: math.lm2:15002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15002)

  Source: [ivec2.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-292) · [LMX adapter: math.lm2:15002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15002) · [ivec2.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-287) · [LMX adapter: math.lm2:15002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15002)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6ed968fd0e2b526d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_dot`](../../docs/core_catalog/bindings/math.lm2#L10773)

  **Call shape [`glms_ivec2_dot`](../../docs/core_catalog/bindings/math.lm2#L10773):**

  ```lm2
  math\linear\cglm\glms_ivec2_dot(input_a input_b)
  ```

  **Implementation in header:** [ivec2.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-158) · [LMX adapter: math.lm2:10749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10749)

  Source: [ivec2.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-158) · [LMX adapter: math.lm2:10749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10749) · [ivec2.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-151) · [LMX adapter: math.lm2:10749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10749)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f0ebe09f10f19729).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Dot product](https://en.wikipedia.org/wiki/Dot_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_eq`](../../docs/core_catalog/bindings/math.lm2#L14998)

  **Call shape [`glms_ivec2_eq`](../../docs/core_catalog/bindings/math.lm2#L14998):**

  ```lm2
  math\linear\cglm\glms_ivec2_eq(input_v input_val)
  ```

  **Implementation in header:** [ivec2.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-633) · [LMX adapter: math.lm2:14990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14990)

  Source: [ivec2.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-633) · [LMX adapter: math.lm2:14990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14990) · [ivec2.h:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-628) · [LMX adapter: math.lm2:14990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14990)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_42fef36fe882a07a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L10733)

  **Call shape [`glms_ivec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L10733):**

  ```lm2
  math\linear\cglm\glms_ivec2_eqv(input_a input_b)
  ```

  **Implementation in header:** [ivec2.h:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-645) · [LMX adapter: math.lm2:10725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10725)

  Source: [ivec2.h:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-645) · [LMX adapter: math.lm2:10725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10725) · [ivec2.h:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-640) · [LMX adapter: math.lm2:10725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10725)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1b74f1f7b61daa4b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_fill`](../../docs/core_catalog/bindings/math.lm2#L10129)

  **Call shape [`glms_ivec2_fill`](../../docs/core_catalog/bindings/math.lm2#L10129):**

  ```lm2
  math\linear\cglm\glms_ivec2_fill(input_val)
  ```

  **Implementation in header:** [ivec2.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-619) · [LMX adapter: math.lm2:10124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10124)

  Source: [ivec2.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-619) · [LMX adapter: math.lm2:10124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10124) · [ivec2.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-614) · [LMX adapter: math.lm2:10124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10124)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_25e9cd32caf94178).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L10616)

  **Call shape [`glms_ivec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L10616):**

  ```lm2
  math\linear\cglm\glms_ivec2_maxadd(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec2.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-427) · [LMX adapter: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10591)

  Source: [ivec2.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-427) · [LMX adapter: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10591) · [ivec2.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-420) · [LMX adapter: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10591)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_87d4bd8eba2bde78).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L10624)

  **Call shape [`glms_ivec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L10624):**

  ```lm2
  math\linear\cglm\glms_ivec2_maxsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec2.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-563) · [LMX adapter: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10591)

  Source: [ivec2.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-563) · [LMX adapter: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10591) · [ivec2.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-556) · [LMX adapter: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10591)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b5efd8d7508cd50d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L10697)

  **Call shape [`glms_ivec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L10697):**

  ```lm2
  math\linear\cglm\glms_ivec2_maxv(input_a input_b)
  ```

  **Implementation in header:** [ivec2.h:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-658) · [LMX adapter: math.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10679)

  Source: [ivec2.h:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-658) · [LMX adapter: math.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10679) · [ivec2.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-652) · [LMX adapter: math.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10679)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9933cc105e534c89).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L10632)

  **Call shape [`glms_ivec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L10632):**

  ```lm2
  math\linear\cglm\glms_ivec2_minadd(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec2.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-444) · [LMX adapter: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10591)

  Source: [ivec2.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-444) · [LMX adapter: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10591) · [ivec2.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-437) · [LMX adapter: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10591)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e6041d2b90cf8799).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L10640)

  **Call shape [`glms_ivec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L10640):**

  ```lm2
  math\linear\cglm\glms_ivec2_minsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec2.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-580) · [LMX adapter: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10591)

  Source: [ivec2.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-580) · [LMX adapter: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10591) · [ivec2.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-573) · [LMX adapter: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10591)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_64e615ff072a4287).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_minv`](../../docs/core_catalog/bindings/math.lm2#L10703)

  **Call shape [`glms_ivec2_minv`](../../docs/core_catalog/bindings/math.lm2#L10703):**

  ```lm2
  math\linear\cglm\glms_ivec2_minv(input_a input_b)
  ```

  **Implementation in header:** [ivec2.h:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-673) · [LMX adapter: math.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10679)

  Source: [ivec2.h:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-673) · [LMX adapter: math.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10679) · [ivec2.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-667) · [LMX adapter: math.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10679)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1f7dc9b1bc8014b4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_mod`](../../docs/core_catalog/bindings/math.lm2#L10709)

  **Call shape [`glms_ivec2_mod`](../../docs/core_catalog/bindings/math.lm2#L10709):**

  ```lm2
  math\linear\cglm\glms_ivec2_mod(input_a input_b)
  ```

  **Implementation in header:** [ivec2.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-307) · [LMX adapter: math.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10679)

  Source: [ivec2.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-307) · [LMX adapter: math.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10679) · [ivec2.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-301) · [LMX adapter: math.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10679)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2f18fe755afcf5de).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_mul`](../../docs/core_catalog/bindings/math.lm2#L10715)

  **Call shape [`glms_ivec2_mul`](../../docs/core_catalog/bindings/math.lm2#L10715):**

  ```lm2
  math\linear\cglm\glms_ivec2_mul(input_a input_b)
  ```

  **Implementation in header:** [ivec2.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-247) · [LMX adapter: math.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10679)

  Source: [ivec2.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-247) · [LMX adapter: math.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10679) · [ivec2.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-241) · [LMX adapter: math.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10679)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d653bb9bead227d7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L10648)

  **Call shape [`glms_ivec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L10648):**

  ```lm2
  math\linear\cglm\glms_ivec2_muladd(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec2.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-393) · [LMX adapter: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10591)

  Source: [ivec2.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-393) · [LMX adapter: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10591) · [ivec2.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-386) · [LMX adapter: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10591)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_554701327206b5ca).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L15081)

  **Call shape [`glms_ivec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L15081):**

  ```lm2
  math\linear\cglm\glms_ivec2_muladds(input_a input_s input_dest)
  ```

  **Implementation in header:** [ivec2.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-410) · [LMX adapter: math.lm2:15052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15052)

  Source: [ivec2.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-410) · [LMX adapter: math.lm2:15052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15052) · [ivec2.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-403) · [LMX adapter: math.lm2:15052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15052)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_344f8d81e329f6fd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L10657)

  **Call shape [`glms_ivec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L10657):**

  ```lm2
  math\linear\cglm\glms_ivec2_mulsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec2.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-529) · [LMX adapter: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10591)

  Source: [ivec2.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-529) · [LMX adapter: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10591) · [ivec2.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-522) · [LMX adapter: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10591)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_35990844016726f0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L15090)

  **Call shape [`glms_ivec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L15090):**

  ```lm2
  math\linear\cglm\glms_ivec2_mulsubs(input_a input_s input_dest)
  ```

  **Implementation in header:** [ivec2.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-546) · [LMX adapter: math.lm2:15052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15052)

  Source: [ivec2.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-546) · [LMX adapter: math.lm2:15052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15052) · [ivec2.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-539) · [LMX adapter: math.lm2:15052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15052)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8c51273c80bbc65f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_one`](../../docs/core_catalog/bindings/math.lm2#L24366)

  **Call shape [`glms_ivec2_one`](../../docs/core_catalog/bindings/math.lm2#L24366):**

  ```lm2
  math\linear\cglm\glms_ivec2_one()
  ```

  **Implementation in header:** [ivec2.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-142) · [LMX adapter: math.lm2:24361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24361)

  Source: [ivec2.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-142) · [LMX adapter: math.lm2:24361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24361)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d213acac722be01f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_pack`](../../docs/core_catalog/bindings/math.lm2#L14985)

  **Call shape [`glms_ivec2_pack`](../../docs/core_catalog/bindings/math.lm2#L14985):**

  ```lm2
  math\linear\cglm\glms_ivec2_pack(input_dst input_src input_len)
  ```

  **Implementation in header:** [ivec2.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-97) · [LMX adapter: math.lm2:14974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14974)

  Source: [ivec2.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-97) · [LMX adapter: math.lm2:14974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14974) · [ivec2.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-91) · [LMX adapter: math.lm2:14974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14974)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c70859e2783ae367).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_print`](../../docs/core_catalog/bindings/math.lm2#L14969)

  **Call shape [`glms_ivec2_print`](../../docs/core_catalog/bindings/math.lm2#L14969):**

  ```lm2
  math\linear\cglm\glms_ivec2_print(input_vec input_ostream)
  ```

  **Implementation in header:** [io.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-84) · [LMX adapter: math.lm2:14963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14963)

  Source: [io.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-84) · [LMX adapter: math.lm2:14963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14963) · [io.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-84) · [LMX adapter: math.lm2:14963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14963)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0605bcb56a5f5514).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_scale`](../../docs/core_catalog/bindings/math.lm2#L15024)

  **Call shape [`glms_ivec2_scale`](../../docs/core_catalog/bindings/math.lm2#L15024):**

  ```lm2
  math\linear\cglm\glms_ivec2_scale(input_v input_s)
  ```

  **Implementation in header:** [ivec2.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-262) · [LMX adapter: math.lm2:15002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15002)

  Source: [ivec2.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-262) · [LMX adapter: math.lm2:15002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15002) · [ivec2.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-257) · [LMX adapter: math.lm2:15002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15002)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d4e2ae255f58110e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_sub`](../../docs/core_catalog/bindings/math.lm2#L10721)

  **Call shape [`glms_ivec2_sub`](../../docs/core_catalog/bindings/math.lm2#L10721):**

  ```lm2
  math\linear\cglm\glms_ivec2_sub(input_a input_b)
  ```

  **Implementation in header:** [ivec2.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-217) · [LMX adapter: math.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10679)

  Source: [ivec2.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-217) · [LMX adapter: math.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10679) · [ivec2.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-211) · [LMX adapter: math.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10679)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c08ae1e3b47f41d8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L10666)

  **Call shape [`glms_ivec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L10666):**

  ```lm2
  math\linear\cglm\glms_ivec2_subadd(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec2.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-359) · [LMX adapter: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10591)

  Source: [ivec2.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-359) · [LMX adapter: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10591) · [ivec2.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-352) · [LMX adapter: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10591)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ee932213ebff2538).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_subadds`](../../docs/core_catalog/bindings/math.lm2#L15099)

  **Call shape [`glms_ivec2_subadds`](../../docs/core_catalog/bindings/math.lm2#L15099):**

  ```lm2
  math\linear\cglm\glms_ivec2_subadds(input_a input_s input_dest)
  ```

  **Implementation in header:** [ivec2.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-376) · [LMX adapter: math.lm2:15052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15052)

  Source: [ivec2.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-376) · [LMX adapter: math.lm2:15052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15052) · [ivec2.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-369) · [LMX adapter: math.lm2:15052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15052)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b232892dcb172a24).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_subs`](../../docs/core_catalog/bindings/math.lm2#L15031)

  **Call shape [`glms_ivec2_subs`](../../docs/core_catalog/bindings/math.lm2#L15031):**

  ```lm2
  math\linear\cglm\glms_ivec2_subs(input_v input_s)
  ```

  **Implementation in header:** [ivec2.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-232) · [LMX adapter: math.lm2:15002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15002)

  Source: [ivec2.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-232) · [LMX adapter: math.lm2:15002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15002) · [ivec2.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-227) · [LMX adapter: math.lm2:15002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15002)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dccaf2880f1b2e79).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L10675)

  **Call shape [`glms_ivec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L10675):**

  ```lm2
  math\linear\cglm\glms_ivec2_subsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec2.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-461) · [LMX adapter: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10591)

  Source: [ivec2.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-461) · [LMX adapter: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10591) · [ivec2.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-454) · [LMX adapter: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10591)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_28e0babb24f63b57).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_subsubs`](../../docs/core_catalog/bindings/math.lm2#L15108)

  **Call shape [`glms_ivec2_subsubs`](../../docs/core_catalog/bindings/math.lm2#L15108):**

  ```lm2
  math\linear\cglm\glms_ivec2_subsubs(input_a input_s input_dest)
  ```

  **Implementation in header:** [ivec2.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-478) · [LMX adapter: math.lm2:15052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15052)

  Source: [ivec2.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-478) · [LMX adapter: math.lm2:15052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15052) · [ivec2.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-471) · [LMX adapter: math.lm2:15052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15052)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4fe30fc36881df5c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_unpack`](../../docs/core_catalog/bindings/math.lm2#L14725)

  **Call shape [`glms_ivec2_unpack`](../../docs/core_catalog/bindings/math.lm2#L14725):**

  ```lm2
  math\linear\cglm\glms_ivec2_unpack(input_dst input_src input_len)
  ```

  **Implementation in header:** [ivec2.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-114) · [LMX adapter: math.lm2:14714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14714)

  Source: [ivec2.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-114) · [LMX adapter: math.lm2:14714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14714) · [ivec2.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-108) · [LMX adapter: math.lm2:14714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14714)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8544584ac4ec0cfa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_zero`](../../docs/core_catalog/bindings/math.lm2#L24371)

  **Call shape [`glms_ivec2_zero`](../../docs/core_catalog/bindings/math.lm2#L24371):**

  ```lm2
  math\linear\cglm\glms_ivec2_zero()
  ```

  **Implementation in header:** [ivec2.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-129) · [LMX adapter: math.lm2:24361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24361)

  Source: [ivec2.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=en#line-129) · [LMX adapter: math.lm2:24361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24361)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e98b27b83d933802).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

<a id="family-iv3"></a>
### Three-component integer vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v`, `src` | Input vectors of 3 integer components (`ivec3`); array `clamp` modifies it in place, while `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `val`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |
| `dst`, `len` | `pack`/`unpack` converts `len` vectors between array and structure representations into `dst`; `mask` selects components for `swizzle`. |

- [`math\linear\glms_ivec3`](../../docs/core_catalog/bindings/math.lm2#L11937)

  init ivec3 using ivec4

  **Result:** destination

  **Call shape [`glms_ivec3`](../../docs/core_catalog/bindings/math.lm2#L11937):**

  ```lm2
  math\linear\cglm\glms_ivec3(input_v4)
  ```

  <a id="worked-capi_ccc0ce92f63c0623"></a>
  **LMX example · `glms_ivec3`**

  Collect the inputs of `glms_ivec3` in one method description.

  ```lm2
  ReadGlmsIvec3:
      math\linear\cglm\ivec4s: v4
      return: math\linear\cglm\ivec3s
      run:
          return: math\linear\cglm\glms_ivec3(v4)
  ```

  Calling `run` yields a `ivec3s` value that another method of the same input type can receive.

  **Implementation in header:** [ivec3.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-82) · [LMX adapter: math.lm2:11930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11930)

  Source: [ivec3.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-74) · [LMX adapter: math.lm2:11930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11930) · [ivec3.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-82) · [LMX adapter: math.lm2:11930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11930)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ccc0ce92f63c0623).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_`](../../docs/core_catalog/bindings/math.lm2#L24561)

  pack an array of ivec3 into an array of ivec3s

  **Call shape [`glms_ivec3_`](../../docs/core_catalog/bindings/math.lm2#L24561):**

  ```lm2
  math\linear\cglm\glms_ivec3_(input_arg1)
  ```

  <details>
  <summary>Implementation in header — source variants (41)</summary>

  - [ivec3.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-97) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec3.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-114) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec3.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-129) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec3.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-142) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec3.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-158) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec3.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-175) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec3.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-189) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec3.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-202) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec3.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-217) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec3.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-232) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec3.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-247) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec3.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-262) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec3.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-277) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec3.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-292) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec3.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-307) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec3.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-324) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec3.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-342) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec3.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-359) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec3.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-376) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec3.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-393) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec3.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-410) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec3.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-427) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec3.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-444) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec3.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-461) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec3.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-478) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec3.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-495) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec3.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-512) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec3.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-529) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec3.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-546) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec3.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-563) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec3.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-580) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec3.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-597) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec3.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-611) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec3.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-624) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec3.h:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-636) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec3.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-650) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec3.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-662) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec3.h:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-675) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec3.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-690) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec3.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-706) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec3.h:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-719) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)

  </details>

  Source: [ivec3.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-88) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548) · [ivec3.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-97) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8de817da840f6000).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_abs`](../../docs/core_catalog/bindings/math.lm2#L11409)

  **Call shape [`glms_ivec3_abs`](../../docs/core_catalog/bindings/math.lm2#L11409):**

  ```lm2
  math\linear\cglm\glms_ivec3_abs(input_v)
  ```

  **Implementation in header:** [ivec3.h:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-719) · [LMX adapter: math.lm2:11404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11404)

  Source: [ivec3.h:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-719) · [LMX adapter: math.lm2:11404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11404) · [ivec3.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-714) · [LMX adapter: math.lm2:11404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11404)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_504ae1572969a5f4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_add`](../../docs/core_catalog/bindings/math.lm2#L11320)

  **Call shape [`glms_ivec3_add`](../../docs/core_catalog/bindings/math.lm2#L11320):**

  ```lm2
  math\linear\cglm\glms_ivec3_add(input_a input_b)
  ```

  **Implementation in header:** [ivec3.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-202) · [LMX adapter: math.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11314)

  Source: [ivec3.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-202) · [LMX adapter: math.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11314) · [ivec3.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-196) · [LMX adapter: math.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11314)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_63eb0a3163da92bb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L11234)

  **Call shape [`glms_ivec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L11234):**

  ```lm2
  math\linear\cglm\glms_ivec3_addadd(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec3.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-342) · [LMX adapter: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11226)

  Source: [ivec3.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-342) · [LMX adapter: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11226) · [ivec3.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-335) · [LMX adapter: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11226)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6e224b8a6c612d92).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_addadds`](../../docs/core_catalog/bindings/math.lm2#L15496)

  **Call shape [`glms_ivec3_addadds`](../../docs/core_catalog/bindings/math.lm2#L15496):**

  ```lm2
  math\linear\cglm\glms_ivec3_addadds(input_a input_s input_dest)
  ```

  **Implementation in header:** [ivec3.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-359) · [LMX adapter: math.lm2:15485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15485)

  Source: [ivec3.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-359) · [LMX adapter: math.lm2:15485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15485) · [ivec3.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-352) · [LMX adapter: math.lm2:15485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15485)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6e21e9df2e29dc43).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_adds`](../../docs/core_catalog/bindings/math.lm2#L15443)

  **Call shape [`glms_ivec3_adds`](../../docs/core_catalog/bindings/math.lm2#L15443):**

  ```lm2
  math\linear\cglm\glms_ivec3_adds(input_v input_s)
  ```

  **Implementation in header:** [ivec3.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-217) · [LMX adapter: math.lm2:15435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15435)

  Source: [ivec3.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-217) · [LMX adapter: math.lm2:15435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15435) · [ivec3.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-212) · [LMX adapter: math.lm2:15435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15435)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_68a2e7bdbaeb90b7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L11243)

  **Call shape [`glms_ivec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L11243):**

  ```lm2
  math\linear\cglm\glms_ivec3_addsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec3.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-512) · [LMX adapter: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11226)

  Source: [ivec3.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-512) · [LMX adapter: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11226) · [ivec3.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-505) · [LMX adapter: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11226)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0df256a5b224574a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_addsubs`](../../docs/core_catalog/bindings/math.lm2#L15505)

  **Call shape [`glms_ivec3_addsubs`](../../docs/core_catalog/bindings/math.lm2#L15505):**

  ```lm2
  math\linear\cglm\glms_ivec3_addsubs(input_a input_s input_dest)
  ```

  **Implementation in header:** [ivec3.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-529) · [LMX adapter: math.lm2:15485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15485)

  Source: [ivec3.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-529) · [LMX adapter: math.lm2:15485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15485) · [ivec3.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-522) · [LMX adapter: math.lm2:15485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15485)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_60f1214e5fd89ef8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L15480)

  **Call shape [`glms_ivec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L15480):**

  ```lm2
  math\linear\cglm\glms_ivec3_clamp(input_v input_minVal input_maxVal)
  ```

  **Implementation in header:** [ivec3.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-706) · [LMX adapter: math.lm2:15469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15469)

  Source: [ivec3.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-706) · [LMX adapter: math.lm2:15469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15469) · [ivec3.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-701) · [LMX adapter: math.lm2:15469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15469)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dbe01074bbeb0b9c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_distance`](../../docs/core_catalog/bindings/math.lm2#L11380)

  **Call shape [`glms_ivec3_distance`](../../docs/core_catalog/bindings/math.lm2#L11380):**

  ```lm2
  math\linear\cglm\glms_ivec3_distance(input_a input_b)
  ```

  **Implementation in header:** [ivec3.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-624) · [LMX adapter: math.lm2:11372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11372)

  Source: [ivec3.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-624) · [LMX adapter: math.lm2:11372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11372) · [ivec3.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-618) · [LMX adapter: math.lm2:11372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11372)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ec3a17f8aef0550b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L11392)

  **Call shape [`glms_ivec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L11392):**

  ```lm2
  math\linear\cglm\glms_ivec3_distance2(input_a input_b)
  ```

  **Implementation in header:** [ivec3.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-611) · [LMX adapter: math.lm2:11384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11384)

  Source: [ivec3.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-611) · [LMX adapter: math.lm2:11384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11384) · [ivec3.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-605) · [LMX adapter: math.lm2:11384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11384)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_574749e61a2a09e2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_div`](../../docs/core_catalog/bindings/math.lm2#L11326)

  **Call shape [`glms_ivec3_div`](../../docs/core_catalog/bindings/math.lm2#L11326):**

  ```lm2
  math\linear\cglm\glms_ivec3_div(input_a input_b)
  ```

  **Implementation in header:** [ivec3.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-292) · [LMX adapter: math.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11314)

  Source: [ivec3.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-292) · [LMX adapter: math.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11314) · [ivec3.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-286) · [LMX adapter: math.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11314)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b9396b5089d9d1c8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_divs`](../../docs/core_catalog/bindings/math.lm2#L15450)

  **Call shape [`glms_ivec3_divs`](../../docs/core_catalog/bindings/math.lm2#L15450):**

  ```lm2
  math\linear\cglm\glms_ivec3_divs(input_v input_s)
  ```

  **Implementation in header:** [ivec3.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-307) · [LMX adapter: math.lm2:15435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15435)

  Source: [ivec3.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-307) · [LMX adapter: math.lm2:15435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15435) · [ivec3.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-302) · [LMX adapter: math.lm2:15435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15435)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ebfa8d3e8ac5656a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_dot`](../../docs/core_catalog/bindings/math.lm2#L11400)

  **Call shape [`glms_ivec3_dot`](../../docs/core_catalog/bindings/math.lm2#L11400):**

  ```lm2
  math\linear\cglm\glms_ivec3_dot(input_a input_b)
  ```

  **Implementation in header:** [ivec3.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-158) · [LMX adapter: math.lm2:11384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11384)

  Source: [ivec3.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-158) · [LMX adapter: math.lm2:11384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11384) · [ivec3.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-151) · [LMX adapter: math.lm2:11384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11384)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e68deeff8750fa8a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Dot product](https://en.wikipedia.org/wiki/Dot_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_eq`](../../docs/core_catalog/bindings/math.lm2#L15431)

  **Call shape [`glms_ivec3_eq`](../../docs/core_catalog/bindings/math.lm2#L15431):**

  ```lm2
  math\linear\cglm\glms_ivec3_eq(input_v input_val)
  ```

  **Implementation in header:** [ivec3.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-650) · [LMX adapter: math.lm2:15423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15423)

  Source: [ivec3.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-650) · [LMX adapter: math.lm2:15423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15423) · [ivec3.h:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-645) · [LMX adapter: math.lm2:15423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15423)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e94ec4ca15ddee30).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L11368)

  **Call shape [`glms_ivec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L11368):**

  ```lm2
  math\linear\cglm\glms_ivec3_eqv(input_a input_b)
  ```

  **Implementation in header:** [ivec3.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-662) · [LMX adapter: math.lm2:11360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11360)

  Source: [ivec3.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-662) · [LMX adapter: math.lm2:11360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11360) · [ivec3.h:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-657) · [LMX adapter: math.lm2:11360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11360)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_55e0dd213851bef7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_fill`](../../docs/core_catalog/bindings/math.lm2#L10138)

  **Call shape [`glms_ivec3_fill`](../../docs/core_catalog/bindings/math.lm2#L10138):**

  ```lm2
  math\linear\cglm\glms_ivec3_fill(input_val)
  ```

  **Implementation in header:** [ivec3.h:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-636) · [LMX adapter: math.lm2:10133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10133)

  Source: [ivec3.h:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-636) · [LMX adapter: math.lm2:10133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10133) · [ivec3.h:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-631) · [LMX adapter: math.lm2:10133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-10133)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4156aa026a09644a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L11251)

  **Call shape [`glms_ivec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L11251):**

  ```lm2
  math\linear\cglm\glms_ivec3_maxadd(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec3.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-444) · [LMX adapter: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11226)

  Source: [ivec3.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-444) · [LMX adapter: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11226) · [ivec3.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-437) · [LMX adapter: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11226)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fe77667afb46db98).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L11259)

  **Call shape [`glms_ivec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L11259):**

  ```lm2
  math\linear\cglm\glms_ivec3_maxsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec3.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-580) · [LMX adapter: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11226)

  Source: [ivec3.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-580) · [LMX adapter: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11226) · [ivec3.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-573) · [LMX adapter: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11226)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_53ecfd876df7d6c6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L11332)

  **Call shape [`glms_ivec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L11332):**

  ```lm2
  math\linear\cglm\glms_ivec3_maxv(input_a input_b)
  ```

  **Implementation in header:** [ivec3.h:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-675) · [LMX adapter: math.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11314)

  Source: [ivec3.h:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-675) · [LMX adapter: math.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11314) · [ivec3.h:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-669) · [LMX adapter: math.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11314)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c608326292be055a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L11267)

  **Call shape [`glms_ivec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L11267):**

  ```lm2
  math\linear\cglm\glms_ivec3_minadd(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec3.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-461) · [LMX adapter: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11226)

  Source: [ivec3.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-461) · [LMX adapter: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11226) · [ivec3.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-454) · [LMX adapter: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11226)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_20e43de99aad01d4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L11275)

  **Call shape [`glms_ivec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L11275):**

  ```lm2
  math\linear\cglm\glms_ivec3_minsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec3.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-597) · [LMX adapter: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11226)

  Source: [ivec3.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-597) · [LMX adapter: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11226) · [ivec3.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-590) · [LMX adapter: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11226)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_87b2c09680dfc722).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_minv`](../../docs/core_catalog/bindings/math.lm2#L11338)

  **Call shape [`glms_ivec3_minv`](../../docs/core_catalog/bindings/math.lm2#L11338):**

  ```lm2
  math\linear\cglm\glms_ivec3_minv(input_a input_b)
  ```

  **Implementation in header:** [ivec3.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-690) · [LMX adapter: math.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11314)

  Source: [ivec3.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-690) · [LMX adapter: math.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11314) · [ivec3.h:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-684) · [LMX adapter: math.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11314)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b1df7cc5f98cc18e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_mod`](../../docs/core_catalog/bindings/math.lm2#L11344)

  **Call shape [`glms_ivec3_mod`](../../docs/core_catalog/bindings/math.lm2#L11344):**

  ```lm2
  math\linear\cglm\glms_ivec3_mod(input_a input_b)
  ```

  **Implementation in header:** [ivec3.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-324) · [LMX adapter: math.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11314)

  Source: [ivec3.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-324) · [LMX adapter: math.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11314) · [ivec3.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-318) · [LMX adapter: math.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11314)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4c33ea2ef8d69271).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_mul`](../../docs/core_catalog/bindings/math.lm2#L11350)

  **Call shape [`glms_ivec3_mul`](../../docs/core_catalog/bindings/math.lm2#L11350):**

  ```lm2
  math\linear\cglm\glms_ivec3_mul(input_a input_b)
  ```

  **Implementation in header:** [ivec3.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-262) · [LMX adapter: math.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11314)

  Source: [ivec3.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-262) · [LMX adapter: math.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11314) · [ivec3.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-256) · [LMX adapter: math.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11314)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9b4db4a4e8e286c3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L11283)

  **Call shape [`glms_ivec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L11283):**

  ```lm2
  math\linear\cglm\glms_ivec3_muladd(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec3.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-410) · [LMX adapter: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11226)

  Source: [ivec3.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-410) · [LMX adapter: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11226) · [ivec3.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-403) · [LMX adapter: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11226)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_549fe0de1d5dd782).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L15514)

  **Call shape [`glms_ivec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L15514):**

  ```lm2
  math\linear\cglm\glms_ivec3_muladds(input_a input_s input_dest)
  ```

  **Implementation in header:** [ivec3.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-427) · [LMX adapter: math.lm2:15485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15485)

  Source: [ivec3.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-427) · [LMX adapter: math.lm2:15485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15485) · [ivec3.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-420) · [LMX adapter: math.lm2:15485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15485)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_83b9734749f3b4e4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L11292)

  **Call shape [`glms_ivec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L11292):**

  ```lm2
  math\linear\cglm\glms_ivec3_mulsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec3.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-546) · [LMX adapter: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11226)

  Source: [ivec3.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-546) · [LMX adapter: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11226) · [ivec3.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-539) · [LMX adapter: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11226)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9683c50655de9592).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L15523)

  **Call shape [`glms_ivec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L15523):**

  ```lm2
  math\linear\cglm\glms_ivec3_mulsubs(input_a input_s input_dest)
  ```

  **Implementation in header:** [ivec3.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-563) · [LMX adapter: math.lm2:15485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15485)

  Source: [ivec3.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-563) · [LMX adapter: math.lm2:15485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15485) · [ivec3.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-556) · [LMX adapter: math.lm2:15485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15485)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_34ee37956730fc0f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_norm`](../../docs/core_catalog/bindings/math.lm2#L11418)

  **Call shape [`glms_ivec3_norm`](../../docs/core_catalog/bindings/math.lm2#L11418):**

  ```lm2
  math\linear\cglm\glms_ivec3_norm(input_v)
  ```

  **Implementation in header:** [ivec3.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-189) · [LMX adapter: math.lm2:11413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11413)

  Source: [ivec3.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-189) · [LMX adapter: math.lm2:11413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11413) · [ivec3.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-183) · [LMX adapter: math.lm2:11413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11413)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6d32a0a5ae6fcebc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L11424)

  **Call shape [`glms_ivec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L11424):**

  ```lm2
  math\linear\cglm\glms_ivec3_norm2(input_v)
  ```

  **Implementation in header:** [ivec3.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-175) · [LMX adapter: math.lm2:11413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11413)

  Source: [ivec3.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-175) · [LMX adapter: math.lm2:11413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11413) · [ivec3.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-169) · [LMX adapter: math.lm2:11413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11413)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e3839883fc4909a7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_one`](../../docs/core_catalog/bindings/math.lm2#L24379)

  **Call shape [`glms_ivec3_one`](../../docs/core_catalog/bindings/math.lm2#L24379):**

  ```lm2
  math\linear\cglm\glms_ivec3_one()
  ```

  **Implementation in header:** [ivec3.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-142) · [LMX adapter: math.lm2:24374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24374)

  Source: [ivec3.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-142) · [LMX adapter: math.lm2:24374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24374)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1cd6f9987d7fd5d7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_pack`](../../docs/core_catalog/bindings/math.lm2#L15405)

  **Call shape [`glms_ivec3_pack`](../../docs/core_catalog/bindings/math.lm2#L15405):**

  ```lm2
  math\linear\cglm\glms_ivec3_pack(input_dst input_src input_len)
  ```

  **Implementation in header:** [ivec3.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-97) · [LMX adapter: math.lm2:15394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15394)

  Source: [ivec3.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-97) · [LMX adapter: math.lm2:15394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15394) · [ivec3.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-91) · [LMX adapter: math.lm2:15394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15394)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_31ba2fd71c28ed02).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_print`](../../docs/core_catalog/bindings/math.lm2#L15389)

  **Call shape [`glms_ivec3_print`](../../docs/core_catalog/bindings/math.lm2#L15389):**

  ```lm2
  math\linear\cglm\glms_ivec3_print(input_vec input_ostream)
  ```

  **Implementation in header:** [io.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-70) · [LMX adapter: math.lm2:15383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15383)

  Source: [io.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-70) · [LMX adapter: math.lm2:15383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15383) · [io.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-70) · [LMX adapter: math.lm2:15383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15383)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d8ddb5be0ac3c7cf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_scale`](../../docs/core_catalog/bindings/math.lm2#L15457)

  **Call shape [`glms_ivec3_scale`](../../docs/core_catalog/bindings/math.lm2#L15457):**

  ```lm2
  math\linear\cglm\glms_ivec3_scale(input_v input_s)
  ```

  **Implementation in header:** [ivec3.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-277) · [LMX adapter: math.lm2:15435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15435)

  Source: [ivec3.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-277) · [LMX adapter: math.lm2:15435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15435) · [ivec3.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-272) · [LMX adapter: math.lm2:15435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15435)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_54eb9903a5581250).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_sub`](../../docs/core_catalog/bindings/math.lm2#L11356)

  **Call shape [`glms_ivec3_sub`](../../docs/core_catalog/bindings/math.lm2#L11356):**

  ```lm2
  math\linear\cglm\glms_ivec3_sub(input_a input_b)
  ```

  **Implementation in header:** [ivec3.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-232) · [LMX adapter: math.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11314)

  Source: [ivec3.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-232) · [LMX adapter: math.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11314) · [ivec3.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-226) · [LMX adapter: math.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11314)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4d3055d4f7d7ad99).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L11301)

  **Call shape [`glms_ivec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L11301):**

  ```lm2
  math\linear\cglm\glms_ivec3_subadd(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec3.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-376) · [LMX adapter: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11226)

  Source: [ivec3.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-376) · [LMX adapter: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11226) · [ivec3.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-369) · [LMX adapter: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11226)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_04590704e13869b5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_subadds`](../../docs/core_catalog/bindings/math.lm2#L15532)

  **Call shape [`glms_ivec3_subadds`](../../docs/core_catalog/bindings/math.lm2#L15532):**

  ```lm2
  math\linear\cglm\glms_ivec3_subadds(input_a input_s input_dest)
  ```

  **Implementation in header:** [ivec3.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-393) · [LMX adapter: math.lm2:15485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15485)

  Source: [ivec3.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-393) · [LMX adapter: math.lm2:15485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15485) · [ivec3.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-386) · [LMX adapter: math.lm2:15485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15485)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_24c6ee2bba2e17c1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_subs`](../../docs/core_catalog/bindings/math.lm2#L15464)

  **Call shape [`glms_ivec3_subs`](../../docs/core_catalog/bindings/math.lm2#L15464):**

  ```lm2
  math\linear\cglm\glms_ivec3_subs(input_v input_s)
  ```

  **Implementation in header:** [ivec3.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-247) · [LMX adapter: math.lm2:15435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15435)

  Source: [ivec3.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-247) · [LMX adapter: math.lm2:15435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15435) · [ivec3.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-242) · [LMX adapter: math.lm2:15435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15435)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e7421cc0064257d7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L11310)

  **Call shape [`glms_ivec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L11310):**

  ```lm2
  math\linear\cglm\glms_ivec3_subsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec3.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-478) · [LMX adapter: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11226)

  Source: [ivec3.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-478) · [LMX adapter: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11226) · [ivec3.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-471) · [LMX adapter: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11226)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_16d277ba3bbc26f5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_subsubs`](../../docs/core_catalog/bindings/math.lm2#L15541)

  **Call shape [`glms_ivec3_subsubs`](../../docs/core_catalog/bindings/math.lm2#L15541):**

  ```lm2
  math\linear\cglm\glms_ivec3_subsubs(input_a input_s input_dest)
  ```

  **Implementation in header:** [ivec3.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-495) · [LMX adapter: math.lm2:15485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15485)

  Source: [ivec3.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-495) · [LMX adapter: math.lm2:15485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15485) · [ivec3.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-488) · [LMX adapter: math.lm2:15485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15485)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f51b3a4eb14fe1fd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_unpack`](../../docs/core_catalog/bindings/math.lm2#L15124)

  **Call shape [`glms_ivec3_unpack`](../../docs/core_catalog/bindings/math.lm2#L15124):**

  ```lm2
  math\linear\cglm\glms_ivec3_unpack(input_dst input_src input_len)
  ```

  **Implementation in header:** [ivec3.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-114) · [LMX adapter: math.lm2:15113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15113)

  Source: [ivec3.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-114) · [LMX adapter: math.lm2:15113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15113) · [ivec3.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-108) · [LMX adapter: math.lm2:15113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15113)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_375ef378f51dbb9c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_zero`](../../docs/core_catalog/bindings/math.lm2#L24384)

  **Call shape [`glms_ivec3_zero`](../../docs/core_catalog/bindings/math.lm2#L24384):**

  ```lm2
  math\linear\cglm\glms_ivec3_zero()
  ```

  **Implementation in header:** [ivec3.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-129) · [LMX adapter: math.lm2:24374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24374)

  Source: [ivec3.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=en#line-129) · [LMX adapter: math.lm2:24374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24374)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_17443aa362ded5c2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

<a id="family-iv4"></a>
### Four-component integer vectors

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v`, `src` | Input vectors of 4 integer components (`ivec4`); array `clamp` modifies it in place, while `glms_*` returns a value. |
| `dest` | The resulting vector is written here; accumulating forms such as `addadd` and `muladd` also use its previous value. `glms_*` returns its vector structure by value. |
| `s`, `minVal`, `maxVal` | Scalar arithmetic or fill value; `minVal`/`maxVal` (or `minval`/`maxval`) bound each component. |
| `dst`, `len` | `pack`/`unpack` converts `len` vectors between array and structure representations into `dst`; `mask` selects components for `swizzle`. |

- [`math\linear\glms_ivec4`](../../docs/core_catalog/bindings/math.lm2#L15419)

  init ivec4 using ivec3

  **Result:** destination

  **Call shape [`glms_ivec4`](../../docs/core_catalog/bindings/math.lm2#L15419):**

  ```lm2
  math\linear\cglm\glms_ivec4(input_v3 input_last)
  ```

  <a id="worked-capi_b6e7fd51febd3329"></a>
  **LMX example · `glms_ivec4`**

  Collect the inputs of `glms_ivec4` in one method description.

  ```lm2
  ReadGlmsIvec4:
      math\linear\cglm\ivec3s: v3
      int: last
      return: math\linear\cglm\ivec4s
      run:
          return: math\linear\cglm\glms_ivec4(v3 last)
  ```

  Calling `run` yields a `ivec4s` value that another method of the same input type can receive.

  **Implementation in header:** [ivec4.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-75) · [LMX adapter: math.lm2:15410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15410)

  Source: [ivec4.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-66) · [LMX adapter: math.lm2:15410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15410) · [ivec4.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-75) · [LMX adapter: math.lm2:15410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15410)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b6e7fd51febd3329).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_`](../../docs/core_catalog/bindings/math.lm2#L24568)

  pack an array of ivec4 into an array of ivec4s

  **Call shape [`glms_ivec4_`](../../docs/core_catalog/bindings/math.lm2#L24568):**

  ```lm2
  math\linear\cglm\glms_ivec4_(input_arg1)
  ```

  <details>
  <summary>Implementation in header — source variants (32)</summary>

  - [ivec4.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-90) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec4.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-107) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec4.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-122) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec4.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-135) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec4.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-150) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec4.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-165) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec4.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-180) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec4.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-195) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec4.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-210) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec4.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-225) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec4.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-243) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec4.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-260) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec4.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-277) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec4.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-294) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec4.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-311) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec4.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-328) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec4.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-345) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec4.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-362) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec4.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-379) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec4.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-396) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec4.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-413) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec4.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-430) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec4.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-447) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec4.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-464) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec4.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-481) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec4.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-498) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec4.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-512) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec4.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-525) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec4.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-538) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec4.h:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-553) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec4.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-569) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)
  - [ivec4.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-582) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)

  </details>

  Source: [ivec4.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-81) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548) · [ivec4.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-90) · [LMX adapter: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24548)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bb5145c17ad5307d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_abs`](../../docs/core_catalog/bindings/math.lm2#L11926)

  **Call shape [`glms_ivec4_abs`](../../docs/core_catalog/bindings/math.lm2#L11926):**

  ```lm2
  math\linear\cglm\glms_ivec4_abs(input_v)
  ```

  **Implementation in header:** [ivec4.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-582) · [LMX adapter: math.lm2:11921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11921)

  Source: [ivec4.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-582) · [LMX adapter: math.lm2:11921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11921) · [ivec4.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-577) · [LMX adapter: math.lm2:11921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11921)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2c7bd45b9b324170).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_add`](../../docs/core_catalog/bindings/math.lm2#L11869)

  **Call shape [`glms_ivec4_add`](../../docs/core_catalog/bindings/math.lm2#L11869):**

  ```lm2
  math\linear\cglm\glms_ivec4_add(input_a input_b)
  ```

  **Implementation in header:** [ivec4.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-150) · [LMX adapter: math.lm2:11863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11863)

  Source: [ivec4.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-150) · [LMX adapter: math.lm2:11863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11863) · [ivec4.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-144) · [LMX adapter: math.lm2:11863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11863)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e5702213a24b1ce2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L11783)

  **Call shape [`glms_ivec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L11783):**

  ```lm2
  math\linear\cglm\glms_ivec4_addadd(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec4.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-243) · [LMX adapter: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11775)

  Source: [ivec4.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-243) · [LMX adapter: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11775) · [ivec4.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-236) · [LMX adapter: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11775)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f690030ceddc690b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_addadds`](../../docs/core_catalog/bindings/math.lm2#L15838)

  **Call shape [`glms_ivec4_addadds`](../../docs/core_catalog/bindings/math.lm2#L15838):**

  ```lm2
  math\linear\cglm\glms_ivec4_addadds(input_a input_s input_dest)
  ```

  **Implementation in header:** [ivec4.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-260) · [LMX adapter: math.lm2:15827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15827)

  Source: [ivec4.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-260) · [LMX adapter: math.lm2:15827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15827) · [ivec4.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-253) · [LMX adapter: math.lm2:15827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15827)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2c2d5edf65dcde89).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_adds`](../../docs/core_catalog/bindings/math.lm2#L15792)

  **Call shape [`glms_ivec4_adds`](../../docs/core_catalog/bindings/math.lm2#L15792):**

  ```lm2
  math\linear\cglm\glms_ivec4_adds(input_v input_s)
  ```

  **Implementation in header:** [ivec4.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-165) · [LMX adapter: math.lm2:15784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15784)

  Source: [ivec4.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-165) · [LMX adapter: math.lm2:15784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15784) · [ivec4.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-160) · [LMX adapter: math.lm2:15784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15784)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_716106faa6929ea5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L11792)

  **Call shape [`glms_ivec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L11792):**

  ```lm2
  math\linear\cglm\glms_ivec4_addsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec4.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-413) · [LMX adapter: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11775)

  Source: [ivec4.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-413) · [LMX adapter: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11775) · [ivec4.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-406) · [LMX adapter: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11775)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_786bbd368522c6c5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_addsubs`](../../docs/core_catalog/bindings/math.lm2#L15847)

  **Call shape [`glms_ivec4_addsubs`](../../docs/core_catalog/bindings/math.lm2#L15847):**

  ```lm2
  math\linear\cglm\glms_ivec4_addsubs(input_a input_s input_dest)
  ```

  **Implementation in header:** [ivec4.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-430) · [LMX adapter: math.lm2:15827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15827)

  Source: [ivec4.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-430) · [LMX adapter: math.lm2:15827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15827) · [ivec4.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-423) · [LMX adapter: math.lm2:15827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15827)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_be12bedecf0a3c47).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L15822)

  **Call shape [`glms_ivec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L15822):**

  ```lm2
  math\linear\cglm\glms_ivec4_clamp(input_v input_minVal input_maxVal)
  ```

  **Implementation in header:** [ivec4.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-569) · [LMX adapter: math.lm2:15811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15811)

  Source: [ivec4.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-569) · [LMX adapter: math.lm2:15811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15811) · [ivec4.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-564) · [LMX adapter: math.lm2:15811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15811)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9968aeb1b59c423b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_distance`](../../docs/core_catalog/bindings/math.lm2#L11905)

  **Call shape [`glms_ivec4_distance`](../../docs/core_catalog/bindings/math.lm2#L11905):**

  ```lm2
  math\linear\cglm\glms_ivec4_distance(input_a input_b)
  ```

  **Implementation in header:** [ivec4.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-525) · [LMX adapter: math.lm2:11897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11897)

  Source: [ivec4.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-525) · [LMX adapter: math.lm2:11897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11897) · [ivec4.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-519) · [LMX adapter: math.lm2:11897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11897)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7578ed40e2e2bdb5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L11917)

  **Call shape [`glms_ivec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L11917):**

  ```lm2
  math\linear\cglm\glms_ivec4_distance2(input_a input_b)
  ```

  **Implementation in header:** [ivec4.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-512) · [LMX adapter: math.lm2:11909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11909)

  Source: [ivec4.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-512) · [LMX adapter: math.lm2:11909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11909) · [ivec4.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-506) · [LMX adapter: math.lm2:11909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11909)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a82c8f2ca133bf75).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L11800)

  **Call shape [`glms_ivec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L11800):**

  ```lm2
  math\linear\cglm\glms_ivec4_maxadd(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec4.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-345) · [LMX adapter: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11775)

  Source: [ivec4.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-345) · [LMX adapter: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11775) · [ivec4.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-338) · [LMX adapter: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11775)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9a9904c301a412de).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L11808)

  **Call shape [`glms_ivec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L11808):**

  ```lm2
  math\linear\cglm\glms_ivec4_maxsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec4.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-481) · [LMX adapter: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11775)

  Source: [ivec4.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-481) · [LMX adapter: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11775) · [ivec4.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-474) · [LMX adapter: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11775)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_badebb3422fc47e7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L11875)

  **Call shape [`glms_ivec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L11875):**

  ```lm2
  math\linear\cglm\glms_ivec4_maxv(input_a input_b)
  ```

  **Implementation in header:** [ivec4.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-538) · [LMX adapter: math.lm2:11863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11863)

  Source: [ivec4.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-538) · [LMX adapter: math.lm2:11863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11863) · [ivec4.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-532) · [LMX adapter: math.lm2:11863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11863)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6eed71288f0307d4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L11816)

  **Call shape [`glms_ivec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L11816):**

  ```lm2
  math\linear\cglm\glms_ivec4_minadd(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec4.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-362) · [LMX adapter: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11775)

  Source: [ivec4.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-362) · [LMX adapter: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11775) · [ivec4.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-355) · [LMX adapter: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11775)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3637e7448c3f0b69).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L11824)

  **Call shape [`glms_ivec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L11824):**

  ```lm2
  math\linear\cglm\glms_ivec4_minsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec4.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-498) · [LMX adapter: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11775)

  Source: [ivec4.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-498) · [LMX adapter: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11775) · [ivec4.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-491) · [LMX adapter: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11775)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1ca6aedbbed4095b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_minv`](../../docs/core_catalog/bindings/math.lm2#L11881)

  **Call shape [`glms_ivec4_minv`](../../docs/core_catalog/bindings/math.lm2#L11881):**

  ```lm2
  math\linear\cglm\glms_ivec4_minv(input_a input_b)
  ```

  **Implementation in header:** [ivec4.h:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-553) · [LMX adapter: math.lm2:11863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11863)

  Source: [ivec4.h:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-553) · [LMX adapter: math.lm2:11863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11863) · [ivec4.h:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-547) · [LMX adapter: math.lm2:11863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11863)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b514b53f019ca002).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_mul`](../../docs/core_catalog/bindings/math.lm2#L11887)

  **Call shape [`glms_ivec4_mul`](../../docs/core_catalog/bindings/math.lm2#L11887):**

  ```lm2
  math\linear\cglm\glms_ivec4_mul(input_a input_b)
  ```

  **Implementation in header:** [ivec4.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-210) · [LMX adapter: math.lm2:11863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11863)

  Source: [ivec4.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-210) · [LMX adapter: math.lm2:11863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11863) · [ivec4.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-204) · [LMX adapter: math.lm2:11863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11863)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b8a7f2fc4ec93f09).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L11832)

  **Call shape [`glms_ivec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L11832):**

  ```lm2
  math\linear\cglm\glms_ivec4_muladd(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec4.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-311) · [LMX adapter: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11775)

  Source: [ivec4.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-311) · [LMX adapter: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11775) · [ivec4.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-304) · [LMX adapter: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11775)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0a7f404ba499fa82).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L15856)

  **Call shape [`glms_ivec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L15856):**

  ```lm2
  math\linear\cglm\glms_ivec4_muladds(input_a input_s input_dest)
  ```

  **Implementation in header:** [ivec4.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-328) · [LMX adapter: math.lm2:15827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15827)

  Source: [ivec4.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-328) · [LMX adapter: math.lm2:15827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15827) · [ivec4.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-321) · [LMX adapter: math.lm2:15827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15827)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7698f12dd6b31dce).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L11841)

  **Call shape [`glms_ivec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L11841):**

  ```lm2
  math\linear\cglm\glms_ivec4_mulsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec4.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-447) · [LMX adapter: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11775)

  Source: [ivec4.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-447) · [LMX adapter: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11775) · [ivec4.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-440) · [LMX adapter: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11775)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7adb909e89c13471).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L15865)

  **Call shape [`glms_ivec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L15865):**

  ```lm2
  math\linear\cglm\glms_ivec4_mulsubs(input_a input_s input_dest)
  ```

  **Implementation in header:** [ivec4.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-464) · [LMX adapter: math.lm2:15827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15827)

  Source: [ivec4.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-464) · [LMX adapter: math.lm2:15827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15827) · [ivec4.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-457) · [LMX adapter: math.lm2:15827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15827)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_98948854cad31388).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_one`](../../docs/core_catalog/bindings/math.lm2#L24392)

  **Call shape [`glms_ivec4_one`](../../docs/core_catalog/bindings/math.lm2#L24392):**

  ```lm2
  math\linear\cglm\glms_ivec4_one()
  ```

  **Implementation in header:** [ivec4.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-135) · [LMX adapter: math.lm2:24387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24387)

  Source: [ivec4.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-135) · [LMX adapter: math.lm2:24387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24387)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9de8ca8d56c67faf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_pack`](../../docs/core_catalog/bindings/math.lm2#L15779)

  **Call shape [`glms_ivec4_pack`](../../docs/core_catalog/bindings/math.lm2#L15779):**

  ```lm2
  math\linear\cglm\glms_ivec4_pack(input_dst input_src input_len)
  ```

  **Implementation in header:** [ivec4.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-90) · [LMX adapter: math.lm2:15768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15768)

  Source: [ivec4.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-90) · [LMX adapter: math.lm2:15768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15768) · [ivec4.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-84) · [LMX adapter: math.lm2:15768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15768)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d199febb71634391).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_print`](../../docs/core_catalog/bindings/math.lm2#L15763)

  **Call shape [`glms_ivec4_print`](../../docs/core_catalog/bindings/math.lm2#L15763):**

  ```lm2
  math\linear\cglm\glms_ivec4_print(input_vec input_ostream)
  ```

  **Implementation in header:** [io.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-56) · [LMX adapter: math.lm2:15757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15757)

  Source: [io.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-56) · [LMX adapter: math.lm2:15757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15757) · [io.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-56) · [LMX adapter: math.lm2:15757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15757)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_80afe3662856579e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_scale`](../../docs/core_catalog/bindings/math.lm2#L15799)

  **Call shape [`glms_ivec4_scale`](../../docs/core_catalog/bindings/math.lm2#L15799):**

  ```lm2
  math\linear\cglm\glms_ivec4_scale(input_v input_s)
  ```

  **Implementation in header:** [ivec4.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-225) · [LMX adapter: math.lm2:15784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15784)

  Source: [ivec4.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-225) · [LMX adapter: math.lm2:15784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15784) · [ivec4.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-220) · [LMX adapter: math.lm2:15784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15784)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_04b2526c38b12994).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_sub`](../../docs/core_catalog/bindings/math.lm2#L11893)

  **Call shape [`glms_ivec4_sub`](../../docs/core_catalog/bindings/math.lm2#L11893):**

  ```lm2
  math\linear\cglm\glms_ivec4_sub(input_a input_b)
  ```

  **Implementation in header:** [ivec4.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-180) · [LMX adapter: math.lm2:11863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11863)

  Source: [ivec4.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-180) · [LMX adapter: math.lm2:11863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11863) · [ivec4.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-174) · [LMX adapter: math.lm2:11863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11863)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_53c278f0f54416ae).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L11850)

  **Call shape [`glms_ivec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L11850):**

  ```lm2
  math\linear\cglm\glms_ivec4_subadd(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec4.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-277) · [LMX adapter: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11775)

  Source: [ivec4.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-277) · [LMX adapter: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11775) · [ivec4.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-270) · [LMX adapter: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11775)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c39dd3244c8af110).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_subadds`](../../docs/core_catalog/bindings/math.lm2#L15874)

  **Call shape [`glms_ivec4_subadds`](../../docs/core_catalog/bindings/math.lm2#L15874):**

  ```lm2
  math\linear\cglm\glms_ivec4_subadds(input_a input_s input_dest)
  ```

  **Implementation in header:** [ivec4.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-294) · [LMX adapter: math.lm2:15827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15827)

  Source: [ivec4.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-294) · [LMX adapter: math.lm2:15827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15827) · [ivec4.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-287) · [LMX adapter: math.lm2:15827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15827)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_70d38c807958e3d2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_subs`](../../docs/core_catalog/bindings/math.lm2#L15806)

  **Call shape [`glms_ivec4_subs`](../../docs/core_catalog/bindings/math.lm2#L15806):**

  ```lm2
  math\linear\cglm\glms_ivec4_subs(input_v input_s)
  ```

  **Implementation in header:** [ivec4.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-195) · [LMX adapter: math.lm2:15784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15784)

  Source: [ivec4.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-195) · [LMX adapter: math.lm2:15784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15784) · [ivec4.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-190) · [LMX adapter: math.lm2:15784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15784)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_12917d86a2211145).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L11859)

  **Call shape [`glms_ivec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L11859):**

  ```lm2
  math\linear\cglm\glms_ivec4_subsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [ivec4.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-379) · [LMX adapter: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11775)

  Source: [ivec4.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-379) · [LMX adapter: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11775) · [ivec4.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-372) · [LMX adapter: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11775)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_99f9b24c5df7b1e9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_subsubs`](../../docs/core_catalog/bindings/math.lm2#L15883)

  **Call shape [`glms_ivec4_subsubs`](../../docs/core_catalog/bindings/math.lm2#L15883):**

  ```lm2
  math\linear\cglm\glms_ivec4_subsubs(input_a input_s input_dest)
  ```

  **Implementation in header:** [ivec4.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-396) · [LMX adapter: math.lm2:15827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15827)

  Source: [ivec4.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-396) · [LMX adapter: math.lm2:15827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15827) · [ivec4.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-389) · [LMX adapter: math.lm2:15827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15827)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f22d54d2be3d6ff0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_unpack`](../../docs/core_catalog/bindings/math.lm2#L15557)

  **Call shape [`glms_ivec4_unpack`](../../docs/core_catalog/bindings/math.lm2#L15557):**

  ```lm2
  math\linear\cglm\glms_ivec4_unpack(input_dst input_src input_len)
  ```

  **Implementation in header:** [ivec4.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-107) · [LMX adapter: math.lm2:15546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15546)

  Source: [ivec4.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-107) · [LMX adapter: math.lm2:15546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15546) · [ivec4.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-101) · [LMX adapter: math.lm2:15546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15546)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_be7645672f5c410c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_zero`](../../docs/core_catalog/bindings/math.lm2#L24397)

  **Call shape [`glms_ivec4_zero`](../../docs/core_catalog/bindings/math.lm2#L24397):**

  ```lm2
  math\linear\cglm\glms_ivec4_zero()
  ```

  **Implementation in header:** [ivec4.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-122) · [LMX adapter: math.lm2:24387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24387)

  Source: [ivec4.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=en#line-122) · [LMX adapter: math.lm2:24387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24387)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a1d19ee99e4ea579).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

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

- [`math\linear\glms_perlin_vec2`](../../docs/core_catalog/bindings/math.lm2#L25814)

  Classic perlin noise

  **Result:** perlin noise value

  **Call shape [`glms_perlin_vec2`](../../docs/core_catalog/bindings/math.lm2#L25814):**

  ```lm2
  math\linear\cglm\glms_perlin_vec2(input_point)
  ```

  **Implementation in header:** [noise.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fnoise.h&lang=en#line-53) · [LMX adapter: math.lm2:25807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25807)

  Source: [noise.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fnoise.h&lang=en#line-45) · [LMX adapter: math.lm2:25807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25807) · [noise.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fnoise.h&lang=en#line-53) · [LMX adapter: math.lm2:25807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25807)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e7688779b84e8705).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2`](../../docs/core_catalog/bindings/math.lm2#L27680)

  init vec2 using vec2

  **Result:** destination

  **Call shape [`glms_vec2`](../../docs/core_catalog/bindings/math.lm2#L27680):**

  ```lm2
  math\linear\cglm\glms_vec2(input_v3)
  ```

  <a id="worked-capi_66f80bdb67c7950a"></a>
  **LMX example · `glms_vec2`**

  Collect the inputs of `glms_vec2` in one method description.

  ```lm2
  ReadGlmsVec2:
      math\linear\cglm\vec3s: v3
      return: math\linear\cglm\vec2s
      run:
          return: math\linear\cglm\glms_vec2(v3)
  ```

  Calling `run` yields a `vec2s` value that another method of the same input type can receive.

  **Implementation in header:** [vec2.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-85) · [LMX adapter: math.lm2:27673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27673)

  Source: [vec2.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-77) · [LMX adapter: math.lm2:27673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27673) · [vec2.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-85) · [LMX adapter: math.lm2:27673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27673)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_66f80bdb67c7950a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_`](../../docs/core_catalog/bindings/math.lm2#L9053)

  fill a vector with specified value

  **Result:** dest

  **Call shape [`glms_vec2_`](../../docs/core_catalog/bindings/math.lm2#L9053):**

  ```lm2
  math\linear\cglm\glms_vec2_(input_arg1)
  ```

  <details>
  <summary>Implementation in header — source variants (63)</summary>

  - [vec2-ext.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-54) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2-ext.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-68) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2-ext.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-80) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2-ext.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-91) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2-ext.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-103) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2-ext.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-115) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2-ext.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-126) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2-ext.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-149) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2-ext.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-161) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2-ext.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-187) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2-ext.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-201) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2-ext.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-215) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2-ext.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-229) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2-ext.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-244) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2-ext.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-260) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2-ext.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-276) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2-ext.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-290) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2-ext.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-305) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2-ext.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-319) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2-ext.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-332) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-100) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-117) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-132) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-145) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-161) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-177) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-194) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-207) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-220) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-235) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-250) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-265) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-280) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-295) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-310) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-325) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-340) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-357) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-373) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-389) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-405) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-421) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-437) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-453) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-469) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-485) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-501) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-517) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-533) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-546) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-559) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-573) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-588) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-603) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-616) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2.h:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-629) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2.h:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-644) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-660) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2.h:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-677) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2.h:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-692) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-706) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2.h:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-721) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)
  - [vec2.h:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-743) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)

  </details>

  Source: [vec2-ext.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-46) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045) · [vec2-ext.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-54) · [LMX adapter: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9045)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b9ad6f4297e968b4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_abs`](../../docs/core_catalog/bindings/math.lm2#L25823)

  **Call shape [`glms_vec2_abs`](../../docs/core_catalog/bindings/math.lm2#L25823):**

  ```lm2
  math\linear\cglm\glms_vec2_abs(input_v)
  ```

  **Implementation in header:** [vec2-ext.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-201) · [LMX adapter: math.lm2:25818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25818)

  Source: [vec2-ext.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-201) · [LMX adapter: math.lm2:25818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25818) · [vec2-ext.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-196) · [LMX adapter: math.lm2:25818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25818)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9bf7b55cc4bf30d9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_add`](../../docs/core_catalog/bindings/math.lm2#L25700)

  **Call shape [`glms_vec2_add`](../../docs/core_catalog/bindings/math.lm2#L25700):**

  ```lm2
  math\linear\cglm\glms_vec2_add(input_a input_b)
  ```

  **Implementation in header:** [vec2.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-220) · [LMX adapter: math.lm2:25694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25694)

  Source: [vec2.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-220) · [LMX adapter: math.lm2:25694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25694) · [vec2.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-214) · [LMX adapter: math.lm2:25694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25694)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c63262bdfbd2df91).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L25583)

  **Call shape [`glms_vec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L25583):**

  ```lm2
  math\linear\cglm\glms_vec2_addadd(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec2.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-357) · [LMX adapter: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25575)

  Source: [vec2.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-357) · [LMX adapter: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25575) · [vec2.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-351) · [LMX adapter: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25575)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_29a3ca306e53fa43).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_adds`](../../docs/core_catalog/bindings/math.lm2#L20405)

  **Call shape [`glms_vec2_adds`](../../docs/core_catalog/bindings/math.lm2#L20405):**

  ```lm2
  math\linear\cglm\glms_vec2_adds(input_a input_s)
  ```

  **Implementation in header:** [vec2.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-235) · [LMX adapter: math.lm2:20397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20397)

  Source: [vec2.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-235) · [LMX adapter: math.lm2:20397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20397) · [vec2.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-229) · [LMX adapter: math.lm2:20397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20397)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b8e07de14a0ca3a6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L25591)

  **Call shape [`glms_vec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L25591):**

  ```lm2
  math\linear\cglm\glms_vec2_addsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec2.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-469) · [LMX adapter: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25575)

  Source: [vec2.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-469) · [LMX adapter: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25575) · [vec2.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-463) · [LMX adapter: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25575)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2853a040e2749551).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_center`](../../docs/core_catalog/bindings/math.lm2#L25706)

  **Call shape [`glms_vec2_center`](../../docs/core_catalog/bindings/math.lm2#L25706):**

  ```lm2
  math\linear\cglm\glms_vec2_center(input_a input_b)
  ```

  **Implementation in header:** [vec2.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-588) · [LMX adapter: math.lm2:25694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25694)

  Source: [vec2.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-588) · [LMX adapter: math.lm2:25694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25694) · [vec2.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-582) · [LMX adapter: math.lm2:25694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25694)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_451211045032c1ad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L20507)

  **Call shape [`glms_vec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L20507):**

  ```lm2
  math\linear\cglm\glms_vec2_clamp(input_v input_minVal input_maxVal)
  ```

  **Implementation in header:** [vec2.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-660) · [LMX adapter: math.lm2:20496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20496)

  Source: [vec2.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-660) · [LMX adapter: math.lm2:20496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20496) · [vec2.h:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-655) · [LMX adapter: math.lm2:20496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20496)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e7262b6b427ae35a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_complex_conjugate`](../../docs/core_catalog/bindings/math.lm2#L25690)

  **Call shape [`glms_vec2_complex_conjugate`](../../docs/core_catalog/bindings/math.lm2#L25690):**

  ```lm2
  math\linear\cglm\glms_vec2_complex_conjugate(input_a input_dest)
  ```

  **Implementation in header:** [vec2-ext.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-332) · [LMX adapter: math.lm2:25681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25681)

  Source: [vec2-ext.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-332) · [LMX adapter: math.lm2:25681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25681) · [vec2-ext.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-327) · [LMX adapter: math.lm2:25681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25681)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_446a4b0a596caadd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_complex_div`](../../docs/core_catalog/bindings/math.lm2#L25602)

  **Call shape [`glms_vec2_complex_div`](../../docs/core_catalog/bindings/math.lm2#L25602):**

  ```lm2
  math\linear\cglm\glms_vec2_complex_div(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec2-ext.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-319) · [LMX adapter: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25575)

  Source: [vec2-ext.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-319) · [LMX adapter: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25575) · [vec2-ext.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-313) · [LMX adapter: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25575)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8b0cc0768307d6b9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_complex_mul`](../../docs/core_catalog/bindings/math.lm2#L25613)

  **Call shape [`glms_vec2_complex_mul`](../../docs/core_catalog/bindings/math.lm2#L25613):**

  ```lm2
  math\linear\cglm\glms_vec2_complex_mul(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec2-ext.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-305) · [LMX adapter: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25575)

  Source: [vec2-ext.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-305) · [LMX adapter: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25575) · [vec2-ext.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-299) · [LMX adapter: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25575)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2da922a1aed3167f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_cross`](../../docs/core_catalog/bindings/math.lm2#L25768)

  **Call shape [`glms_vec2_cross`](../../docs/core_catalog/bindings/math.lm2#L25768):**

  ```lm2
  math\linear\cglm\glms_vec2_cross(input_a input_b)
  ```

  **Implementation in header:** [vec2.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-177) · [LMX adapter: math.lm2:25760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25760)

  Source: [vec2.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-177) · [LMX adapter: math.lm2:25760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25760) · [vec2.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-170) · [LMX adapter: math.lm2:25760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25760)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7a389e2953773a8c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cross product](https://en.wikipedia.org/wiki/Cross_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_distance`](../../docs/core_catalog/bindings/math.lm2#L25776)

  **Call shape [`glms_vec2_distance`](../../docs/core_catalog/bindings/math.lm2#L25776):**

  ```lm2
  math\linear\cglm\glms_vec2_distance(input_a input_b)
  ```

  **Implementation in header:** [vec2.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-603) · [LMX adapter: math.lm2:25760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25760)

  Source: [vec2.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-603) · [LMX adapter: math.lm2:25760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25760) · [vec2.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-597) · [LMX adapter: math.lm2:25760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25760)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_240adb1a3f987b6f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L25784)

  **Call shape [`glms_vec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L25784):**

  ```lm2
  math\linear\cglm\glms_vec2_distance2(input_a input_b)
  ```

  **Implementation in header:** [vec2.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-616) · [LMX adapter: math.lm2:25760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25760)

  Source: [vec2.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-616) · [LMX adapter: math.lm2:25760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25760) · [vec2.h:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-610) · [LMX adapter: math.lm2:25760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25760)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e35a79950647b5dd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_div`](../../docs/core_catalog/bindings/math.lm2#L25712)

  **Call shape [`glms_vec2_div`](../../docs/core_catalog/bindings/math.lm2#L25712):**

  ```lm2
  math\linear\cglm\glms_vec2_div(input_a input_b)
  ```

  **Implementation in header:** [vec2.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-325) · [LMX adapter: math.lm2:25694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25694)

  Source: [vec2.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-325) · [LMX adapter: math.lm2:25694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25694) · [vec2.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-319) · [LMX adapter: math.lm2:25694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25694)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a8c4a8ee6c5dacd4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_divs`](../../docs/core_catalog/bindings/math.lm2#L20412)

  **Call shape [`glms_vec2_divs`](../../docs/core_catalog/bindings/math.lm2#L20412):**

  ```lm2
  math\linear\cglm\glms_vec2_divs(input_a input_s)
  ```

  **Implementation in header:** [vec2.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-340) · [LMX adapter: math.lm2:20397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20397)

  Source: [vec2.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-340) · [LMX adapter: math.lm2:20397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20397) · [vec2.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-334) · [LMX adapter: math.lm2:20397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20397)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_15916f463889a6ac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_dot`](../../docs/core_catalog/bindings/math.lm2#L25792)

  **Call shape [`glms_vec2_dot`](../../docs/core_catalog/bindings/math.lm2#L25792):**

  ```lm2
  math\linear\cglm\glms_vec2_dot(input_a input_b)
  ```

  **Implementation in header:** [vec2.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-161) · [LMX adapter: math.lm2:25760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25760)

  Source: [vec2.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-161) · [LMX adapter: math.lm2:25760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25760) · [vec2.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-154) · [LMX adapter: math.lm2:25760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25760)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2e98ac174b5f65d8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Dot product](https://en.wikipedia.org/wiki/Dot_product) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_eq`](../../docs/core_catalog/bindings/math.lm2#L20456)

  **Call shape [`glms_vec2_eq`](../../docs/core_catalog/bindings/math.lm2#L20456):**

  ```lm2
  math\linear\cglm\glms_vec2_eq(input_v input_val)
  ```

  **Implementation in header:** [vec2-ext.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-68) · [LMX adapter: math.lm2:20448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20448)

  Source: [vec2-ext.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-68) · [LMX adapter: math.lm2:20448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20448) · [vec2-ext.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-63) · [LMX adapter: math.lm2:20448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20448)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dbd4f2cf5c5395e3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_eq_all`](../../docs/core_catalog/bindings/math.lm2#L25864)

  **Call shape [`glms_vec2_eq_all`](../../docs/core_catalog/bindings/math.lm2#L25864):**

  ```lm2
  math\linear\cglm\glms_vec2_eq_all(input_v)
  ```

  **Implementation in header:** [vec2-ext.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-91) · [LMX adapter: math.lm2:25858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25858)

  Source: [vec2-ext.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-91) · [LMX adapter: math.lm2:25858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25858) · [vec2-ext.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-87) · [LMX adapter: math.lm2:25858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25858)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_844a65f983593474).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L20464)

  **Call shape [`glms_vec2_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L20464):**

  ```lm2
  math\linear\cglm\glms_vec2_eq_eps(input_v input_val)
  ```

  **Implementation in header:** [vec2-ext.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-80) · [LMX adapter: math.lm2:20448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20448)

  Source: [vec2-ext.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-80) · [LMX adapter: math.lm2:20448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20448) · [vec2-ext.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-75) · [LMX adapter: math.lm2:20448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20448)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0f8df5c981747252).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L25748)

  **Call shape [`glms_vec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L25748):**

  ```lm2
  math\linear\cglm\glms_vec2_eqv(input_a input_b)
  ```

  **Implementation in header:** [vec2-ext.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-103) · [LMX adapter: math.lm2:25740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25740)

  Source: [vec2-ext.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-103) · [LMX adapter: math.lm2:25740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25740) · [vec2-ext.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-98) · [LMX adapter: math.lm2:25740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25740)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e4be5fd895d588db).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L25756)

  **Call shape [`glms_vec2_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L25756):**

  ```lm2
  math\linear\cglm\glms_vec2_eqv_eps(input_a input_b)
  ```

  **Implementation in header:** [vec2-ext.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-115) · [LMX adapter: math.lm2:25740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25740)

  Source: [vec2-ext.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-115) · [LMX adapter: math.lm2:25740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25740) · [vec2-ext.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-110) · [LMX adapter: math.lm2:25740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25740)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8998b675f55f7c13).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_fill`](../../docs/core_catalog/bindings/math.lm2#L9987)

  **Call shape [`glms_vec2_fill`](../../docs/core_catalog/bindings/math.lm2#L9987):**

  ```lm2
  math\linear\cglm\glms_vec2_fill(input_val)
  ```

  **Implementation in header:** [vec2-ext.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-54) · [LMX adapter: math.lm2:9982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9982)

  Source: [vec2-ext.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-54) · [LMX adapter: math.lm2:9982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9982) · [vec2-ext.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-49) · [LMX adapter: math.lm2:9982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9982)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b0aed6727f075498).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_floor`](../../docs/core_catalog/bindings/math.lm2#L25829)

  **Call shape [`glms_vec2_floor`](../../docs/core_catalog/bindings/math.lm2#L25829):**

  ```lm2
  math\linear\cglm\glms_vec2_floor(input_v)
  ```

  **Implementation in header:** [vec2-ext.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-229) · [LMX adapter: math.lm2:25818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25818)

  Source: [vec2-ext.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-229) · [LMX adapter: math.lm2:25818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25818) · [vec2-ext.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-224) · [LMX adapter: math.lm2:25818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25818)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_970663e5033b7e5d).

  **Further reading:** [DevDocs: floor (related C operation)](https://devdocs.io/c/numeric/math/floor) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_fract`](../../docs/core_catalog/bindings/math.lm2#L25834)

  **Call shape [`glms_vec2_fract`](../../docs/core_catalog/bindings/math.lm2#L25834):**

  ```lm2
  math\linear\cglm\glms_vec2_fract(input_v)
  ```

  **Implementation in header:** [vec2-ext.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-215) · [LMX adapter: math.lm2:25818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25818)

  Source: [vec2-ext.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-215) · [LMX adapter: math.lm2:25818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25818) · [vec2-ext.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-210) · [LMX adapter: math.lm2:25818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25818)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_65452a45c072f512).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_isinf`](../../docs/core_catalog/bindings/math.lm2#L25869)

  **Call shape [`glms_vec2_isinf`](../../docs/core_catalog/bindings/math.lm2#L25869):**

  ```lm2
  math\linear\cglm\glms_vec2_isinf(input_v)
  ```

  **Implementation in header:** [vec2-ext.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-161) · [LMX adapter: math.lm2:25858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25858)

  Source: [vec2-ext.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-161) · [LMX adapter: math.lm2:25858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25858) · [vec2-ext.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-157) · [LMX adapter: math.lm2:25858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25858)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dcaa5e3aaceaef76).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_isnan`](../../docs/core_catalog/bindings/math.lm2#L25874)

  **Call shape [`glms_vec2_isnan`](../../docs/core_catalog/bindings/math.lm2#L25874):**

  ```lm2
  math\linear\cglm\glms_vec2_isnan(input_v)
  ```

  **Implementation in header:** [vec2-ext.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-149) · [LMX adapter: math.lm2:25858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25858)

  Source: [vec2-ext.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-149) · [LMX adapter: math.lm2:25858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25858) · [vec2-ext.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-145) · [LMX adapter: math.lm2:25858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25858)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d6664421e77b8d10).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_isvalid`](../../docs/core_catalog/bindings/math.lm2#L25880)

  check if all items are valid number you should only use this in DEBUG mode or very critical asserts

  **Call shape [`glms_vec2_isvalid`](../../docs/core_catalog/bindings/math.lm2#L25880):**

  ```lm2
  math\linear\cglm\glms_vec2_isvalid(input_v)
  ```

  **Implementation in header:** [vec2-ext.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-173) · [LMX adapter: math.lm2:25858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25858)

  Source: [vec2-ext.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-165) · [LMX adapter: math.lm2:25858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25858) · [vec2-ext.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-173) · [LMX adapter: math.lm2:25858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25858)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2f298bb0f68aa142).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_lerp`](../../docs/core_catalog/bindings/math.lm2#L20561)

  **Call shape [`glms_vec2_lerp`](../../docs/core_catalog/bindings/math.lm2#L20561):**

  ```lm2
  math\linear\cglm\glms_vec2_lerp(input_from input_to input_t)
  ```

  **Implementation in header:** [vec2.h:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-677) · [LMX adapter: math.lm2:20553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20553)

  Source: [vec2.h:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-677) · [LMX adapter: math.lm2:20553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20553) · [vec2.h:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-670) · [LMX adapter: math.lm2:20553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20553)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5f68f9bfab7dc3f3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_make`](../../docs/core_catalog/bindings/math.lm2#L8998)

  **Call shape [`glms_vec2_make`](../../docs/core_catalog/bindings/math.lm2#L8998):**

  ```lm2
  math\linear\cglm\glms_vec2_make(input_src)
  ```

  **Implementation in header:** [vec2.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-706) · [LMX adapter: math.lm2:8992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8992)

  Source: [vec2.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-706) · [LMX adapter: math.lm2:8992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8992) · [vec2.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-701) · [LMX adapter: math.lm2:8992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8992)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6d3d3f18eb7d7962).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_max`](../../docs/core_catalog/bindings/math.lm2#L25889)

  **Call shape [`glms_vec2_max`](../../docs/core_catalog/bindings/math.lm2#L25889):**

  ```lm2
  math\linear\cglm\glms_vec2_max(input_v)
  ```

  **Implementation in header:** [vec2-ext.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-126) · [LMX adapter: math.lm2:25884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25884)

  Source: [vec2-ext.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-126) · [LMX adapter: math.lm2:25884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25884) · [vec2-ext.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-122) · [LMX adapter: math.lm2:25884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25884)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_02f65dd15da76318).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L25621)

  **Call shape [`glms_vec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L25621):**

  ```lm2
  math\linear\cglm\glms_vec2_maxadd(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec2.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-421) · [LMX adapter: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25575)

  Source: [vec2.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-421) · [LMX adapter: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25575) · [vec2.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-415) · [LMX adapter: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25575)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_96c19d69469293d3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L25629)

  **Call shape [`glms_vec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L25629):**

  ```lm2
  math\linear\cglm\glms_vec2_maxsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec2.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-517) · [LMX adapter: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25575)

  Source: [vec2.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-517) · [LMX adapter: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25575) · [vec2.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-511) · [LMX adapter: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25575)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2c00c4a50addf0df).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L25718)

  **Call shape [`glms_vec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L25718):**

  ```lm2
  math\linear\cglm\glms_vec2_maxv(input_a input_b)
  ```

  **Implementation in header:** [vec2.h:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-629) · [LMX adapter: math.lm2:25694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25694)

  Source: [vec2.h:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-629) · [LMX adapter: math.lm2:25694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25694) · [vec2.h:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-623) · [LMX adapter: math.lm2:25694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25694)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dd2e188c3e1da98d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_min`](../../docs/core_catalog/bindings/math.lm2#L25895)

  min value of vector

  **Call shape [`glms_vec2_min`](../../docs/core_catalog/bindings/math.lm2#L25895):**

  ```lm2
  math\linear\cglm\glms_vec2_min(input_v)
  ```

  **Implementation in header:** [vec2-ext.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-137) · [LMX adapter: math.lm2:25884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25884)

  Source: [vec2-ext.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-130) · [LMX adapter: math.lm2:25884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25884) · [vec2-ext.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-137) · [LMX adapter: math.lm2:25884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25884)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1867a13ee3c830ec).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L25637)

  **Call shape [`glms_vec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L25637):**

  ```lm2
  math\linear\cglm\glms_vec2_minadd(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec2.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-437) · [LMX adapter: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25575)

  Source: [vec2.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-437) · [LMX adapter: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25575) · [vec2.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-431) · [LMX adapter: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25575)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c09e6bb505ad1b81).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L25645)

  **Call shape [`glms_vec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L25645):**

  ```lm2
  math\linear\cglm\glms_vec2_minsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec2.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-533) · [LMX adapter: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25575)

  Source: [vec2.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-533) · [LMX adapter: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25575) · [vec2.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-527) · [LMX adapter: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25575)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_379835b20a6816f4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_minv`](../../docs/core_catalog/bindings/math.lm2#L25724)

  **Call shape [`glms_vec2_minv`](../../docs/core_catalog/bindings/math.lm2#L25724):**

  ```lm2
  math\linear\cglm\glms_vec2_minv(input_a input_b)
  ```

  **Implementation in header:** [vec2.h:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-644) · [LMX adapter: math.lm2:25694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25694)

  Source: [vec2.h:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-644) · [LMX adapter: math.lm2:25694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25694) · [vec2.h:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-638) · [LMX adapter: math.lm2:25694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25694)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4c04734d61a2e5ab).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_mods`](../../docs/core_catalog/bindings/math.lm2#L20476)

  **Call shape [`glms_vec2_mods`](../../docs/core_catalog/bindings/math.lm2#L20476):**

  ```lm2
  math\linear\cglm\glms_vec2_mods(input_v input_s)
  ```

  **Implementation in header:** [vec2-ext.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-244) · [LMX adapter: math.lm2:20468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20468)

  Source: [vec2-ext.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-244) · [LMX adapter: math.lm2:20468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20468) · [vec2-ext.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-239) · [LMX adapter: math.lm2:20468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20468)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d6085eb278378135).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_mul`](../../docs/core_catalog/bindings/math.lm2#L25730)

  **Call shape [`glms_vec2_mul`](../../docs/core_catalog/bindings/math.lm2#L25730):**

  ```lm2
  math\linear\cglm\glms_vec2_mul(input_a input_b)
  ```

  **Implementation in header:** [vec2.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-280) · [LMX adapter: math.lm2:25694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25694)

  Source: [vec2.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-280) · [LMX adapter: math.lm2:25694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25694) · [vec2.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-274) · [LMX adapter: math.lm2:25694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25694)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9b2e5e684a940b83).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L25653)

  **Call shape [`glms_vec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L25653):**

  ```lm2
  math\linear\cglm\glms_vec2_muladd(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec2.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-389) · [LMX adapter: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25575)

  Source: [vec2.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-389) · [LMX adapter: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25575) · [vec2.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-383) · [LMX adapter: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25575)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2a9e871aa1eb0468).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L20523)

  **Call shape [`glms_vec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L20523):**

  ```lm2
  math\linear\cglm\glms_vec2_muladds(input_a input_s input_dest)
  ```

  **Implementation in header:** [vec2.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-405) · [LMX adapter: math.lm2:20512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20512)

  Source: [vec2.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-405) · [LMX adapter: math.lm2:20512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20512) · [vec2.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-399) · [LMX adapter: math.lm2:20512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20512)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a2cf06b9cdde0a3e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L25661)

  **Call shape [`glms_vec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L25661):**

  ```lm2
  math\linear\cglm\glms_vec2_mulsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec2.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-485) · [LMX adapter: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25575)

  Source: [vec2.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-485) · [LMX adapter: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25575) · [vec2.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-479) · [LMX adapter: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25575)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0ebe9c94a3203416).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L20532)

  **Call shape [`glms_vec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L20532):**

  ```lm2
  math\linear\cglm\glms_vec2_mulsubs(input_a input_s input_dest)
  ```

  **Implementation in header:** [vec2.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-501) · [LMX adapter: math.lm2:20512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20512)

  Source: [vec2.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-501) · [LMX adapter: math.lm2:20512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20512) · [vec2.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-495) · [LMX adapter: math.lm2:20512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20512)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fb2718ce7d4af2bc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_negate`](../../docs/core_catalog/bindings/math.lm2#L25839)

  **Call shape [`glms_vec2_negate`](../../docs/core_catalog/bindings/math.lm2#L25839):**

  ```lm2
  math\linear\cglm\glms_vec2_negate(input_v)
  ```

  **Implementation in header:** [vec2.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-546) · [LMX adapter: math.lm2:25818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25818)

  Source: [vec2.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-546) · [LMX adapter: math.lm2:25818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25818) · [vec2.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-541) · [LMX adapter: math.lm2:25818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25818)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7579391013c6b047).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L25900)

  **Call shape [`glms_vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L25900):**

  ```lm2
  math\linear\cglm\glms_vec2_norm(input_v)
  ```

  **Implementation in header:** [vec2.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-207) · [LMX adapter: math.lm2:25884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25884)

  Source: [vec2.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-207) · [LMX adapter: math.lm2:25884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25884) · [vec2.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-201) · [LMX adapter: math.lm2:25884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25884)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_43d031813649a84e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_norm2`](../../docs/core_catalog/bindings/math.lm2#L25906)

  **Call shape [`glms_vec2_norm2`](../../docs/core_catalog/bindings/math.lm2#L25906):**

  ```lm2
  math\linear\cglm\glms_vec2_norm2(input_v)
  ```

  **Implementation in header:** [vec2.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-194) · [LMX adapter: math.lm2:25884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25884)

  Source: [vec2.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-194) · [LMX adapter: math.lm2:25884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25884) · [vec2.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-188) · [LMX adapter: math.lm2:25884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25884)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5ddda5006cd3f2be).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_normalize`](../../docs/core_catalog/bindings/math.lm2#L25844)

  **Call shape [`glms_vec2_normalize`](../../docs/core_catalog/bindings/math.lm2#L25844):**

  ```lm2
  math\linear\cglm\glms_vec2_normalize(input_v)
  ```

  **Implementation in header:** [vec2.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-559) · [LMX adapter: math.lm2:25818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25818)

  Source: [vec2.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-559) · [LMX adapter: math.lm2:25818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25818) · [vec2.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-554) · [LMX adapter: math.lm2:25818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25818)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d0738e2cd1deaeed).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_one`](../../docs/core_catalog/bindings/math.lm2#L24492)

  **Call shape [`glms_vec2_one`](../../docs/core_catalog/bindings/math.lm2#L24492):**

  ```lm2
  math\linear\cglm\glms_vec2_one()
  ```

  **Implementation in header:** [vec2.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-145) · [LMX adapter: math.lm2:24487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24487)

  Source: [vec2.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-145) · [LMX adapter: math.lm2:24487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24487)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0b0143f4f2bbd4b6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_pack`](../../docs/core_catalog/bindings/math.lm2#L20392)

  **Call shape [`glms_vec2_pack`](../../docs/core_catalog/bindings/math.lm2#L20392):**

  ```lm2
  math\linear\cglm\glms_vec2_pack(input_dst input_src input_len)
  ```

  **Implementation in header:** [vec2.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-100) · [LMX adapter: math.lm2:20381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20381)

  Source: [vec2.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-100) · [LMX adapter: math.lm2:20381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20381) · [vec2.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-94) · [LMX adapter: math.lm2:20381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_af6f4bf1c2fa4fd7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_print`](../../docs/core_catalog/bindings/math.lm2#L20376)

  **Call shape [`glms_vec2_print`](../../docs/core_catalog/bindings/math.lm2#L20376):**

  ```lm2
  math\linear\cglm\glms_vec2_print(input_vec input_ostream)
  ```

  **Implementation in header:** [io.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-77) · [LMX adapter: math.lm2:20370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20370)

  Source: [io.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-77) · [LMX adapter: math.lm2:20370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20370) · [io.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-77) · [LMX adapter: math.lm2:20370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20370)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bce2e49332aeb36b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_reflect`](../../docs/core_catalog/bindings/math.lm2#L25934)

  **Call shape [`glms_vec2_reflect`](../../docs/core_catalog/bindings/math.lm2#L25934):**

  ```lm2
  math\linear\cglm\glms_vec2_reflect(input_v input_n)
  ```

  **Implementation in header:** [vec2.h:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-721) · [LMX adapter: math.lm2:25928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25928)

  Source: [vec2.h:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-721) · [LMX adapter: math.lm2:25928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25928) · [vec2.h:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-721) · [LMX adapter: math.lm2:25928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25928)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_150ee855018e3350).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_refract`](../../docs/core_catalog/bindings/math.lm2#L20580)

  **Call shape [`glms_vec2_refract`](../../docs/core_catalog/bindings/math.lm2#L20580):**

  ```lm2
  math\linear\cglm\glms_vec2_refract(input_v input_n input_eta input_dest)
  ```

  **Implementation in header:** [vec2.h:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-743) · [LMX adapter: math.lm2:20566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20566)

  Source: [vec2.h:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-743) · [LMX adapter: math.lm2:20566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20566) · [vec2.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-737) · [LMX adapter: math.lm2:20566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20566)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6bc7bfbeff5edf80).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_rotate`](../../docs/core_catalog/bindings/math.lm2#L20444)

  **Call shape [`glms_vec2_rotate`](../../docs/core_catalog/bindings/math.lm2#L20444):**

  ```lm2
  math\linear\cglm\glms_vec2_rotate(input_v input_angle)
  ```

  **Implementation in header:** [vec2.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-573) · [LMX adapter: math.lm2:20436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20436)

  Source: [vec2.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-573) · [LMX adapter: math.lm2:20436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20436) · [vec2.h:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-568) · [LMX adapter: math.lm2:20436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20436)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_52b82817fa5f76cc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L20483)

  **Call shape [`glms_vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L20483):**

  ```lm2
  math\linear\cglm\glms_vec2_scale(input_v input_s)
  ```

  **Implementation in header:** [vec2.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-295) · [LMX adapter: math.lm2:20468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20468)

  Source: [vec2.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-295) · [LMX adapter: math.lm2:20468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20468) · [vec2.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-290) · [LMX adapter: math.lm2:20468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20468)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bc9ecc484b4667f8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_scale_as`](../../docs/core_catalog/bindings/math.lm2#L20491)

  **Call shape [`glms_vec2_scale_as`](../../docs/core_catalog/bindings/math.lm2#L20491):**

  ```lm2
  math\linear\cglm\glms_vec2_scale_as(input_v input_s)
  ```

  **Implementation in header:** [vec2.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-310) · [LMX adapter: math.lm2:20468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20468)

  Source: [vec2.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-310) · [LMX adapter: math.lm2:20468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20468) · [vec2.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-305) · [LMX adapter: math.lm2:20468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20468)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c824c0b0a84a2f1e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_sign`](../../docs/core_catalog/bindings/math.lm2#L25849)

  **Call shape [`glms_vec2_sign`](../../docs/core_catalog/bindings/math.lm2#L25849):**

  ```lm2
  math\linear\cglm\glms_vec2_sign(input_v)
  ```

  **Implementation in header:** [vec2-ext.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-187) · [LMX adapter: math.lm2:25818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25818)

  Source: [vec2-ext.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-187) · [LMX adapter: math.lm2:25818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25818) · [vec2-ext.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-182) · [LMX adapter: math.lm2:25818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25818)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9aa3cd0b583f7371).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_sqrt`](../../docs/core_catalog/bindings/math.lm2#L25854)

  **Call shape [`glms_vec2_sqrt`](../../docs/core_catalog/bindings/math.lm2#L25854):**

  ```lm2
  math\linear\cglm\glms_vec2_sqrt(input_v)
  ```

  **Implementation in header:** [vec2-ext.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-290) · [LMX adapter: math.lm2:25818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25818)

  Source: [vec2-ext.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-290) · [LMX adapter: math.lm2:25818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25818) · [vec2-ext.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-285) · [LMX adapter: math.lm2:25818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25818)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c307186d531311fc).

  **Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_step`](../../docs/core_catalog/bindings/math.lm2#L25803)

  **Call shape [`glms_vec2_step`](../../docs/core_catalog/bindings/math.lm2#L25803):**

  ```lm2
  math\linear\cglm\glms_vec2_step(input_edge input_x)
  ```

  **Implementation in header:** [vec2.h:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-692) · [LMX adapter: math.lm2:25796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25796)

  Source: [vec2.h:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-692) · [LMX adapter: math.lm2:25796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25796) · [vec2.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-686) · [LMX adapter: math.lm2:25796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25796)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_12317491c1846fe6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_stepr`](../../docs/core_catalog/bindings/math.lm2#L20432)

  **Call shape [`glms_vec2_stepr`](../../docs/core_catalog/bindings/math.lm2#L20432):**

  ```lm2
  math\linear\cglm\glms_vec2_stepr(input_edge input_x)
  ```

  **Implementation in header:** [vec2-ext.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-276) · [LMX adapter: math.lm2:20423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20423)

  Source: [vec2-ext.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-276) · [LMX adapter: math.lm2:20423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20423) · [vec2-ext.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-270) · [LMX adapter: math.lm2:20423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20423)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6a73e2f9c73a89bd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_steps`](../../docs/core_catalog/bindings/math.lm2#L14544)

  **Call shape [`glms_vec2_steps`](../../docs/core_catalog/bindings/math.lm2#L14544):**

  ```lm2
  math\linear\cglm\glms_vec2_steps(input_edge input_x)
  ```

  **Implementation in header:** [vec2-ext.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-260) · [LMX adapter: math.lm2:14535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14535)

  Source: [vec2-ext.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-260) · [LMX adapter: math.lm2:14535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14535) · [vec2-ext.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=en#line-254) · [LMX adapter: math.lm2:14535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14535)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_81c0d7cb70619b4f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L25736)

  **Call shape [`glms_vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L25736):**

  ```lm2
  math\linear\cglm\glms_vec2_sub(input_a input_b)
  ```

  **Implementation in header:** [vec2.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-250) · [LMX adapter: math.lm2:25694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25694)

  Source: [vec2.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-250) · [LMX adapter: math.lm2:25694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25694) · [vec2.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-244) · [LMX adapter: math.lm2:25694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25694)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_319fbc87d2f7c946).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L25669)

  **Call shape [`glms_vec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L25669):**

  ```lm2
  math\linear\cglm\glms_vec2_subadd(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec2.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-373) · [LMX adapter: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25575)

  Source: [vec2.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-373) · [LMX adapter: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25575) · [vec2.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-367) · [LMX adapter: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25575)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_19a4351380e847c0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_subs`](../../docs/core_catalog/bindings/math.lm2#L20419)

  **Call shape [`glms_vec2_subs`](../../docs/core_catalog/bindings/math.lm2#L20419):**

  ```lm2
  math\linear\cglm\glms_vec2_subs(input_a input_s)
  ```

  **Implementation in header:** [vec2.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-265) · [LMX adapter: math.lm2:20397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20397)

  Source: [vec2.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-265) · [LMX adapter: math.lm2:20397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20397) · [vec2.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-259) · [LMX adapter: math.lm2:20397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20397)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2b5851bf44a68274).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L25677)

  **Call shape [`glms_vec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L25677):**

  ```lm2
  math\linear\cglm\glms_vec2_subsub(input_a input_b input_dest)
  ```

  **Implementation in header:** [vec2.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-453) · [LMX adapter: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25575)

  Source: [vec2.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-453) · [LMX adapter: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25575) · [vec2.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-447) · [LMX adapter: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25575)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b845c40ba807418d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_unpack`](../../docs/core_catalog/bindings/math.lm2#L19995)

  **Call shape [`glms_vec2_unpack`](../../docs/core_catalog/bindings/math.lm2#L19995):**

  ```lm2
  math\linear\cglm\glms_vec2_unpack(input_dst input_src input_len)
  ```

  **Implementation in header:** [vec2.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-117) · [LMX adapter: math.lm2:19984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19984)

  Source: [vec2.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-117) · [LMX adapter: math.lm2:19984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19984) · [vec2.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-111) · [LMX adapter: math.lm2:19984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19984)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_25b0be152f3f7409).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_zero`](../../docs/core_catalog/bindings/math.lm2#L24497)

  **Call shape [`glms_vec2_zero`](../../docs/core_catalog/bindings/math.lm2#L24497):**

  ```lm2
  math\linear\cglm\glms_vec2_zero()
  ```

  **Implementation in header:** [vec2.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-132) · [LMX adapter: math.lm2:24487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24487)

  Source: [vec2.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=en#line-132) · [LMX adapter: math.lm2:24487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24487)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_16ea3c649ce85359).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
