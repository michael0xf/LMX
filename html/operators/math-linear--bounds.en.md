# Bounds, intersections and visibility

Bounds, intersections and visibility — the cglm and libfixmatrix libraries.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\linear`.

Bounding volumes simplify object selection: an AABB specifies axis intervals, a sphere a center and radius, and a frustum the camera's visible region. Choose intersection or full containment according to the task.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lm2) · [Example](../../docs/core_catalog/bindings/help/extras_cglm.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8826) | Vectors, matrices, quaternions and graphics transforms. |
| libfixmatrix | [Help](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lm2) · [Example](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L32954) | Small matrices, vectors and quaternions built on libfixmath Q16.16 values. |

<a id="purpose-bounds"></a>
## Bounds, intersections and visibility


<a id="family-fixed"></a>
### Q16.16 calculations

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `n` | Q16.16 arrays and the number of elements used. |
| `a_stride`, `b_stride` | Distance between elements, measured in `fix16_t` elements. |
| `dest`, `tmp`, `size` | For `fa16_unalias`: destination, temporary buffer and region size in bytes. |

- [`math\linear\fa16_dot`](../../docs/core_catalog/bindings/math.lm2#L33073)

  Calculates the dotproduct of two vectors of size n. If overflow happens, returns fix16_overflow.

  **Call shape [`fa16_dot`](../../docs/core_catalog/bindings/math.lm2#L33073):**

  ```lm2
  math\linear\libfixmatrix\fa16_dot(input_a input_a_stride input_b input_b_stride input_n)
  ```

  **C implementation — source variants:** [fixarray.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=en#line-8) · [fixarray.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=en#line-40)

  Source: [fixarray.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.h&lang=en#line-8) · [LMX adapter: math.lm2:33058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33058) · [fixarray.h:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.h&lang=en#line-10) · [LMX adapter: math.lm2:33058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33058)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_b300240bbb38e718).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Dot product](https://en.wikipedia.org/wiki/Dot_product) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)

- [`math\linear\fa16_norm`](../../docs/core_catalog/bindings/math.lm2#L33088)

  Calculates the norm of a vector of size n.

  **Call shape [`fa16_norm`](../../docs/core_catalog/bindings/math.lm2#L33088):**

  ```lm2
  math\linear\libfixmatrix\fa16_norm(input_a input_a_stride input_n)
  ```

  <a id="worked-capi_c894517d45a4f507"></a>
  **LMX example · `fa16_norm`**

  Collect the inputs of `fa16_norm` in one method description.

  ```lm2
  ReadFa16Norm:
      const: @math\linear\libfixmatrix\fix16_t: a
      uint_fast8_t: a_stride n
      return: math\linear\libfixmatrix\fix16_t
      run:
          return: math\linear\libfixmatrix\fa16_norm(a a_stride n)
  ```

  Calling `run` yields a `fix16_t` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  Calculates the norm of a vector

  </details>

  **C implementation — source variants:** [fixarray.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=en#line-121) · [fixarray.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=en#line-161)

  Source: [fixarray.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=en#line-120) · [fixarray.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.h&lang=en#line-14) · [LMX adapter: math.lm2:33078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33078)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_c894517d45a4f507).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)

- [`math\linear\fa16_unalias`](../../docs/core_catalog/bindings/math.lm2#L33053)

  Unalias function arguments using a temporary storage if necessary (not really related to arrays, but common to fixquat/fixvector/fixmatrix)

  **Call shape [`fa16_unalias`](../../docs/core_catalog/bindings/math.lm2#L33053):**

  ```lm2
  math\linear\libfixmatrix\fa16_unalias(input_dest input_a input_b input_tmp input_size)
  ```

  **C implementation:** [fixarray.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=en#line-199)

  Source: [fixarray.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.h&lang=en#line-17) · [LMX adapter: math.lm2:33040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33040) · [fixarray.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.h&lang=en#line-19) · [LMX adapter: math.lm2:33040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33040)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_4640c8884ca5e34b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)

<a id="family-boxes"></a>
### Axis-aligned bounds

| Arguments | Meaning and use |
| --- | --- |
| `box`, `aabb`, `other`, `box1`, `box2`, `aabb1`, `aabb2` | An AABB is specified by two corners: minimum and maximum, each with two or three coordinates. |
| `cropBox`, `cropAabb`, `clampBox`, `clampAabb` | Bounds used to intersect or clamp the resulting AABB. |
| `point`, `m` | Point to test, or the bounds transformation matrix. |
| `dest` | Storage for the two resulting corners; `glms_*` returns a structure by value. |

- [`math\linear\aabb2d_aabb`](../../docs/core_catalog/bindings/math.lm2#L24777)

  check if two AABB intersects

  **Call shape [`glm_aabb2d_aabb`](../../docs/core_catalog/bindings/math.lm2#L24777):**

  ```lm2
  math\linear\cglm\aabb2d_aabb(input_aabb input_other)
  ```

  **Implementation in header:** [aabb2d.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-216) · [LMX adapter: math.lm2:24770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24770)

  Source: [aabb2d.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-208) · [LMX adapter: math.lm2:24770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24770) · [aabb2d.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-216) · [LMX adapter: math.lm2:24770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24770)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6ce50acf2815dffb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb2d_center`](../../docs/core_catalog/bindings/math.lm2#L19913)

  computes center point of AABB

  **Call shape [`glm_aabb2d_center`](../../docs/core_catalog/bindings/math.lm2#L19913):**

  ```lm2
  math\linear\cglm\aabb2d_center(input_aabb input_dest)
  ```

  **Implementation in header:** [aabb2d.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-204) · [LMX adapter: math.lm2:19906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19906)

  Source: [aabb2d.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-196) · [LMX adapter: math.lm2:19906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19906) · [aabb2d.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-204) · [LMX adapter: math.lm2:19906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19906)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e64e049e0b8ec2ac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb2d_circle`](../../docs/core_catalog/bindings/math.lm2#L19968)

  check if AABB intersects with a circle

  **Call shape [`glm_aabb2d_circle`](../../docs/core_catalog/bindings/math.lm2#L19968):**

  ```lm2
  math\linear\cglm\aabb2d_circle(input_aabb input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Circle Representation in cglm: [center.x, center.y, radii]

  </details>

  **Implementation in header:** [aabb2d.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-231) · [LMX adapter: math.lm2:19960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19960)

  Source: [aabb2d.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-221) · [LMX adapter: math.lm2:19960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19960) · [aabb2d.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-231) · [LMX adapter: math.lm2:19960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19960)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_34995e756c6c080b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb2d_contains`](../../docs/core_catalog/bindings/math.lm2#L24784)

  check if AABB contains other AABB

  **Call shape [`glm_aabb2d_contains`](../../docs/core_catalog/bindings/math.lm2#L24784):**

  ```lm2
  math\linear\cglm\aabb2d_contains(input_aabb input_other)
  ```

  **Implementation in header:** [aabb2d.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-265) · [LMX adapter: math.lm2:24770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24770)

  Source: [aabb2d.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-257) · [LMX adapter: math.lm2:24770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24770) · [aabb2d.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-265) · [LMX adapter: math.lm2:24770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24770)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6f20727aa6b2a2f8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb2d_copy`](../../docs/core_catalog/bindings/math.lm2#L24760)

  copy all members of [aabb] to [dest]

  **Call shape [`glm_aabb2d_copy`](../../docs/core_catalog/bindings/math.lm2#L24760):**

  ```lm2
  math\linear\cglm\aabb2d_copy(input_aabb input_dest)
  ```

  **Implementation in header:** [aabb2d.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-38) · [LMX adapter: math.lm2:24754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24754)

  Source: [aabb2d.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-30) · [LMX adapter: math.lm2:24754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24754) · [aabb2d.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-38) · [LMX adapter: math.lm2:24754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24754)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0add44387619f4c9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb2d_crop`](../../docs/core_catalog/bindings/math.lm2#L24743)

  crops a bounding aabb with another one.

  **Call shape [`glm_aabb2d_crop`](../../docs/core_catalog/bindings/math.lm2#L24743):**

  ```lm2
  math\linear\cglm\aabb2d_crop(input_aabb input_cropAabb input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this could be useful for getting a baabb which fits with view frustum and
  object bounding aabbes. In this case you crop view frustum aabb with objects
  aabb

  </details>

  **Implementation in header:** [aabb2d.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-108) · [LMX adapter: math.lm2:24736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24736)

  Source: [aabb2d.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-95) · [LMX adapter: math.lm2:24736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24736) · [aabb2d.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-108) · [LMX adapter: math.lm2:24736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24736)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fc7e439f92baee43).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb2d_crop_until`](../../docs/core_catalog/bindings/math.lm2#L24724)

  crops a bounding aabb with another one.

  **Call shape [`glm_aabb2d_crop_until`](../../docs/core_catalog/bindings/math.lm2#L24724):**

  ```lm2
  math\linear\cglm\aabb2d_crop_until(input_aabb input_cropAabb input_clampAabb input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this could be useful for getting a baabb which fits with view frustum and
  object bounding aabbes. In this case you crop view frustum aabb with objects
  aabb

  </details>

  **Implementation in header:** [aabb2d.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-130) · [LMX adapter: math.lm2:24716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24716)

  Source: [aabb2d.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-116) · [LMX adapter: math.lm2:24716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24716) · [aabb2d.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-130) · [LMX adapter: math.lm2:24716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24716)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cff46a17191757e3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb2d_diag`](../../docs/core_catalog/bindings/math.lm2#L24820)

  distance between of min and max

  **Call shape [`glm_aabb2d_diag`](../../docs/core_catalog/bindings/math.lm2#L24820):**

  ```lm2
  math\linear\cglm\aabb2d_diag(input_aabb)
  ```

  **Implementation in header:** [aabb2d.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-169) · [LMX adapter: math.lm2:24814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24814)

  Source: [aabb2d.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-162) · [LMX adapter: math.lm2:24814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24814) · [aabb2d.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-169) · [LMX adapter: math.lm2:24814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24814)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d17d15fc291b7f13).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb2d_invalidate`](../../docs/core_catalog/bindings/math.lm2#L24854)

  invalidate AABB min and max values

  **Call shape [`glm_aabb2d_invalidate`](../../docs/core_catalog/bindings/math.lm2#L24854):**

  ```lm2
  math\linear\cglm\aabb2d_invalidate(input_aabb)
  ```

  **Implementation in header:** [aabb2d.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-145) · [LMX adapter: math.lm2:24849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24849)

  Source: [aabb2d.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-138) · [LMX adapter: math.lm2:24849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24849) · [aabb2d.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-145) · [LMX adapter: math.lm2:24849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24849)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1790d63a15ce56cd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb2d_isvalid`](../../docs/core_catalog/bindings/math.lm2#L24810)

  check if AABB is valid or not

  **Call shape [`glm_aabb2d_isvalid`](../../docs/core_catalog/bindings/math.lm2#L24810):**

  ```lm2
  math\linear\cglm\aabb2d_isvalid(input_aabb)
  ```

  **Implementation in header:** [aabb2d.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-157) · [LMX adapter: math.lm2:24804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24804)

  Source: [aabb2d.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-150) · [LMX adapter: math.lm2:24804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24804) · [aabb2d.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-157) · [LMX adapter: math.lm2:24804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24804)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0059f91b7a1d57b8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb2d_merge`](../../docs/core_catalog/bindings/math.lm2#L24705)

  merges two AABB bounding aabb and creates new one

  **Call shape [`glm_aabb2d_merge`](../../docs/core_catalog/bindings/math.lm2#L24705):**

  ```lm2
  math\linear\cglm\aabb2d_merge(input_aabb1 input_aabb2 input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  two aabb must be in same space, if one of aabb is in different space then
  you should consider to convert it's space by glm_aabb_space

  </details>

  **Implementation in header:** [aabb2d.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-87) · [LMX adapter: math.lm2:24698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24698)

  Source: [aabb2d.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-75) · [LMX adapter: math.lm2:24698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24698) · [aabb2d.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-87) · [LMX adapter: math.lm2:24698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24698)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_366cbd151b20ae34).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb2d_point`](../../docs/core_catalog/bindings/math.lm2#L19944)

  check if point is inside of AABB

  **Call shape [`glm_aabb2d_point`](../../docs/core_catalog/bindings/math.lm2#L19944):**

  ```lm2
  math\linear\cglm\aabb2d_point(input_aabb input_point)
  ```

  **Implementation in header:** [aabb2d.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-252) · [LMX adapter: math.lm2:19936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19936)

  Source: [aabb2d.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-244) · [LMX adapter: math.lm2:19936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19936) · [aabb2d.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-252) · [LMX adapter: math.lm2:19936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19936)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c41524256d026b3c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb2d_radius`](../../docs/core_catalog/bindings/math.lm2#L24826)

  radius of sphere which surrounds AABB

  **Call shape [`glm_aabb2d_radius`](../../docs/core_catalog/bindings/math.lm2#L24826):**

  ```lm2
  math\linear\cglm\aabb2d_radius(input_aabb)
  ```

  **Implementation in header:** [aabb2d.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-192) · [LMX adapter: math.lm2:24814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24814)

  Source: [aabb2d.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-185) · [LMX adapter: math.lm2:24814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24814) · [aabb2d.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-192) · [LMX adapter: math.lm2:24814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24814)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_70c7cdf81efebe28).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb2d_sizev`](../../docs/core_catalog/bindings/math.lm2#L19920)

  size of aabb

  **Call shape [`glm_aabb2d_sizev`](../../docs/core_catalog/bindings/math.lm2#L19920):**

  ```lm2
  math\linear\cglm\aabb2d_sizev(input_aabb input_dest)
  ```

  **Implementation in header:** [aabb2d.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-181) · [LMX adapter: math.lm2:19906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19906)

  Source: [aabb2d.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-173) · [LMX adapter: math.lm2:19906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19906) · [aabb2d.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-181) · [LMX adapter: math.lm2:19906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19906)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4fbb723693997f13).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb2d_transform`](../../docs/core_catalog/bindings/math.lm2#L19894)

  apply transform to Axis-Aligned Bounding aabb

  **Call shape [`glm_aabb2d_transform`](../../docs/core_catalog/bindings/math.lm2#L19894):**

  ```lm2
  math\linear\cglm\aabb2d_transform(input_aabb input_m input_dest)
  ```

  **Implementation in header:** [aabb2d.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-52) · [LMX adapter: math.lm2:19885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19885)

  Source: [aabb2d.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-43) · [LMX adapter: math.lm2:19885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19885) · [aabb2d.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-52) · [LMX adapter: math.lm2:19885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19885)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5dc151aaf118ea24).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb2d_zero`](../../docs/core_catalog/bindings/math.lm2#L24860)

  make [aabb] zero

  **Call shape [`glm_aabb2d_zero`](../../docs/core_catalog/bindings/math.lm2#L24860):**

  ```lm2
  math\linear\cglm\aabb2d_zero(input_aabb)
  ```

  **Implementation in header:** [aabb2d.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-25) · [LMX adapter: math.lm2:24849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24849)

  Source: [aabb2d.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-18) · [LMX adapter: math.lm2:24849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24849) · [aabb2d.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-25) · [LMX adapter: math.lm2:24849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24849)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_04a567549c3a0f39).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb_aabb`](../../docs/core_catalog/bindings/math.lm2#L26002)

  check if two AABB intersects

  **Call shape [`glm_aabb_aabb`](../../docs/core_catalog/bindings/math.lm2#L26002):**

  ```lm2
  math\linear\cglm\aabb_aabb(input_box input_other)
  ```

  **Implementation in header:** [box.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-219) · [LMX adapter: math.lm2:25995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25995)

  Source: [box.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-211) · [LMX adapter: math.lm2:25995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25995) · [box.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-219) · [LMX adapter: math.lm2:25995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25995)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_164da08c98386c28).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb_center`](../../docs/core_catalog/bindings/math.lm2#L20879)

  computes center point of AABB

  **Call shape [`glm_aabb_center`](../../docs/core_catalog/bindings/math.lm2#L20879):**

  ```lm2
  math\linear\cglm\aabb_center(input_box input_dest)
  ```

  **Implementation in header:** [box.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-207) · [LMX adapter: math.lm2:20872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20872)

  Source: [box.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-199) · [LMX adapter: math.lm2:20872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20872) · [box.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-207) · [LMX adapter: math.lm2:20872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20872)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c5e656cb24232502).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb_contains`](../../docs/core_catalog/bindings/math.lm2#L26009)

  check if AABB contains other AABB

  **Call shape [`glm_aabb_contains`](../../docs/core_catalog/bindings/math.lm2#L26009):**

  ```lm2
  math\linear\cglm\aabb_contains(input_box input_other)
  ```

  **Implementation in header:** [box.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-275) · [LMX adapter: math.lm2:25995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25995)

  Source: [box.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-267) · [LMX adapter: math.lm2:25995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25995) · [box.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-275) · [LMX adapter: math.lm2:25995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25995)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cc7b4afeb969b474).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb_crop`](../../docs/core_catalog/bindings/math.lm2#L25984)

  crops a bounding box with another one.

  **Call shape [`glm_aabb_crop`](../../docs/core_catalog/bindings/math.lm2#L25984):**

  ```lm2
  math\linear\cglm\aabb_crop(input_box input_cropBox input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this could be useful for getting a bbox which fits with view frustum and
  object bounding boxes. In this case you crop view frustum box with objects
  box

  </details>

  **Implementation in header:** [box.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-88) · [LMX adapter: math.lm2:25977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25977)

  Source: [box.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-75) · [LMX adapter: math.lm2:25977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25977) · [box.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-88) · [LMX adapter: math.lm2:25977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25977)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d993c328a052268e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb_crop_until`](../../docs/core_catalog/bindings/math.lm2#L25965)

  crops a bounding box with another one.

  **Call shape [`glm_aabb_crop_until`](../../docs/core_catalog/bindings/math.lm2#L25965):**

  ```lm2
  math\linear\cglm\aabb_crop_until(input_box input_cropBox input_clampBox input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this could be useful for getting a bbox which fits with view frustum and
  object bounding boxes. In this case you crop view frustum box with objects
  box

  </details>

  **Implementation in header:** [box.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-112) · [LMX adapter: math.lm2:25957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25957)

  Source: [box.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-98) · [LMX adapter: math.lm2:25957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25957) · [box.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-112) · [LMX adapter: math.lm2:25957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25957)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ce29ef2b6e5b059c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb_invalidate`](../../docs/core_catalog/bindings/math.lm2#L26079)

  invalidate AABB min and max values

  **Call shape [`glm_aabb_invalidate`](../../docs/core_catalog/bindings/math.lm2#L26079):**

  ```lm2
  math\linear\cglm\aabb_invalidate(input_box)
  ```

  **Implementation in header:** [box.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-160) · [LMX adapter: math.lm2:26074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26074)

  Source: [box.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-153) · [LMX adapter: math.lm2:26074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26074) · [box.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-160) · [LMX adapter: math.lm2:26074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26074)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d05e7563fd47c378).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb_isvalid`](../../docs/core_catalog/bindings/math.lm2#L26035)

  check if AABB is valid or not

  **Call shape [`glm_aabb_isvalid`](../../docs/core_catalog/bindings/math.lm2#L26035):**

  ```lm2
  math\linear\cglm\aabb_isvalid(input_box)
  ```

  **Implementation in header:** [box.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-172) · [LMX adapter: math.lm2:26029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26029)

  Source: [box.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-165) · [LMX adapter: math.lm2:26029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26029) · [box.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-172) · [LMX adapter: math.lm2:26029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26029)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6b6ab7c5a02440f9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb_merge`](../../docs/core_catalog/bindings/math.lm2#L25946)

  merges two AABB bounding box and creates new one

  **Call shape [`glm_aabb_merge`](../../docs/core_catalog/bindings/math.lm2#L25946):**

  ```lm2
  math\linear\cglm\aabb_merge(input_box1 input_box2 input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  two box must be in same space, if one of box is in different space then
  you should consider to convert it's space by glm_box_space

  </details>

  **Implementation in header:** [box.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-65) · [LMX adapter: math.lm2:25939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25939)

  Source: [box.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-53) · [LMX adapter: math.lm2:25939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25939) · [box.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-65) · [LMX adapter: math.lm2:25939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25939)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cda4552b32831709).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb_point`](../../docs/core_catalog/bindings/math.lm2#L20897)

  check if point is inside of AABB

  **Call shape [`glm_aabb_point`](../../docs/core_catalog/bindings/math.lm2#L20897):**

  ```lm2
  math\linear\cglm\aabb_point(input_box input_point)
  ```

  **Implementation in header:** [box.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-261) · [LMX adapter: math.lm2:20889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20889)

  Source: [box.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-253) · [LMX adapter: math.lm2:20889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20889) · [box.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-261) · [LMX adapter: math.lm2:20889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20889)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6f755a9cae58c27c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb_print`](../../docs/core_catalog/bindings/math.lm2#L20608)

  **Call shape [`glm_aabb_print`](../../docs/core_catalog/bindings/math.lm2#L20608):**

  ```lm2
  math\linear\cglm\aabb_print(input_bbox input_tag input_ostream)
  ```

  **Implementation in header:** [io.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-390) · [LMX adapter: math.lm2:20600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20600)

  Source: [io.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-390) · [LMX adapter: math.lm2:20600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20600) · [io.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-390) · [LMX adapter: math.lm2:20600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20600)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c724aec6bd95f2d7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb_radius`](../../docs/core_catalog/bindings/math.lm2#L26045)

  radius of sphere which surrounds AABB

  **Call shape [`glm_aabb_radius`](../../docs/core_catalog/bindings/math.lm2#L26045):**

  ```lm2
  math\linear\cglm\aabb_radius(input_box)
  ```

  **Implementation in header:** [box.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-195) · [LMX adapter: math.lm2:26039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26039)

  Source: [box.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-188) · [LMX adapter: math.lm2:26039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26039) · [box.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-195) · [LMX adapter: math.lm2:26039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26039)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f72151c2cab619a4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb_size`](../../docs/core_catalog/bindings/math.lm2#L26051)

  distance between of min and max

  **Call shape [`glm_aabb_size`](../../docs/core_catalog/bindings/math.lm2#L26051):**

  ```lm2
  math\linear\cglm\aabb_size(input_box)
  ```

  <a id="worked-capi_2991a9ea85b46c5e"></a>
  **LMX example · `glm_aabb_size`**

  A box measures 3 by 4 by 12. Find the radius of the sphere through its corners.

  ```lm2
  float: diagonal := math\linear\cglm\aabb_size(box), radius := diagonal / 2.0
  ```

  The diagonal is 13 and the radius is 6.5.

  **Implementation in header:** [box.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-184) · [LMX adapter: math.lm2:26039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26039)

  Source: [box.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-177) · [LMX adapter: math.lm2:26039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26039) · [box.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-184) · [LMX adapter: math.lm2:26039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26039)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2991a9ea85b46c5e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb_sphere`](../../docs/core_catalog/bindings/math.lm2#L20945)

  check if AABB intersects with sphere

  **Call shape [`glm_aabb_sphere`](../../docs/core_catalog/bindings/math.lm2#L20945):**

  ```lm2
  math\linear\cglm\aabb_sphere(input_box input_s)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  https://github.com/erich666/GraphicsGems/blob/master/gems/BoxSphere.c
  Solid Box - Solid Sphere test.

  Sphere Representation in cglm: [center.x, center.y, center.z, radii]

  </details>

  **Implementation in header:** [box.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-238) · [LMX adapter: math.lm2:20937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20937)

  Source: [box.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-225) · [LMX adapter: math.lm2:20937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20937) · [box.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-238) · [LMX adapter: math.lm2:20937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20937)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_497a394f59373836).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb_transform`](../../docs/core_catalog/bindings/math.lm2#L20860)

  apply transform to Axis-Aligned Bounding Box

  **Call shape [`glm_aabb_transform`](../../docs/core_catalog/bindings/math.lm2#L20860):**

  ```lm2
  math\linear\cglm\aabb_transform(input_box input_m input_dest)
  ```

  **Implementation in header:** [box.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-25) · [LMX adapter: math.lm2:20851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20851)

  Source: [box.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-16) · [LMX adapter: math.lm2:20851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20851) · [box.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-25) · [LMX adapter: math.lm2:20851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20851)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_221f0e7d2821e3ea).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_aabb`](../../docs/core_catalog/bindings/math.lm2#L24794)

  **Call shape [`glmc_aabb2d_aabb`](../../docs/core_catalog/bindings/math.lm2#L24794):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_aabb(input_aabb input_other)
  ```

  **C implementation:** [aabb2d.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-88)

  Source: [aabb2d.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-72) · [LMX adapter: math.lm2:24788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24788) · [aabb2d.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-88)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_69a995d926fbb135).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_center`](../../docs/core_catalog/bindings/math.lm2#L19926)

  **Call shape [`glmc_aabb2d_center`](../../docs/core_catalog/bindings/math.lm2#L19926):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_center(input_aabb input_dest)
  ```

  **C implementation:** [aabb2d.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-82)

  Source: [aabb2d.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-68) · [LMX adapter: math.lm2:19906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19906) · [aabb2d.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-82)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d22106a823580d46).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_circle`](../../docs/core_catalog/bindings/math.lm2#L19979)

  **Call shape [`glmc_aabb2d_circle`](../../docs/core_catalog/bindings/math.lm2#L19979):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_circle(input_aabb input_s)
  ```

  **C implementation:** [aabb2d.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-106)

  Source: [aabb2d.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-84) · [LMX adapter: math.lm2:19972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19972) · [aabb2d.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-106)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e1fced1a645b8278).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_contains`](../../docs/core_catalog/bindings/math.lm2#L24800)

  **Call shape [`glmc_aabb2d_contains`](../../docs/core_catalog/bindings/math.lm2#L24800):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_contains(input_aabb input_other)
  ```

  **C implementation:** [aabb2d.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-100)

  Source: [aabb2d.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-80) · [LMX adapter: math.lm2:24788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24788) · [aabb2d.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-100)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_71c1c5a79016cd4b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_copy`](../../docs/core_catalog/bindings/math.lm2#L24766)

  **Call shape [`glmc_aabb2d_copy`](../../docs/core_catalog/bindings/math.lm2#L24766):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_copy(input_aabb input_dest)
  ```

  **C implementation:** [aabb2d.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-19)

  Source: [aabb2d.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-25) · [LMX adapter: math.lm2:24754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24754) · [aabb2d.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3092f31a0c6382f7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_crop`](../../docs/core_catalog/bindings/math.lm2#L24750)

  **Call shape [`glmc_aabb2d_crop`](../../docs/core_catalog/bindings/math.lm2#L24750):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_crop(input_aabb input_cropAabb input_dest)
  ```

  **C implementation:** [aabb2d.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-37)

  Source: [aabb2d.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-37) · [LMX adapter: math.lm2:24736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24736) · [aabb2d.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0ab4772e9b5274e8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_crop_until`](../../docs/core_catalog/bindings/math.lm2#L24732)

  **Call shape [`glmc_aabb2d_crop_until`](../../docs/core_catalog/bindings/math.lm2#L24732):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_crop_until(input_aabb input_cropAabb input_clampAabb input_dest)
  ```

  **C implementation:** [aabb2d.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-43)

  Source: [aabb2d.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-41) · [LMX adapter: math.lm2:24716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24716) · [aabb2d.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7929d382702227cd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_diag`](../../docs/core_catalog/bindings/math.lm2#L24831)

  **Call shape [`glmc_aabb2d_diag`](../../docs/core_catalog/bindings/math.lm2#L24831):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_diag(input_aabb)
  ```

  **C implementation:** [aabb2d.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-64)

  Source: [aabb2d.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-56) · [LMX adapter: math.lm2:24814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24814) · [aabb2d.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-64)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8910433192d20747).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_invalidate`](../../docs/core_catalog/bindings/math.lm2#L24865)

  **Call shape [`glmc_aabb2d_invalidate`](../../docs/core_catalog/bindings/math.lm2#L24865):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_invalidate(input_aabb)
  ```

  **C implementation:** [aabb2d.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-52)

  Source: [aabb2d.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-48) · [LMX adapter: math.lm2:24849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24849) · [aabb2d.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-52)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c88db1c999ba7b2a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_isvalid`](../../docs/core_catalog/bindings/math.lm2#L24845)

  **Call shape [`glmc_aabb2d_isvalid`](../../docs/core_catalog/bindings/math.lm2#L24845):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_isvalid(input_aabb)
  ```

  **C implementation:** [aabb2d.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-58)

  Source: [aabb2d.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-52) · [LMX adapter: math.lm2:24840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24840) · [aabb2d.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-58)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3037a517dbcfddb1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_merge`](../../docs/core_catalog/bindings/math.lm2#L24712)

  **Call shape [`glmc_aabb2d_merge`](../../docs/core_catalog/bindings/math.lm2#L24712):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_merge(input_aabb1 input_aabb2 input_dest)
  ```

  **C implementation:** [aabb2d.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-31)

  Source: [aabb2d.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-33) · [LMX adapter: math.lm2:24698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24698) · [aabb2d.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_efd88be539aafa85).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_point`](../../docs/core_catalog/bindings/math.lm2#L19955)

  **Call shape [`glmc_aabb2d_point`](../../docs/core_catalog/bindings/math.lm2#L19955):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_point(input_aabb input_point)
  ```

  **C implementation:** [aabb2d.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-94)

  Source: [aabb2d.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-76) · [LMX adapter: math.lm2:19948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19948) · [aabb2d.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-94)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e8cef601fd8cb849).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_radius`](../../docs/core_catalog/bindings/math.lm2#L24836)

  **Call shape [`glmc_aabb2d_radius`](../../docs/core_catalog/bindings/math.lm2#L24836):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_radius(input_aabb)
  ```

  **C implementation:** [aabb2d.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-76)

  Source: [aabb2d.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-64) · [LMX adapter: math.lm2:24814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24814) · [aabb2d.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-76)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f32ee43e2dde2b08).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_sizev`](../../docs/core_catalog/bindings/math.lm2#L19932)

  **Call shape [`glmc_aabb2d_sizev`](../../docs/core_catalog/bindings/math.lm2#L19932):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_sizev(input_aabb input_dest)
  ```

  **C implementation:** [aabb2d.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-70)

  Source: [aabb2d.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-60) · [LMX adapter: math.lm2:19906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19906) · [aabb2d.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-70)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9d7a566c2adcad47).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_transform`](../../docs/core_catalog/bindings/math.lm2#L19901)

  **Call shape [`glmc_aabb2d_transform`](../../docs/core_catalog/bindings/math.lm2#L19901):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_transform(input_aabb input_m input_dest)
  ```

  **C implementation:** [aabb2d.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-25)

  Source: [aabb2d.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-29) · [LMX adapter: math.lm2:19885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19885) · [aabb2d.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_701a98564c199162).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_zero`](../../docs/core_catalog/bindings/math.lm2#L24871)

  DEPRECATED! use _diag

  **Call shape [`glmc_aabb2d_zero`](../../docs/core_catalog/bindings/math.lm2#L24871):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_zero(input_aabb)
  ```

  **C implementation:** [aabb2d.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-13)

  Source: [aabb2d.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-16) · [LMX adapter: math.lm2:24849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24849) · [aabb2d.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-21) · [LMX adapter: math.lm2:24849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24849)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8752de98eceda354).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb_aabb`](../../docs/core_catalog/bindings/math.lm2#L26019)

  **Call shape [`glmc_aabb_aabb`](../../docs/core_catalog/bindings/math.lm2#L26019):**

  ```lm2
  math\linear\cglm\glmc_aabb_aabb(input_box input_other)
  ```

  **C implementation:** [box.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-76)

  Source: [box.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=en#line-61) · [LMX adapter: math.lm2:26013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26013) · [box.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-76)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_701275b47c4f527e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb_center`](../../docs/core_catalog/bindings/math.lm2#L20885)

  **Call shape [`glmc_aabb_center`](../../docs/core_catalog/bindings/math.lm2#L20885):**

  ```lm2
  math\linear\cglm\glmc_aabb_center(input_box input_dest)
  ```

  **C implementation:** [box.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-70)

  Source: [box.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=en#line-57) · [LMX adapter: math.lm2:20872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20872) · [box.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-70)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_afd745a2f1ba8ca3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb_contains`](../../docs/core_catalog/bindings/math.lm2#L26025)

  **Call shape [`glmc_aabb_contains`](../../docs/core_catalog/bindings/math.lm2#L26025):**

  ```lm2
  math\linear\cglm\glmc_aabb_contains(input_box input_other)
  ```

  **C implementation:** [box.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-88)

  Source: [box.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=en#line-69) · [LMX adapter: math.lm2:26013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26013) · [box.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-88)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b3739c87a6bf21f0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb_crop`](../../docs/core_catalog/bindings/math.lm2#L25991)

  **Call shape [`glmc_aabb_crop`](../../docs/core_catalog/bindings/math.lm2#L25991):**

  ```lm2
  math\linear\cglm\glmc_aabb_crop(input_box input_cropBox input_dest)
  ```

  **C implementation:** [box.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-25)

  Source: [box.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=en#line-26) · [LMX adapter: math.lm2:25977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25977) · [box.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1bb2dd3cc444f10f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb_crop_until`](../../docs/core_catalog/bindings/math.lm2#L25973)

  **Call shape [`glmc_aabb_crop_until`](../../docs/core_catalog/bindings/math.lm2#L25973):**

  ```lm2
  math\linear\cglm\glmc_aabb_crop_until(input_box input_cropBox input_clampBox input_dest)
  ```

  **C implementation:** [box.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-31)

  Source: [box.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=en#line-30) · [LMX adapter: math.lm2:25957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25957) · [box.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6d1232b70b8d96aa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb_invalidate`](../../docs/core_catalog/bindings/math.lm2#L26084)

  **Call shape [`glmc_aabb_invalidate`](../../docs/core_catalog/bindings/math.lm2#L26084):**

  ```lm2
  math\linear\cglm\glmc_aabb_invalidate(input_box)
  ```

  **C implementation:** [box.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-46)

  Source: [box.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=en#line-41) · [LMX adapter: math.lm2:26074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26074) · [box.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_48a6d45004febaf5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb_isvalid`](../../docs/core_catalog/bindings/math.lm2#L26070)

  **Call shape [`glmc_aabb_isvalid`](../../docs/core_catalog/bindings/math.lm2#L26070):**

  ```lm2
  math\linear\cglm\glmc_aabb_isvalid(input_box)
  ```

  **C implementation:** [box.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-52)

  Source: [box.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=en#line-45) · [LMX adapter: math.lm2:26065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26065) · [box.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-52)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1e6e2f1b49b2ec0f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb_merge`](../../docs/core_catalog/bindings/math.lm2#L25953)

  **Call shape [`glmc_aabb_merge`](../../docs/core_catalog/bindings/math.lm2#L25953):**

  ```lm2
  math\linear\cglm\glmc_aabb_merge(input_box1 input_box2 input_dest)
  ```

  **C implementation:** [box.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-19)

  Source: [box.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=en#line-22) · [LMX adapter: math.lm2:25939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25939) · [box.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8bab67cf938fd728).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb_point`](../../docs/core_catalog/bindings/math.lm2#L20908)

  **Call shape [`glmc_aabb_point`](../../docs/core_catalog/bindings/math.lm2#L20908):**

  ```lm2
  math\linear\cglm\glmc_aabb_point(input_box input_point)
  ```

  **C implementation:** [box.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-82)

  Source: [box.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=en#line-65) · [LMX adapter: math.lm2:20901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20901) · [box.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-82)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_23a3dc4c534e98f5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb_radius`](../../docs/core_catalog/bindings/math.lm2#L26056)

  **Call shape [`glmc_aabb_radius`](../../docs/core_catalog/bindings/math.lm2#L26056):**

  ```lm2
  math\linear\cglm\glmc_aabb_radius(input_box)
  ```

  **C implementation:** [box.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-64)

  Source: [box.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=en#line-53) · [LMX adapter: math.lm2:26039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26039) · [box.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-64)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2a45d861b958b5e5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb_size`](../../docs/core_catalog/bindings/math.lm2#L26061)

  **Call shape [`glmc_aabb_size`](../../docs/core_catalog/bindings/math.lm2#L26061):**

  ```lm2
  math\linear\cglm\glmc_aabb_size(input_box)
  ```

  **C implementation:** [box.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-58)

  Source: [box.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=en#line-49) · [LMX adapter: math.lm2:26039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26039) · [box.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-58)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2e4a6a4288f13c1b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb_sphere`](../../docs/core_catalog/bindings/math.lm2#L20956)

  **Call shape [`glmc_aabb_sphere`](../../docs/core_catalog/bindings/math.lm2#L20956):**

  ```lm2
  math\linear\cglm\glmc_aabb_sphere(input_box input_s)
  ```

  **C implementation:** [box.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-94)

  Source: [box.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=en#line-73) · [LMX adapter: math.lm2:20949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20949) · [box.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-94)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fa45c4ecfd0e6fb9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb_transform`](../../docs/core_catalog/bindings/math.lm2#L20867)

  **Call shape [`glmc_aabb_transform`](../../docs/core_catalog/bindings/math.lm2#L20867):**

  ```lm2
  math\linear\cglm\glmc_aabb_transform(input_box input_m input_dest)
  ```

  **C implementation:** [box.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-13)

  Source: [box.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=en#line-18) · [LMX adapter: math.lm2:20851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20851) · [box.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5dbc9cccb13019cc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb2d_`](../../docs/core_catalog/bindings/math.lm2#L24659)

  apply transform to Axis-Aligned Bounding Box

  **Call shape [`glms_aabb2d_`](../../docs/core_catalog/bindings/math.lm2#L24659):**

  ```lm2
  math\linear\cglm\glms_aabb2d_(input_arg1)
  ```

  <details>
  <summary>Implementation in header — source variants (14)</summary>

  - [aabb2d.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-30) · [LMX adapter: math.lm2:24652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24652)
  - [aabb2d.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-51) · [LMX adapter: math.lm2:24652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24652)
  - [aabb2d.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-75) · [LMX adapter: math.lm2:24652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24652)
  - [aabb2d.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-100) · [LMX adapter: math.lm2:24652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24652)
  - [aabb2d.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-115) · [LMX adapter: math.lm2:24652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24652)
  - [aabb2d.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-127) · [LMX adapter: math.lm2:24652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24652)
  - [aabb2d.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-140) · [LMX adapter: math.lm2:24652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24652)
  - [aabb2d.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-155) · [LMX adapter: math.lm2:24652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24652)
  - [aabb2d.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-170) · [LMX adapter: math.lm2:24652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24652)
  - [aabb2d.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-182) · [LMX adapter: math.lm2:24652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24652)
  - [aabb2d.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-194) · [LMX adapter: math.lm2:24652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24652)
  - [aabb2d.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-214) · [LMX adapter: math.lm2:24652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24652)
  - [aabb2d.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-229) · [LMX adapter: math.lm2:24652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24652)
  - [aabb2d.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-244) · [LMX adapter: math.lm2:24652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24652)

  </details>

  Source: [aabb2d.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-21) · [LMX adapter: math.lm2:24652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24652) · [aabb2d.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-30) · [LMX adapter: math.lm2:24652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24652)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ee2178e4b03b390c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_`](../../docs/core_catalog/bindings/math.lm2#L24667)

  apply transform to Axis-Aligned Bounding Box

  **Call shape [`glms_aabb_`](../../docs/core_catalog/bindings/math.lm2#L24667):**

  ```lm2
  math\linear\cglm\glms_aabb_(input_arg1)
  ```

  <details>
  <summary>Implementation in header — source variants (14)</summary>

  - [box.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-30) · [LMX adapter: math.lm2:24652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24652)
  - [box.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-51) · [LMX adapter: math.lm2:24652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24652)
  - [box.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-75) · [LMX adapter: math.lm2:24652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24652)
  - [box.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-100) · [LMX adapter: math.lm2:24652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24652)
  - [box.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-124) · [LMX adapter: math.lm2:24652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24652)
  - [box.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-140) · [LMX adapter: math.lm2:24652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24652)
  - [box.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-152) · [LMX adapter: math.lm2:24652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24652)
  - [box.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-165) · [LMX adapter: math.lm2:24652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24652)
  - [box.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-176) · [LMX adapter: math.lm2:24652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24652)
  - [box.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-188) · [LMX adapter: math.lm2:24652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24652)
  - [box.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-200) · [LMX adapter: math.lm2:24652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24652)
  - [box.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-220) · [LMX adapter: math.lm2:24652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24652)
  - [box.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-235) · [LMX adapter: math.lm2:24652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24652)
  - [box.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-250) · [LMX adapter: math.lm2:24652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24652)

  </details>

  Source: [box.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-21) · [LMX adapter: math.lm2:24652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24652) · [box.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-30) · [LMX adapter: math.lm2:24652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24652)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c91e74e3cadc005f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_aabb`](../../docs/core_catalog/bindings/math.lm2#L27820)

  **Call shape [`glms_aabb_aabb`](../../docs/core_catalog/bindings/math.lm2#L27820):**

  ```lm2
  math\linear\cglm\glms_aabb_aabb(input_box input_other)
  ```

  **Implementation in header:** [box.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-200) · [LMX adapter: math.lm2:27814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27814)

  Source: [box.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-200) · [LMX adapter: math.lm2:27814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27814) · [box.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-195) · [LMX adapter: math.lm2:27814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27814)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d99fe93337d30443).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_center`](../../docs/core_catalog/bindings/math.lm2#L27905)

  **Call shape [`glms_aabb_center`](../../docs/core_catalog/bindings/math.lm2#L27905):**

  ```lm2
  math\linear\cglm\glms_aabb_center(input_box)
  ```

  **Implementation in header:** [box.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-188) · [LMX adapter: math.lm2:27899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27899)

  Source: [box.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-188) · [LMX adapter: math.lm2:27899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27899) · [box.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-183) · [LMX adapter: math.lm2:27899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27899)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9b3819837b5ed58c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_contains`](../../docs/core_catalog/bindings/math.lm2#L27827)

  **Call shape [`glms_aabb_contains`](../../docs/core_catalog/bindings/math.lm2#L27827):**

  ```lm2
  math\linear\cglm\glms_aabb_contains(input_box input_other)
  ```

  **Implementation in header:** [box.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-250) · [LMX adapter: math.lm2:27814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27814)

  Source: [box.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-250) · [LMX adapter: math.lm2:27814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27814) · [box.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-245) · [LMX adapter: math.lm2:27814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27814)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6989d7677ab5cab0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_crop`](../../docs/core_catalog/bindings/math.lm2#L27810)

  **Call shape [`glms_aabb_crop`](../../docs/core_catalog/bindings/math.lm2#L27810):**

  ```lm2
  math\linear\cglm\glms_aabb_crop(input_box input_cropBox input_dest)
  ```

  **Implementation in header:** [box.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-75) · [LMX adapter: math.lm2:27803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27803)

  Source: [box.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-75) · [LMX adapter: math.lm2:27803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27803) · [box.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-69) · [LMX adapter: math.lm2:27803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27803)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_02c4c4575e82c4b4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_crop_until`](../../docs/core_catalog/bindings/math.lm2#L27799)

  **Call shape [`glms_aabb_crop_until`](../../docs/core_catalog/bindings/math.lm2#L27799):**

  ```lm2
  math\linear\cglm\glms_aabb_crop_until(input_box input_cropBox input_clampBox input_dest)
  ```

  **Implementation in header:** [box.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-100) · [LMX adapter: math.lm2:27791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27791)

  Source: [box.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-100) · [LMX adapter: math.lm2:27791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27791) · [box.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-93) · [LMX adapter: math.lm2:27791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27791)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c97a3fe6c00265b4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_invalidate`](../../docs/core_catalog/bindings/math.lm2#L27914)

  **Call shape [`glms_aabb_invalidate`](../../docs/core_catalog/bindings/math.lm2#L27914):**

  ```lm2
  math\linear\cglm\glms_aabb_invalidate(input_box)
  ```

  **Implementation in header:** [box.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-140) · [LMX adapter: math.lm2:27909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27909)

  Source: [box.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-140) · [LMX adapter: math.lm2:27909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27909) · [box.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-136) · [LMX adapter: math.lm2:27909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27909)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e198c112459b7baf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_isvalid`](../../docs/core_catalog/bindings/math.lm2#L27836)

  **Call shape [`glms_aabb_isvalid`](../../docs/core_catalog/bindings/math.lm2#L27836):**

  ```lm2
  math\linear\cglm\glms_aabb_isvalid(input_box)
  ```

  **Implementation in header:** [box.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-152) · [LMX adapter: math.lm2:27831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27831)

  Source: [box.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-152) · [LMX adapter: math.lm2:27831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27831) · [box.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-148) · [LMX adapter: math.lm2:27831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27831)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2a5c334c8dd33eed).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_merge`](../../docs/core_catalog/bindings/math.lm2#L27787)

  **Call shape [`glms_aabb_merge`](../../docs/core_catalog/bindings/math.lm2#L27787):**

  ```lm2
  math\linear\cglm\glms_aabb_merge(input_box1 input_box2 input_dest)
  ```

  **Implementation in header:** [box.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-51) · [LMX adapter: math.lm2:27781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27781)

  Source: [box.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-51) · [LMX adapter: math.lm2:27781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27781) · [box.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-45) · [LMX adapter: math.lm2:27781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27781)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ad2bcb2ff621b0bf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_point`](../../docs/core_catalog/bindings/math.lm2#L22538)

  **Call shape [`glms_aabb_point`](../../docs/core_catalog/bindings/math.lm2#L22538):**

  ```lm2
  math\linear\cglm\glms_aabb_point(input_box input_point)
  ```

  **Implementation in header:** [box.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-235) · [LMX adapter: math.lm2:22531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22531)

  Source: [box.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-235) · [LMX adapter: math.lm2:22531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22531) · [box.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-230) · [LMX adapter: math.lm2:22531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22531)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b830bd1a1a9433d9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_print`](../../docs/core_catalog/bindings/math.lm2#L22416)

  **Call shape [`glms_aabb_print`](../../docs/core_catalog/bindings/math.lm2#L22416):**

  ```lm2
  math\linear\cglm\glms_aabb_print(input_bbox input_tag input_ostream)
  ```

  **Implementation in header:** [io.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-98) · [LMX adapter: math.lm2:22408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22408)

  Source: [io.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-98) · [LMX adapter: math.lm2:22408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22408) · [io.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-98) · [LMX adapter: math.lm2:22408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22408)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9ee63e0e35bd067f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_radius`](../../docs/core_catalog/bindings/math.lm2#L27846)

  **Call shape [`glms_aabb_radius`](../../docs/core_catalog/bindings/math.lm2#L27846):**

  ```lm2
  math\linear\cglm\glms_aabb_radius(input_box)
  ```

  **Implementation in header:** [box.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-176) · [LMX adapter: math.lm2:27840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27840)

  Source: [box.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-176) · [LMX adapter: math.lm2:27840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27840) · [box.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-172) · [LMX adapter: math.lm2:27840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27840)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_83c7a23529a12a5c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_size`](../../docs/core_catalog/bindings/math.lm2#L27852)

  **Call shape [`glms_aabb_size`](../../docs/core_catalog/bindings/math.lm2#L27852):**

  ```lm2
  math\linear\cglm\glms_aabb_size(input_box)
  ```

  **Implementation in header:** [box.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-165) · [LMX adapter: math.lm2:27840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27840)

  Source: [box.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-165) · [LMX adapter: math.lm2:27840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27840) · [box.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-161) · [LMX adapter: math.lm2:27840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27840)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_68fc20b29964a443).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_sphere`](../../docs/core_catalog/bindings/math.lm2#L22550)

  **Call shape [`glms_aabb_sphere`](../../docs/core_catalog/bindings/math.lm2#L22550):**

  ```lm2
  math\linear\cglm\glms_aabb_sphere(input_box input_s)
  ```

  **Implementation in header:** [box.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-220) · [LMX adapter: math.lm2:22543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22543)

  Source: [box.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-220) · [LMX adapter: math.lm2:22543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22543) · [box.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-215) · [LMX adapter: math.lm2:22543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22543)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_702b0b463b24f238).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_transform`](../../docs/core_catalog/bindings/math.lm2#L22526)

  **Call shape [`glms_aabb_transform`](../../docs/core_catalog/bindings/math.lm2#L22526):**

  ```lm2
  math\linear\cglm\glms_aabb_transform(input_box input_m input_dest)
  ```

  **Implementation in header:** [box.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-30) · [LMX adapter: math.lm2:22515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22515)

  Source: [box.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-30) · [LMX adapter: math.lm2:22515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22515) · [box.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-24) · [LMX adapter: math.lm2:22515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22515)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2e5731df520eee5b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

<a id="family-ray"></a>
### Rays and intersections

| Arguments | Meaning and use |
| --- | --- |
| `orig`, `origin`, `dir`, `direction` | Ray origin and direction are three-component vectors. |
| `v0`, `v1`, `v2` | The three triangle vertices. |
| `t`, `point` | `ray_at` computes `point = orig + t × dir`; `t` is the ray parameter. |
| `d` | Output ray–triangle intersection parameter. With a unit direction, it equals distance. |

- [`math\linear\ray_at`](../../docs/core_catalog/bindings/math.lm2#L21736)

  point using t by 𝐏(𝑡)=𝐀+𝑡𝐛

  **Call shape [`glm_ray_at`](../../docs/core_catalog/bindings/math.lm2#L21736):**

  ```lm2
  math\linear\cglm\ray_at(input_orig input_dir input_t input_point)
  ```

  **Implementation in header:** [ray.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fray.h&lang=en#line-168) · [LMX adapter: math.lm2:21718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21718)

  Source: [ray.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fray.h&lang=en#line-158) · [LMX adapter: math.lm2:21718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21718) · [ray.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fray.h&lang=en#line-168) · [LMX adapter: math.lm2:21718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21718)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3a438c598ed24fcb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ray_triangle`](../../docs/core_catalog/bindings/math.lm2#L22095)

  Möller–Trumbore ray-triangle intersection algorithm

  **Result:** whether there is intersection

  **Call shape [`glm_ray_triangle`](../../docs/core_catalog/bindings/math.lm2#L22095):**

  ```lm2
  math\linear\cglm\ray_triangle(input_origin input_direction input_v0 input_v1 input_v2 input_d)
  ```

  **Implementation in header:** [ray.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fray.h&lang=en#line-42) · [LMX adapter: math.lm2:22082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22082)

  Source: [ray.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fray.h&lang=en#line-29) · [LMX adapter: math.lm2:22082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22082) · [ray.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fray.h&lang=en#line-42) · [LMX adapter: math.lm2:22082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22082)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d61be7030c99e806).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ray_at`](../../docs/core_catalog/bindings/math.lm2#L21727)

  **Call shape [`glmc_ray_at`](../../docs/core_catalog/bindings/math.lm2#L21727):**

  ```lm2
  math\linear\cglm\glmc_ray_at(input_orig input_dir input_t input_point)
  ```

  **C implementation:** [ray.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fray.c&lang=en#line-27)

  Source: [ray.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fray.h&lang=en#line-35) · [LMX adapter: math.lm2:21718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21718) · [ray.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fray.c&lang=en#line-27)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a9d1be2722ee1fbd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ray_triangle`](../../docs/core_catalog/bindings/math.lm2#L22110)

  **Call shape [`glmc_ray_triangle`](../../docs/core_catalog/bindings/math.lm2#L22110):**

  ```lm2
  math\linear\cglm\glmc_ray_triangle(input_origin input_direction input_v0 input_v1 input_v2 input_d)
  ```

  **C implementation:** [ray.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fray.c&lang=en#line-6)

  Source: [ray.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fray.h&lang=en#line-18) · [LMX adapter: math.lm2:22099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22099) · [ray.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fray.c&lang=en#line-6)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_aa6b57a94c99d110).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ray_`](../../docs/core_catalog/bindings/math.lm2#L24693)

  Möller–Trumbore ray-triangle intersection algorithm

  **Result:** whether there is intersection

  **Call shape [`glms_ray_`](../../docs/core_catalog/bindings/math.lm2#L24693):**

  ```lm2
  math\linear\cglm\glms_ray_(input_arg1)
  ```

  <a id="worked-capi_a7e6b3d48f352a9b"></a>
  **LMX example · `glms_ray_`**

  Record the answer from `glms_ray_` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := math\linear\cglm\glms_ray_(inputTriangle1)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **Implementation in header — source variants:** [ray.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-31) · [LMX adapter: math.lm2:24684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24684) · [ray.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-62) · [LMX adapter: math.lm2:24684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24684) · [ray.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-80) · [LMX adapter: math.lm2:24684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24684)

  Source: [ray.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-18) · [LMX adapter: math.lm2:24684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24684) · [ray.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-31) · [LMX adapter: math.lm2:24684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24684)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a7e6b3d48f352a9b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ray_at`](../../docs/core_catalog/bindings/math.lm2#L22965)

  **Call shape [`glms_ray_at`](../../docs/core_catalog/bindings/math.lm2#L22965):**

  ```lm2
  math\linear\cglm\glms_ray_at(input_orig input_dir input_t)
  ```

  **Implementation in header:** [ray.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-80) · [LMX adapter: math.lm2:22957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22957)

  Source: [ray.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-80) · [LMX adapter: math.lm2:22957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22957) · [ray.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-74) · [LMX adapter: math.lm2:22957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22957)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e360991de0403c9d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ray_triangle`](../../docs/core_catalog/bindings/math.lm2#L23006)

  **Call shape [`glms_ray_triangle`](../../docs/core_catalog/bindings/math.lm2#L23006):**

  ```lm2
  math\linear\cglm\glms_ray_triangle(input_origin input_direction input_v0 input_v1 input_v2 input_d)
  ```

  **Implementation in header:** [ray.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-31) · [LMX adapter: math.lm2:22989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22989)

  Source: [ray.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-31) · [LMX adapter: math.lm2:22989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22989) · [ray.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-26) · [LMX adapter: math.lm2:22989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22989)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0ea4c7d7c0482a54).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

<a id="family-spheres"></a>
### Spheres and circles

| Arguments | Meaning and use |
| --- | --- |
| `s`, `s1`, `s2` | A sphere is stored as `[center.x, center.y, center.z, radius]`. |
| `origin`, `dir`, `point` | Ray origin, unit direction or point to test: three-component vectors. |
| `t1`, `t2` | Output parameters for the nearer and farther ray–sphere intersections. |
| `m`, `dest` | Transformation matrix and destination for the resulting sphere. |

- [`math\linear\ray_sphere`](../../docs/core_catalog/bindings/math.lm2#L22150)

  ray sphere intersection

  **Result:** whether there is intersection

  **Call shape [`glm_ray_sphere`](../../docs/core_catalog/bindings/math.lm2#L22150):**

  ```lm2
  math\linear\cglm\ray_sphere(input_origin input_dir input_s input_t1 input_t2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  returns false if there is no intersection if true:

  - t1 > 0, t2 > 0: ray intersects the sphere at t1 and t2 both ahead of the origin
  - t1 < 0, t2 > 0: ray starts inside the sphere, exits at t2
  - t1 < 0, t2 < 0: no intersection ahead of the ray ( returns false )
  - the caller can check if the intersection points (t1 and t2) fall within a
  specific range (for example, tmin < t1, t2 < tmax) to determine if the
  intersections are within a desired segment of the ray

  </details>

  **Implementation in header:** [ray.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fray.h&lang=en#line-104) · [LMX adapter: math.lm2:22137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22137)

  Source: [ray.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fray.h&lang=en#line-82) · [LMX adapter: math.lm2:22137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22137) · [ray.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fray.h&lang=en#line-104) · [LMX adapter: math.lm2:22137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22137)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ef4c41f693a242ad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\sphere_merge`](../../docs/core_catalog/bindings/math.lm2#L28363)

  merges two spheres and creates a new one

  **Call shape [`glm_sphere_merge`](../../docs/core_catalog/bindings/math.lm2#L28363):**

  ```lm2
  math\linear\cglm\sphere_merge(input_s1 input_s2 input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  two sphere must be in same space, for instance if one in world space then
  the other must be in world space too, not in local space.

  </details>

  **Implementation in header:** [sphere.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-60) · [LMX adapter: math.lm2:28349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28349)

  Source: [sphere.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-48) · [LMX adapter: math.lm2:28349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28349) · [sphere.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-60) · [LMX adapter: math.lm2:28349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28349)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7fadeea9b2968fd6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\sphere_point`](../../docs/core_catalog/bindings/math.lm2#L23448)

  check if sphere intersects with point

  **Call shape [`glm_sphere_point`](../../docs/core_catalog/bindings/math.lm2#L23448):**

  ```lm2
  math\linear\cglm\sphere_point(input_s input_point)
  ```

  **Implementation in header:** [sphere.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-93) · [LMX adapter: math.lm2:23440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23440)

  Source: [sphere.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-85) · [LMX adapter: math.lm2:23440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23440) · [sphere.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-93) · [LMX adapter: math.lm2:23440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23440)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8ce141ff67e4c26b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\sphere_radii`](../../docs/core_catalog/bindings/math.lm2#L28400)

  helper for getting sphere radius

  **Result:** returns radii

  **Call shape [`glm_sphere_radii`](../../docs/core_catalog/bindings/math.lm2#L28400):**

  ```lm2
  math\linear\cglm\sphere_radii(input_s)
  ```

  **Implementation in header:** [sphere.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-30) · [LMX adapter: math.lm2:28388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28388)

  Source: [sphere.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-21) · [LMX adapter: math.lm2:28388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28388) · [sphere.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-30) · [LMX adapter: math.lm2:28388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28388)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7c20d9e0798da726).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\sphere_sphere`](../../docs/core_catalog/bindings/math.lm2#L28374)

  check if two sphere intersects

  **Call shape [`glm_sphere_sphere`](../../docs/core_catalog/bindings/math.lm2#L28374):**

  ```lm2
  math\linear\cglm\sphere_sphere(input_s1 input_s2)
  ```

  **Implementation in header:** [sphere.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-81) · [LMX adapter: math.lm2:28367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28367)

  Source: [sphere.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-73) · [LMX adapter: math.lm2:28367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28367) · [sphere.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-81) · [LMX adapter: math.lm2:28367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28367)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e2ad1aeca575a8dc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\sphere_transform`](../../docs/core_catalog/bindings/math.lm2#L23424)

  apply transform to sphere, it is just wrapper for glm_mat4_mulv3

  **Call shape [`glm_sphere_transform`](../../docs/core_catalog/bindings/math.lm2#L23424):**

  ```lm2
  math\linear\cglm\sphere_transform(input_s input_m input_dest)
  ```

  **Implementation in header:** [sphere.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-43) · [LMX adapter: math.lm2:23408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23408)

  Source: [sphere.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-34) · [LMX adapter: math.lm2:23408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23408) · [sphere.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-43) · [LMX adapter: math.lm2:23408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23408)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5c7b560c2dc5cc25).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ray_sphere`](../../docs/core_catalog/bindings/math.lm2#L22165)

  **Call shape [`glmc_ray_sphere`](../../docs/core_catalog/bindings/math.lm2#L22165):**

  ```lm2
  math\linear\cglm\glmc_ray_sphere(input_origin input_dir input_s input_t1 input_t2)
  ```

  **C implementation:** [ray.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fray.c&lang=en#line-17)

  Source: [ray.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fray.h&lang=en#line-27) · [LMX adapter: math.lm2:22154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22154) · [ray.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fray.c&lang=en#line-17)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_28493b2c09dad03b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_sphere_merge`](../../docs/core_catalog/bindings/math.lm2#L28355)

  **Call shape [`glmc_sphere_merge`](../../docs/core_catalog/bindings/math.lm2#L28355):**

  ```lm2
  math\linear\cglm\glmc_sphere_merge(input_s1 input_s2 input_dest)
  ```

  **C implementation:** [sphere.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fsphere.c&lang=en#line-25)

  Source: [sphere.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fsphere.h&lang=en#line-26) · [LMX adapter: math.lm2:28349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28349) · [sphere.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fsphere.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b76fd02cf9369839).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_sphere_point`](../../docs/core_catalog/bindings/math.lm2#L23459)

  **Call shape [`glmc_sphere_point`](../../docs/core_catalog/bindings/math.lm2#L23459):**

  ```lm2
  math\linear\cglm\glmc_sphere_point(input_s input_point)
  ```

  <a id="worked-capi_5be135cb6187089f"></a>
  **LMX example · `glmc_sphere_point`**

  Record the answer from `glmc_sphere_point` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := math\linear\cglm\glmc_sphere_point(s point)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [sphere.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fsphere.c&lang=en#line-37)

  Source: [sphere.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fsphere.h&lang=en#line-34) · [LMX adapter: math.lm2:23452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23452) · [sphere.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fsphere.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5be135cb6187089f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_sphere_radii`](../../docs/core_catalog/bindings/math.lm2#L28393)

  **Call shape [`glmc_sphere_radii`](../../docs/core_catalog/bindings/math.lm2#L28393):**

  ```lm2
  math\linear\cglm\glmc_sphere_radii(input_s)
  ```

  **C implementation:** [sphere.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fsphere.c&lang=en#line-13)

  Source: [sphere.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fsphere.h&lang=en#line-18) · [LMX adapter: math.lm2:28388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28388) · [sphere.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fsphere.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_77b5287c87616db1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_sphere_sphere`](../../docs/core_catalog/bindings/math.lm2#L28384)

  **Call shape [`glmc_sphere_sphere`](../../docs/core_catalog/bindings/math.lm2#L28384):**

  ```lm2
  math\linear\cglm\glmc_sphere_sphere(input_s1 input_s2)
  ```

  **C implementation:** [sphere.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fsphere.c&lang=en#line-31)

  Source: [sphere.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fsphere.h&lang=en#line-30) · [LMX adapter: math.lm2:28378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28378) · [sphere.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fsphere.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d83aa1e10050efb5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_sphere_transform`](../../docs/core_catalog/bindings/math.lm2#L23416)

  **Call shape [`glmc_sphere_transform`](../../docs/core_catalog/bindings/math.lm2#L23416):**

  ```lm2
  math\linear\cglm\glmc_sphere_transform(input_s input_m input_dest)
  ```

  **C implementation:** [sphere.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fsphere.c&lang=en#line-19)

  Source: [sphere.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fsphere.h&lang=en#line-22) · [LMX adapter: math.lm2:23408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23408) · [sphere.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fsphere.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9df210a308d27562).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ray_sphere`](../../docs/core_catalog/bindings/math.lm2#L23027)

  **Call shape [`glms_ray_sphere`](../../docs/core_catalog/bindings/math.lm2#L23027):**

  ```lm2
  math\linear\cglm\glms_ray_sphere(input_origin input_dir input_s input_t1 input_t2)
  ```

  **Implementation in header:** [ray.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-62) · [LMX adapter: math.lm2:23011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23011)

  Source: [ray.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-62) · [LMX adapter: math.lm2:23011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23011) · [ray.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-53) · [LMX adapter: math.lm2:23011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23011)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7e2a38b6fdbc0109).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_sphere_merge`](../../docs/core_catalog/bindings/math.lm2#L28980)

  merges two spheres and creates a new one

  **Call shape [`glms_sphere_merge`](../../docs/core_catalog/bindings/math.lm2#L28980):**

  ```lm2
  math\linear\cglm\glms_sphere_merge(input_s1 input_s2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  two sphere must be in same space, for instance if one in world space then
  the other must be in world space too, not in local space.

  </details>

  **Implementation in header:** [sphere.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-63) · [LMX adapter: math.lm2:28973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28973)

  Source: [sphere.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-51) · [LMX adapter: math.lm2:28973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28973) · [sphere.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-63) · [LMX adapter: math.lm2:28973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28973)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0846154801d91465).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_sphere_point`](../../docs/core_catalog/bindings/math.lm2#L23857)

  check if sphere intersects with point

  **Call shape [`glms_sphere_point`](../../docs/core_catalog/bindings/math.lm2#L23857):**

  ```lm2
  math\linear\cglm\glms_sphere_point(input_s input_point)
  ```

  **Implementation in header:** [sphere.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-89) · [LMX adapter: math.lm2:23849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23849)

  Source: [sphere.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-81) · [LMX adapter: math.lm2:23849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23849) · [sphere.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-89) · [LMX adapter: math.lm2:23849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23849)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9d21bd586d1c6392).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_sphere_radii`](../../docs/core_catalog/bindings/math.lm2#L29002)

  helper for getting sphere radius

  **Result:** returns radii

  **Call shape [`glms_sphere_radii`](../../docs/core_catalog/bindings/math.lm2#L29002):**

  ```lm2
  math\linear\cglm\glms_sphere_radii(input_s)
  ```

  **Implementation in header:** [sphere.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-32) · [LMX adapter: math.lm2:28995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28995)

  Source: [sphere.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-23) · [LMX adapter: math.lm2:28995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28995) · [sphere.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-32) · [LMX adapter: math.lm2:28995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28995)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0145ba8cc1e796ec).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_sphere_sphere`](../../docs/core_catalog/bindings/math.lm2#L28991)

  check if two sphere intersects

  **Call shape [`glms_sphere_sphere`](../../docs/core_catalog/bindings/math.lm2#L28991):**

  ```lm2
  math\linear\cglm\glms_sphere_sphere(input_s1 input_s2)
  ```

  **Implementation in header:** [sphere.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-77) · [LMX adapter: math.lm2:28984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28984)

  Source: [sphere.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-69) · [LMX adapter: math.lm2:28984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28984) · [sphere.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-77) · [LMX adapter: math.lm2:28984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28984)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9ce15f706395ac37).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_sphere_transform`](../../docs/core_catalog/bindings/math.lm2#L23830)

  apply transform to sphere, it is just wrapper for glm_mat4_mulv3

  **Result:** transformed sphere

  **Call shape [`glms_sphere_transform`](../../docs/core_catalog/bindings/math.lm2#L23830):**

  ```lm2
  math\linear\cglm\glms_sphere_transform(input_s input_m)
  ```

  **Implementation in header:** [sphere.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-45) · [LMX adapter: math.lm2:23821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23821)

  Source: [sphere.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-36) · [LMX adapter: math.lm2:23821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23821) · [sphere.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-45) · [LMX adapter: math.lm2:23821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23821)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3aadf71d48aac879).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
