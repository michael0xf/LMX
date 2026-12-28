# Bounds, intersections and visibility

Bounds, intersections and visibility — the cglm and libfixmatrix libraries.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math.linear`.

Bounding volumes simplify object selection: an AABB specifies axis intervals, a sphere a center and radius, and a frustum the camera's visible region. Choose intersection or full containment according to the task.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lm2) · [Example](../../docs/core_catalog/bindings/help/extras_cglm.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8586) | Vectors, matrices, quaternions and graphics transforms. |
| libfixmatrix | [Help](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lm2) · [Example](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L32319) | Small matrices, vectors and quaternions built on libfixmath Q16.16 values. |

<a id="purpose-bounds"></a>
## Bounds, intersections and visibility


<a id="family-fixed"></a>
### Q16.16 calculations

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `n` | Q16.16 arrays and the number of elements used. |
| `a_stride`, `b_stride` | Distance between elements, measured in `fix16_t` elements. |
| `dest`, `tmp`, `size` | For `fa16_unalias`: destination, temporary buffer and region size in bytes. |

- [`math.linear\fa16_dot`](../../docs/core_catalog/bindings/math.lm2#L32415)

  Calculates the dotproduct of two vectors of size n. If overflow happens, returns fix16_overflow.

  **Call shape [`fa16_dot`](../../docs/core_catalog/bindings/math.lm2#L32415):**

  ```lm2
  math.linear\libfixmatrix\fa16_dot(input_a input_a_stride input_b input_b_stride input_n)
  ```

  **C implementation — source variants:** [fixarray.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=en#line-8) · [fixarray.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=en#line-40)

  Source: [fixarray.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.h&lang=en#line-8) · [LMX adapter: math.lm2:32400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32400) · [fixarray.h:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.h&lang=en#line-10) · [LMX adapter: math.lm2:32400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32400)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_b300240bbb38e718).

  <a id="reading-method-capi_b300240bbb38e718"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\fa16_norm`](../../docs/core_catalog/bindings/math.lm2#L32430)

  Calculates the norm of a vector of size n.

  **Call shape [`fa16_norm`](../../docs/core_catalog/bindings/math.lm2#L32430):**

  ```lm2
  math.linear\libfixmatrix\fa16_norm(input_a input_a_stride input_n)
  ```

  <a id="worked-capi_c894517d45a4f507"></a>
  **LMX example · `fa16_norm`**

  Collect the inputs of `fa16_norm` in one method description.

  ```lm2
  ReadFa16Norm:
      const: a :@math.linear\libfixmatrix\fix16_t
      uint_fast8_t: a_stride n
      return: math.linear\libfixmatrix\fix16_t
      run:
          return: math.linear\libfixmatrix\fa16_norm(a a_stride n)
  ```

  Calling `run` yields a `fix16_t` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  Calculates the norm of a vector

  </details>

  **C implementation — source variants:** [fixarray.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=en#line-121) · [fixarray.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=en#line-161)

  Source: [fixarray.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=en#line-120) · [fixarray.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.h&lang=en#line-14) · [LMX adapter: math.lm2:32420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32420)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_c894517d45a4f507).

  <a id="reading-method-capi_c894517d45a4f507"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\fa16_unalias`](../../docs/core_catalog/bindings/math.lm2#L32395)

  Unalias function arguments using a temporary storage if necessary (not really related to arrays, but common to fixquat/fixvector/fixmatrix)

  **Call shape [`fa16_unalias`](../../docs/core_catalog/bindings/math.lm2#L32395):**

  ```lm2
  math.linear\libfixmatrix\fa16_unalias(input_dest input_a input_b input_tmp input_size)
  ```

  **C implementation:** [fixarray.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=en#line-199)

  Source: [fixarray.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.h&lang=en#line-17) · [LMX adapter: math.lm2:32382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32382) · [fixarray.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.h&lang=en#line-19) · [LMX adapter: math.lm2:32382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-32382)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_4640c8884ca5e34b).

  <a id="reading-method-capi_4640c8884ca5e34b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

<a id="family-boxes"></a>
### Axis-aligned bounds

| Arguments | Meaning and use |
| --- | --- |
| `box`, `aabb`, `other`, `box1`, `box2`, `aabb1`, `aabb2` | An AABB is specified by two corners: minimum and maximum, each with two or three coordinates. |
| `cropBox`, `cropAabb`, `clampBox`, `clampAabb` | Bounds used to intersect or clamp the resulting AABB. |
| `point`, `m` | Point to test, or the bounds transformation matrix. |
| `dest` | Storage for the two resulting corners; `glms_*` returns a structure by value. |

- [`math.linear\aabb2d_aabb`](../../docs/core_catalog/bindings/math.lm2#L24116)

  check if two AABB intersects

  **Call shape [`glm_aabb2d_aabb`](../../docs/core_catalog/bindings/math.lm2#L24116):**

  ```lm2
  math.linear\cglm\aabb2d_aabb(input_aabb input_other)
  ```

  **Implementation in header:** [aabb2d.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-216) · [LMX adapter: math.lm2:24109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24109)

  Source: [aabb2d.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-208) · [LMX adapter: math.lm2:24109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24109) · [aabb2d.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-216) · [LMX adapter: math.lm2:24109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24109)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6ce50acf2815dffb).

  <a id="reading-method-capi_6ce50acf2815dffb"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\aabb2d_center`](../../docs/core_catalog/bindings/math.lm2#L19336)

  computes center point of AABB

  **Call shape [`glm_aabb2d_center`](../../docs/core_catalog/bindings/math.lm2#L19336):**

  ```lm2
  math.linear\cglm\aabb2d_center(input_aabb input_dest)
  ```

  **Implementation in header:** [aabb2d.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-204) · [LMX adapter: math.lm2:19329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19329)

  Source: [aabb2d.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-196) · [LMX adapter: math.lm2:19329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19329) · [aabb2d.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-204) · [LMX adapter: math.lm2:19329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19329)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e64e049e0b8ec2ac).

  <a id="reading-method-capi_e64e049e0b8ec2ac"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\aabb2d_circle`](../../docs/core_catalog/bindings/math.lm2#L19391)

  check if AABB intersects with a circle

  **Call shape [`glm_aabb2d_circle`](../../docs/core_catalog/bindings/math.lm2#L19391):**

  ```lm2
  math.linear\cglm\aabb2d_circle(input_aabb input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Circle Representation in cglm: [center.x, center.y, radii]

  </details>

  **Implementation in header:** [aabb2d.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-231) · [LMX adapter: math.lm2:19383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19383)

  Source: [aabb2d.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-221) · [LMX adapter: math.lm2:19383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19383) · [aabb2d.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-231) · [LMX adapter: math.lm2:19383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19383)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_34995e756c6c080b).

  <a id="reading-method-capi_34995e756c6c080b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\aabb2d_contains`](../../docs/core_catalog/bindings/math.lm2#L24123)

  check if AABB contains other AABB

  **Call shape [`glm_aabb2d_contains`](../../docs/core_catalog/bindings/math.lm2#L24123):**

  ```lm2
  math.linear\cglm\aabb2d_contains(input_aabb input_other)
  ```

  **Implementation in header:** [aabb2d.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-265) · [LMX adapter: math.lm2:24109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24109)

  Source: [aabb2d.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-257) · [LMX adapter: math.lm2:24109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24109) · [aabb2d.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-265) · [LMX adapter: math.lm2:24109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24109)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6f20727aa6b2a2f8).

  <a id="reading-method-capi_6f20727aa6b2a2f8"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\aabb2d_copy`](../../docs/core_catalog/bindings/math.lm2#L24099)

  copy all members of [aabb] to [dest]

  **Call shape [`glm_aabb2d_copy`](../../docs/core_catalog/bindings/math.lm2#L24099):**

  ```lm2
  math.linear\cglm\aabb2d_copy(input_aabb input_dest)
  ```

  **Implementation in header:** [aabb2d.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-38) · [LMX adapter: math.lm2:24093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24093)

  Source: [aabb2d.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-30) · [LMX adapter: math.lm2:24093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24093) · [aabb2d.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-38) · [LMX adapter: math.lm2:24093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24093)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0add44387619f4c9).

  <a id="reading-method-capi_0add44387619f4c9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\aabb2d_crop`](../../docs/core_catalog/bindings/math.lm2#L24082)

  crops a bounding aabb with another one.

  **Call shape [`glm_aabb2d_crop`](../../docs/core_catalog/bindings/math.lm2#L24082):**

  ```lm2
  math.linear\cglm\aabb2d_crop(input_aabb input_cropAabb input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this could be useful for getting a baabb which fits with view frustum and
  object bounding aabbes. In this case you crop view frustum aabb with objects
  aabb

  </details>

  **Implementation in header:** [aabb2d.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-108) · [LMX adapter: math.lm2:24075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24075)

  Source: [aabb2d.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-95) · [LMX adapter: math.lm2:24075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24075) · [aabb2d.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-108) · [LMX adapter: math.lm2:24075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24075)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fc7e439f92baee43).

  <a id="reading-method-capi_fc7e439f92baee43"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\aabb2d_crop_until`](../../docs/core_catalog/bindings/math.lm2#L24063)

  crops a bounding aabb with another one.

  **Call shape [`glm_aabb2d_crop_until`](../../docs/core_catalog/bindings/math.lm2#L24063):**

  ```lm2
  math.linear\cglm\aabb2d_crop_until(input_aabb input_cropAabb input_clampAabb input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this could be useful for getting a baabb which fits with view frustum and
  object bounding aabbes. In this case you crop view frustum aabb with objects
  aabb

  </details>

  **Implementation in header:** [aabb2d.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-130) · [LMX adapter: math.lm2:24055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24055)

  Source: [aabb2d.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-116) · [LMX adapter: math.lm2:24055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24055) · [aabb2d.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-130) · [LMX adapter: math.lm2:24055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24055)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cff46a17191757e3).

  <a id="reading-method-capi_cff46a17191757e3"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\aabb2d_diag`](../../docs/core_catalog/bindings/math.lm2#L24159)

  distance between of min and max

  **Call shape [`glm_aabb2d_diag`](../../docs/core_catalog/bindings/math.lm2#L24159):**

  ```lm2
  math.linear\cglm\aabb2d_diag(input_aabb)
  ```

  **Implementation in header:** [aabb2d.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-169) · [LMX adapter: math.lm2:24153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24153)

  Source: [aabb2d.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-162) · [LMX adapter: math.lm2:24153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24153) · [aabb2d.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-169) · [LMX adapter: math.lm2:24153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24153)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d17d15fc291b7f13).

  <a id="reading-method-capi_d17d15fc291b7f13"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\aabb2d_invalidate`](../../docs/core_catalog/bindings/math.lm2#L24193)

  invalidate AABB min and max values

  **Call shape [`glm_aabb2d_invalidate`](../../docs/core_catalog/bindings/math.lm2#L24193):**

  ```lm2
  math.linear\cglm\aabb2d_invalidate(input_aabb)
  ```

  **Implementation in header:** [aabb2d.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-145) · [LMX adapter: math.lm2:24188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24188)

  Source: [aabb2d.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-138) · [LMX adapter: math.lm2:24188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24188) · [aabb2d.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-145) · [LMX adapter: math.lm2:24188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24188)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1790d63a15ce56cd).

  <a id="reading-method-capi_1790d63a15ce56cd"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\aabb2d_isvalid`](../../docs/core_catalog/bindings/math.lm2#L24149)

  check if AABB is valid or not

  **Call shape [`glm_aabb2d_isvalid`](../../docs/core_catalog/bindings/math.lm2#L24149):**

  ```lm2
  math.linear\cglm\aabb2d_isvalid(input_aabb)
  ```

  **Implementation in header:** [aabb2d.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-157) · [LMX adapter: math.lm2:24143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24143)

  Source: [aabb2d.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-150) · [LMX adapter: math.lm2:24143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24143) · [aabb2d.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-157) · [LMX adapter: math.lm2:24143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24143)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0059f91b7a1d57b8).

  <a id="reading-method-capi_0059f91b7a1d57b8"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\aabb2d_merge`](../../docs/core_catalog/bindings/math.lm2#L24044)

  merges two AABB bounding aabb and creates new one

  **Call shape [`glm_aabb2d_merge`](../../docs/core_catalog/bindings/math.lm2#L24044):**

  ```lm2
  math.linear\cglm\aabb2d_merge(input_aabb1 input_aabb2 input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  two aabb must be in same space, if one of aabb is in different space then
  you should consider to convert it's space by glm_aabb_space

  </details>

  **Implementation in header:** [aabb2d.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-87) · [LMX adapter: math.lm2:24037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24037)

  Source: [aabb2d.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-75) · [LMX adapter: math.lm2:24037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24037) · [aabb2d.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-87) · [LMX adapter: math.lm2:24037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24037)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_366cbd151b20ae34).

  <a id="reading-method-capi_366cbd151b20ae34"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\aabb2d_point`](../../docs/core_catalog/bindings/math.lm2#L19367)

  check if point is inside of AABB

  **Call shape [`glm_aabb2d_point`](../../docs/core_catalog/bindings/math.lm2#L19367):**

  ```lm2
  math.linear\cglm\aabb2d_point(input_aabb input_point)
  ```

  **Implementation in header:** [aabb2d.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-252) · [LMX adapter: math.lm2:19359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19359)

  Source: [aabb2d.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-244) · [LMX adapter: math.lm2:19359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19359) · [aabb2d.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-252) · [LMX adapter: math.lm2:19359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19359)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c41524256d026b3c).

  <a id="reading-method-capi_c41524256d026b3c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\aabb2d_radius`](../../docs/core_catalog/bindings/math.lm2#L24165)

  radius of sphere which surrounds AABB

  **Call shape [`glm_aabb2d_radius`](../../docs/core_catalog/bindings/math.lm2#L24165):**

  ```lm2
  math.linear\cglm\aabb2d_radius(input_aabb)
  ```

  **Implementation in header:** [aabb2d.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-192) · [LMX adapter: math.lm2:24153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24153)

  Source: [aabb2d.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-185) · [LMX adapter: math.lm2:24153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24153) · [aabb2d.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-192) · [LMX adapter: math.lm2:24153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24153)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_70c7cdf81efebe28).

  <a id="reading-method-capi_70c7cdf81efebe28"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\aabb2d_sizev`](../../docs/core_catalog/bindings/math.lm2#L19343)

  size of aabb

  **Call shape [`glm_aabb2d_sizev`](../../docs/core_catalog/bindings/math.lm2#L19343):**

  ```lm2
  math.linear\cglm\aabb2d_sizev(input_aabb input_dest)
  ```

  **Implementation in header:** [aabb2d.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-181) · [LMX adapter: math.lm2:19329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19329)

  Source: [aabb2d.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-173) · [LMX adapter: math.lm2:19329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19329) · [aabb2d.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-181) · [LMX adapter: math.lm2:19329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19329)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4fbb723693997f13).

  <a id="reading-method-capi_4fbb723693997f13"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\aabb2d_transform`](../../docs/core_catalog/bindings/math.lm2#L19317)

  apply transform to Axis-Aligned Bounding aabb

  **Call shape [`glm_aabb2d_transform`](../../docs/core_catalog/bindings/math.lm2#L19317):**

  ```lm2
  math.linear\cglm\aabb2d_transform(input_aabb input_m input_dest)
  ```

  **Implementation in header:** [aabb2d.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-52) · [LMX adapter: math.lm2:19308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19308)

  Source: [aabb2d.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-43) · [LMX adapter: math.lm2:19308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19308) · [aabb2d.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-52) · [LMX adapter: math.lm2:19308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19308)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5dc151aaf118ea24).

  <a id="reading-method-capi_5dc151aaf118ea24"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\aabb2d_zero`](../../docs/core_catalog/bindings/math.lm2#L24199)

  make [aabb] zero

  **Call shape [`glm_aabb2d_zero`](../../docs/core_catalog/bindings/math.lm2#L24199):**

  ```lm2
  math.linear\cglm\aabb2d_zero(input_aabb)
  ```

  **Implementation in header:** [aabb2d.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-25) · [LMX adapter: math.lm2:24188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24188)

  Source: [aabb2d.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-18) · [LMX adapter: math.lm2:24188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24188) · [aabb2d.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-25) · [LMX adapter: math.lm2:24188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24188)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_04a567549c3a0f39).

  <a id="reading-method-capi_04a567549c3a0f39"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\aabb_aabb`](../../docs/core_catalog/bindings/math.lm2#L25317)

  check if two AABB intersects

  **Call shape [`glm_aabb_aabb`](../../docs/core_catalog/bindings/math.lm2#L25317):**

  ```lm2
  math.linear\cglm\aabb_aabb(input_box input_other)
  ```

  **Implementation in header:** [box.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-219) · [LMX adapter: math.lm2:25310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25310)

  Source: [box.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-211) · [LMX adapter: math.lm2:25310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25310) · [box.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-219) · [LMX adapter: math.lm2:25310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25310)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_164da08c98386c28).

  <a id="reading-method-capi_164da08c98386c28"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\aabb_center`](../../docs/core_catalog/bindings/math.lm2#L20302)

  computes center point of AABB

  **Call shape [`glm_aabb_center`](../../docs/core_catalog/bindings/math.lm2#L20302):**

  ```lm2
  math.linear\cglm\aabb_center(input_box input_dest)
  ```

  **Implementation in header:** [box.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-207) · [LMX adapter: math.lm2:20295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20295)

  Source: [box.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-199) · [LMX adapter: math.lm2:20295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20295) · [box.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-207) · [LMX adapter: math.lm2:20295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20295)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c5e656cb24232502).

  <a id="reading-method-capi_c5e656cb24232502"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\aabb_contains`](../../docs/core_catalog/bindings/math.lm2#L25324)

  check if AABB contains other AABB

  **Call shape [`glm_aabb_contains`](../../docs/core_catalog/bindings/math.lm2#L25324):**

  ```lm2
  math.linear\cglm\aabb_contains(input_box input_other)
  ```

  **Implementation in header:** [box.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-275) · [LMX adapter: math.lm2:25310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25310)

  Source: [box.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-267) · [LMX adapter: math.lm2:25310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25310) · [box.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-275) · [LMX adapter: math.lm2:25310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25310)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cc7b4afeb969b474).

  <a id="reading-method-capi_cc7b4afeb969b474"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\aabb_crop`](../../docs/core_catalog/bindings/math.lm2#L25299)

  crops a bounding box with another one.

  **Call shape [`glm_aabb_crop`](../../docs/core_catalog/bindings/math.lm2#L25299):**

  ```lm2
  math.linear\cglm\aabb_crop(input_box input_cropBox input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this could be useful for getting a bbox which fits with view frustum and
  object bounding boxes. In this case you crop view frustum box with objects
  box

  </details>

  **Implementation in header:** [box.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-88) · [LMX adapter: math.lm2:25292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25292)

  Source: [box.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-75) · [LMX adapter: math.lm2:25292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25292) · [box.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-88) · [LMX adapter: math.lm2:25292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25292)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d993c328a052268e).

  <a id="reading-method-capi_d993c328a052268e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\aabb_crop_until`](../../docs/core_catalog/bindings/math.lm2#L25280)

  crops a bounding box with another one.

  **Call shape [`glm_aabb_crop_until`](../../docs/core_catalog/bindings/math.lm2#L25280):**

  ```lm2
  math.linear\cglm\aabb_crop_until(input_box input_cropBox input_clampBox input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this could be useful for getting a bbox which fits with view frustum and
  object bounding boxes. In this case you crop view frustum box with objects
  box

  </details>

  **Implementation in header:** [box.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-112) · [LMX adapter: math.lm2:25272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25272)

  Source: [box.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-98) · [LMX adapter: math.lm2:25272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25272) · [box.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-112) · [LMX adapter: math.lm2:25272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25272)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ce29ef2b6e5b059c).

  <a id="reading-method-capi_ce29ef2b6e5b059c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\aabb_invalidate`](../../docs/core_catalog/bindings/math.lm2#L25394)

  invalidate AABB min and max values

  **Call shape [`glm_aabb_invalidate`](../../docs/core_catalog/bindings/math.lm2#L25394):**

  ```lm2
  math.linear\cglm\aabb_invalidate(input_box)
  ```

  **Implementation in header:** [box.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-160) · [LMX adapter: math.lm2:25389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25389)

  Source: [box.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-153) · [LMX adapter: math.lm2:25389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25389) · [box.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-160) · [LMX adapter: math.lm2:25389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25389)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d05e7563fd47c378).

  <a id="reading-method-capi_d05e7563fd47c378"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\aabb_isvalid`](../../docs/core_catalog/bindings/math.lm2#L25350)

  check if AABB is valid or not

  **Call shape [`glm_aabb_isvalid`](../../docs/core_catalog/bindings/math.lm2#L25350):**

  ```lm2
  math.linear\cglm\aabb_isvalid(input_box)
  ```

  **Implementation in header:** [box.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-172) · [LMX adapter: math.lm2:25344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25344)

  Source: [box.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-165) · [LMX adapter: math.lm2:25344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25344) · [box.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-172) · [LMX adapter: math.lm2:25344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25344)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6b6ab7c5a02440f9).

  <a id="reading-method-capi_6b6ab7c5a02440f9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\aabb_merge`](../../docs/core_catalog/bindings/math.lm2#L25261)

  merges two AABB bounding box and creates new one

  **Call shape [`glm_aabb_merge`](../../docs/core_catalog/bindings/math.lm2#L25261):**

  ```lm2
  math.linear\cglm\aabb_merge(input_box1 input_box2 input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  two box must be in same space, if one of box is in different space then
  you should consider to convert it's space by glm_box_space

  </details>

  **Implementation in header:** [box.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-65) · [LMX adapter: math.lm2:25254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25254)

  Source: [box.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-53) · [LMX adapter: math.lm2:25254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25254) · [box.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-65) · [LMX adapter: math.lm2:25254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25254)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cda4552b32831709).

  <a id="reading-method-capi_cda4552b32831709"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\aabb_point`](../../docs/core_catalog/bindings/math.lm2#L20320)

  check if point is inside of AABB

  **Call shape [`glm_aabb_point`](../../docs/core_catalog/bindings/math.lm2#L20320):**

  ```lm2
  math.linear\cglm\aabb_point(input_box input_point)
  ```

  **Implementation in header:** [box.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-261) · [LMX adapter: math.lm2:20312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20312)

  Source: [box.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-253) · [LMX adapter: math.lm2:20312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20312) · [box.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-261) · [LMX adapter: math.lm2:20312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20312)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6f755a9cae58c27c).

  <a id="reading-method-capi_6f755a9cae58c27c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\aabb_print`](../../docs/core_catalog/bindings/math.lm2#L20031)

  **Call shape [`glm_aabb_print`](../../docs/core_catalog/bindings/math.lm2#L20031):**

  ```lm2
  math.linear\cglm\aabb_print(input_bbox input_tag input_ostream)
  ```

  **Implementation in header:** [io.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-390) · [LMX adapter: math.lm2:20023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20023)

  Source: [io.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-390) · [LMX adapter: math.lm2:20023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20023) · [io.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-390) · [LMX adapter: math.lm2:20023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20023)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c724aec6bd95f2d7).

  <a id="reading-method-capi_c724aec6bd95f2d7"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\aabb_radius`](../../docs/core_catalog/bindings/math.lm2#L25360)

  radius of sphere which surrounds AABB

  **Call shape [`glm_aabb_radius`](../../docs/core_catalog/bindings/math.lm2#L25360):**

  ```lm2
  math.linear\cglm\aabb_radius(input_box)
  ```

  **Implementation in header:** [box.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-195) · [LMX adapter: math.lm2:25354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25354)

  Source: [box.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-188) · [LMX adapter: math.lm2:25354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25354) · [box.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-195) · [LMX adapter: math.lm2:25354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25354)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f72151c2cab619a4).

  <a id="reading-method-capi_f72151c2cab619a4"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\aabb_size`](../../docs/core_catalog/bindings/math.lm2#L25366)

  distance between of min and max

  **Call shape [`glm_aabb_size`](../../docs/core_catalog/bindings/math.lm2#L25366):**

  ```lm2
  math.linear\cglm\aabb_size(input_box)
  ```

  <a id="worked-capi_2991a9ea85b46c5e"></a>
  **LMX example · `glm_aabb_size`**

  A box measures 3 by 4 by 12. Find the radius of the sphere through its corners.

  ```lm2
  float:
      diagonal := math.linear\cglm\aabb_size(box), radius := diagonal / 2.0
  ```

  The diagonal is 13 and the radius is 6.5.

  **Implementation in header:** [box.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-184) · [LMX adapter: math.lm2:25354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25354)

  Source: [box.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-177) · [LMX adapter: math.lm2:25354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25354) · [box.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-184) · [LMX adapter: math.lm2:25354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25354)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2991a9ea85b46c5e).

  <a id="reading-method-capi_2991a9ea85b46c5e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\aabb_sphere`](../../docs/core_catalog/bindings/math.lm2#L20368)

  check if AABB intersects with sphere

  **Call shape [`glm_aabb_sphere`](../../docs/core_catalog/bindings/math.lm2#L20368):**

  ```lm2
  math.linear\cglm\aabb_sphere(input_box input_s)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  https://github.com/erich666/GraphicsGems/blob/master/gems/BoxSphere.c
  Solid Box - Solid Sphere test.

  Sphere Representation in cglm: [center.x, center.y, center.z, radii]

  </details>

  **Implementation in header:** [box.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-238) · [LMX adapter: math.lm2:20360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20360)

  Source: [box.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-225) · [LMX adapter: math.lm2:20360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20360) · [box.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-238) · [LMX adapter: math.lm2:20360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20360)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_497a394f59373836).

  <a id="reading-method-capi_497a394f59373836"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\aabb_transform`](../../docs/core_catalog/bindings/math.lm2#L20283)

  apply transform to Axis-Aligned Bounding Box

  **Call shape [`glm_aabb_transform`](../../docs/core_catalog/bindings/math.lm2#L20283):**

  ```lm2
  math.linear\cglm\aabb_transform(input_box input_m input_dest)
  ```

  **Implementation in header:** [box.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-25) · [LMX adapter: math.lm2:20274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20274)

  Source: [box.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-16) · [LMX adapter: math.lm2:20274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20274) · [box.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-25) · [LMX adapter: math.lm2:20274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20274)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_221f0e7d2821e3ea).

  <a id="reading-method-capi_221f0e7d2821e3ea"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_aabb2d_aabb`](../../docs/core_catalog/bindings/math.lm2#L24133)

  **Call shape [`glmc_aabb2d_aabb`](../../docs/core_catalog/bindings/math.lm2#L24133):**

  ```lm2
  math.linear\cglm\glmc_aabb2d_aabb(input_aabb input_other)
  ```

  **C implementation:** [aabb2d.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-88)

  Source: [aabb2d.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-72) · [LMX adapter: math.lm2:24127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24127) · [aabb2d.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-88)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_69a995d926fbb135).

  <a id="reading-method-capi_69a995d926fbb135"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_aabb2d_center`](../../docs/core_catalog/bindings/math.lm2#L19349)

  **Call shape [`glmc_aabb2d_center`](../../docs/core_catalog/bindings/math.lm2#L19349):**

  ```lm2
  math.linear\cglm\glmc_aabb2d_center(input_aabb input_dest)
  ```

  **C implementation:** [aabb2d.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-82)

  Source: [aabb2d.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-68) · [LMX adapter: math.lm2:19329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19329) · [aabb2d.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-82)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d22106a823580d46).

  <a id="reading-method-capi_d22106a823580d46"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_aabb2d_circle`](../../docs/core_catalog/bindings/math.lm2#L19402)

  **Call shape [`glmc_aabb2d_circle`](../../docs/core_catalog/bindings/math.lm2#L19402):**

  ```lm2
  math.linear\cglm\glmc_aabb2d_circle(input_aabb input_s)
  ```

  **C implementation:** [aabb2d.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-106)

  Source: [aabb2d.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-84) · [LMX adapter: math.lm2:19395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19395) · [aabb2d.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-106)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e1fced1a645b8278).

  <a id="reading-method-capi_e1fced1a645b8278"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_aabb2d_contains`](../../docs/core_catalog/bindings/math.lm2#L24139)

  **Call shape [`glmc_aabb2d_contains`](../../docs/core_catalog/bindings/math.lm2#L24139):**

  ```lm2
  math.linear\cglm\glmc_aabb2d_contains(input_aabb input_other)
  ```

  **C implementation:** [aabb2d.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-100)

  Source: [aabb2d.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-80) · [LMX adapter: math.lm2:24127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24127) · [aabb2d.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-100)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_71c1c5a79016cd4b).

  <a id="reading-method-capi_71c1c5a79016cd4b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_aabb2d_copy`](../../docs/core_catalog/bindings/math.lm2#L24105)

  **Call shape [`glmc_aabb2d_copy`](../../docs/core_catalog/bindings/math.lm2#L24105):**

  ```lm2
  math.linear\cglm\glmc_aabb2d_copy(input_aabb input_dest)
  ```

  **C implementation:** [aabb2d.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-19)

  Source: [aabb2d.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-25) · [LMX adapter: math.lm2:24093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24093) · [aabb2d.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3092f31a0c6382f7).

  <a id="reading-method-capi_3092f31a0c6382f7"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_aabb2d_crop`](../../docs/core_catalog/bindings/math.lm2#L24089)

  **Call shape [`glmc_aabb2d_crop`](../../docs/core_catalog/bindings/math.lm2#L24089):**

  ```lm2
  math.linear\cglm\glmc_aabb2d_crop(input_aabb input_cropAabb input_dest)
  ```

  **C implementation:** [aabb2d.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-37)

  Source: [aabb2d.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-37) · [LMX adapter: math.lm2:24075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24075) · [aabb2d.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0ab4772e9b5274e8).

  <a id="reading-method-capi_0ab4772e9b5274e8"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_aabb2d_crop_until`](../../docs/core_catalog/bindings/math.lm2#L24071)

  **Call shape [`glmc_aabb2d_crop_until`](../../docs/core_catalog/bindings/math.lm2#L24071):**

  ```lm2
  math.linear\cglm\glmc_aabb2d_crop_until(input_aabb input_cropAabb input_clampAabb input_dest)
  ```

  **C implementation:** [aabb2d.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-43)

  Source: [aabb2d.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-41) · [LMX adapter: math.lm2:24055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24055) · [aabb2d.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7929d382702227cd).

  <a id="reading-method-capi_7929d382702227cd"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_aabb2d_diag`](../../docs/core_catalog/bindings/math.lm2#L24170)

  **Call shape [`glmc_aabb2d_diag`](../../docs/core_catalog/bindings/math.lm2#L24170):**

  ```lm2
  math.linear\cglm\glmc_aabb2d_diag(input_aabb)
  ```

  **C implementation:** [aabb2d.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-64)

  Source: [aabb2d.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-56) · [LMX adapter: math.lm2:24153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24153) · [aabb2d.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-64)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8910433192d20747).

  <a id="reading-method-capi_8910433192d20747"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_aabb2d_invalidate`](../../docs/core_catalog/bindings/math.lm2#L24204)

  **Call shape [`glmc_aabb2d_invalidate`](../../docs/core_catalog/bindings/math.lm2#L24204):**

  ```lm2
  math.linear\cglm\glmc_aabb2d_invalidate(input_aabb)
  ```

  **C implementation:** [aabb2d.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-52)

  Source: [aabb2d.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-48) · [LMX adapter: math.lm2:24188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24188) · [aabb2d.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-52)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c88db1c999ba7b2a).

  <a id="reading-method-capi_c88db1c999ba7b2a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_aabb2d_isvalid`](../../docs/core_catalog/bindings/math.lm2#L24184)

  **Call shape [`glmc_aabb2d_isvalid`](../../docs/core_catalog/bindings/math.lm2#L24184):**

  ```lm2
  math.linear\cglm\glmc_aabb2d_isvalid(input_aabb)
  ```

  **C implementation:** [aabb2d.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-58)

  Source: [aabb2d.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-52) · [LMX adapter: math.lm2:24179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24179) · [aabb2d.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-58)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3037a517dbcfddb1).

  <a id="reading-method-capi_3037a517dbcfddb1"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_aabb2d_merge`](../../docs/core_catalog/bindings/math.lm2#L24051)

  **Call shape [`glmc_aabb2d_merge`](../../docs/core_catalog/bindings/math.lm2#L24051):**

  ```lm2
  math.linear\cglm\glmc_aabb2d_merge(input_aabb1 input_aabb2 input_dest)
  ```

  **C implementation:** [aabb2d.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-31)

  Source: [aabb2d.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-33) · [LMX adapter: math.lm2:24037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24037) · [aabb2d.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_efd88be539aafa85).

  <a id="reading-method-capi_efd88be539aafa85"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_aabb2d_point`](../../docs/core_catalog/bindings/math.lm2#L19378)

  **Call shape [`glmc_aabb2d_point`](../../docs/core_catalog/bindings/math.lm2#L19378):**

  ```lm2
  math.linear\cglm\glmc_aabb2d_point(input_aabb input_point)
  ```

  **C implementation:** [aabb2d.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-94)

  Source: [aabb2d.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-76) · [LMX adapter: math.lm2:19371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19371) · [aabb2d.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-94)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e8cef601fd8cb849).

  <a id="reading-method-capi_e8cef601fd8cb849"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_aabb2d_radius`](../../docs/core_catalog/bindings/math.lm2#L24175)

  **Call shape [`glmc_aabb2d_radius`](../../docs/core_catalog/bindings/math.lm2#L24175):**

  ```lm2
  math.linear\cglm\glmc_aabb2d_radius(input_aabb)
  ```

  **C implementation:** [aabb2d.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-76)

  Source: [aabb2d.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-64) · [LMX adapter: math.lm2:24153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24153) · [aabb2d.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-76)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f32ee43e2dde2b08).

  <a id="reading-method-capi_f32ee43e2dde2b08"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_aabb2d_sizev`](../../docs/core_catalog/bindings/math.lm2#L19355)

  **Call shape [`glmc_aabb2d_sizev`](../../docs/core_catalog/bindings/math.lm2#L19355):**

  ```lm2
  math.linear\cglm\glmc_aabb2d_sizev(input_aabb input_dest)
  ```

  **C implementation:** [aabb2d.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-70)

  Source: [aabb2d.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-60) · [LMX adapter: math.lm2:19329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19329) · [aabb2d.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-70)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9d7a566c2adcad47).

  <a id="reading-method-capi_9d7a566c2adcad47"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_aabb2d_transform`](../../docs/core_catalog/bindings/math.lm2#L19324)

  **Call shape [`glmc_aabb2d_transform`](../../docs/core_catalog/bindings/math.lm2#L19324):**

  ```lm2
  math.linear\cglm\glmc_aabb2d_transform(input_aabb input_m input_dest)
  ```

  **C implementation:** [aabb2d.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-25)

  Source: [aabb2d.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-29) · [LMX adapter: math.lm2:19308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19308) · [aabb2d.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_701a98564c199162).

  <a id="reading-method-capi_701a98564c199162"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_aabb2d_zero`](../../docs/core_catalog/bindings/math.lm2#L24210)

  DEPRECATED! use _diag

  **Call shape [`glmc_aabb2d_zero`](../../docs/core_catalog/bindings/math.lm2#L24210):**

  ```lm2
  math.linear\cglm\glmc_aabb2d_zero(input_aabb)
  ```

  **C implementation:** [aabb2d.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-13)

  Source: [aabb2d.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-16) · [LMX adapter: math.lm2:24188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24188) · [aabb2d.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-21) · [LMX adapter: math.lm2:24188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24188)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8752de98eceda354).

  <a id="reading-method-capi_8752de98eceda354"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_aabb_aabb`](../../docs/core_catalog/bindings/math.lm2#L25334)

  **Call shape [`glmc_aabb_aabb`](../../docs/core_catalog/bindings/math.lm2#L25334):**

  ```lm2
  math.linear\cglm\glmc_aabb_aabb(input_box input_other)
  ```

  **C implementation:** [box.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-76)

  Source: [box.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=en#line-61) · [LMX adapter: math.lm2:25328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25328) · [box.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-76)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_701275b47c4f527e).

  <a id="reading-method-capi_701275b47c4f527e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_aabb_center`](../../docs/core_catalog/bindings/math.lm2#L20308)

  **Call shape [`glmc_aabb_center`](../../docs/core_catalog/bindings/math.lm2#L20308):**

  ```lm2
  math.linear\cglm\glmc_aabb_center(input_box input_dest)
  ```

  **C implementation:** [box.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-70)

  Source: [box.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=en#line-57) · [LMX adapter: math.lm2:20295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20295) · [box.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-70)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_afd745a2f1ba8ca3).

  <a id="reading-method-capi_afd745a2f1ba8ca3"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_aabb_contains`](../../docs/core_catalog/bindings/math.lm2#L25340)

  **Call shape [`glmc_aabb_contains`](../../docs/core_catalog/bindings/math.lm2#L25340):**

  ```lm2
  math.linear\cglm\glmc_aabb_contains(input_box input_other)
  ```

  **C implementation:** [box.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-88)

  Source: [box.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=en#line-69) · [LMX adapter: math.lm2:25328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25328) · [box.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-88)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b3739c87a6bf21f0).

  <a id="reading-method-capi_b3739c87a6bf21f0"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_aabb_crop`](../../docs/core_catalog/bindings/math.lm2#L25306)

  **Call shape [`glmc_aabb_crop`](../../docs/core_catalog/bindings/math.lm2#L25306):**

  ```lm2
  math.linear\cglm\glmc_aabb_crop(input_box input_cropBox input_dest)
  ```

  **C implementation:** [box.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-25)

  Source: [box.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=en#line-26) · [LMX adapter: math.lm2:25292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25292) · [box.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1bb2dd3cc444f10f).

  <a id="reading-method-capi_1bb2dd3cc444f10f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_aabb_crop_until`](../../docs/core_catalog/bindings/math.lm2#L25288)

  **Call shape [`glmc_aabb_crop_until`](../../docs/core_catalog/bindings/math.lm2#L25288):**

  ```lm2
  math.linear\cglm\glmc_aabb_crop_until(input_box input_cropBox input_clampBox input_dest)
  ```

  **C implementation:** [box.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-31)

  Source: [box.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=en#line-30) · [LMX adapter: math.lm2:25272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25272) · [box.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6d1232b70b8d96aa).

  <a id="reading-method-capi_6d1232b70b8d96aa"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_aabb_invalidate`](../../docs/core_catalog/bindings/math.lm2#L25399)

  **Call shape [`glmc_aabb_invalidate`](../../docs/core_catalog/bindings/math.lm2#L25399):**

  ```lm2
  math.linear\cglm\glmc_aabb_invalidate(input_box)
  ```

  **C implementation:** [box.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-46)

  Source: [box.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=en#line-41) · [LMX adapter: math.lm2:25389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25389) · [box.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_48a6d45004febaf5).

  <a id="reading-method-capi_48a6d45004febaf5"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_aabb_isvalid`](../../docs/core_catalog/bindings/math.lm2#L25385)

  **Call shape [`glmc_aabb_isvalid`](../../docs/core_catalog/bindings/math.lm2#L25385):**

  ```lm2
  math.linear\cglm\glmc_aabb_isvalid(input_box)
  ```

  **C implementation:** [box.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-52)

  Source: [box.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=en#line-45) · [LMX adapter: math.lm2:25380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25380) · [box.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-52)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1e6e2f1b49b2ec0f).

  <a id="reading-method-capi_1e6e2f1b49b2ec0f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_aabb_merge`](../../docs/core_catalog/bindings/math.lm2#L25268)

  **Call shape [`glmc_aabb_merge`](../../docs/core_catalog/bindings/math.lm2#L25268):**

  ```lm2
  math.linear\cglm\glmc_aabb_merge(input_box1 input_box2 input_dest)
  ```

  **C implementation:** [box.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-19)

  Source: [box.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=en#line-22) · [LMX adapter: math.lm2:25254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25254) · [box.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8bab67cf938fd728).

  <a id="reading-method-capi_8bab67cf938fd728"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_aabb_point`](../../docs/core_catalog/bindings/math.lm2#L20331)

  **Call shape [`glmc_aabb_point`](../../docs/core_catalog/bindings/math.lm2#L20331):**

  ```lm2
  math.linear\cglm\glmc_aabb_point(input_box input_point)
  ```

  **C implementation:** [box.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-82)

  Source: [box.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=en#line-65) · [LMX adapter: math.lm2:20324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20324) · [box.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-82)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_23a3dc4c534e98f5).

  <a id="reading-method-capi_23a3dc4c534e98f5"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_aabb_radius`](../../docs/core_catalog/bindings/math.lm2#L25371)

  **Call shape [`glmc_aabb_radius`](../../docs/core_catalog/bindings/math.lm2#L25371):**

  ```lm2
  math.linear\cglm\glmc_aabb_radius(input_box)
  ```

  **C implementation:** [box.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-64)

  Source: [box.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=en#line-53) · [LMX adapter: math.lm2:25354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25354) · [box.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-64)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2a45d861b958b5e5).

  <a id="reading-method-capi_2a45d861b958b5e5"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_aabb_size`](../../docs/core_catalog/bindings/math.lm2#L25376)

  **Call shape [`glmc_aabb_size`](../../docs/core_catalog/bindings/math.lm2#L25376):**

  ```lm2
  math.linear\cglm\glmc_aabb_size(input_box)
  ```

  **C implementation:** [box.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-58)

  Source: [box.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=en#line-49) · [LMX adapter: math.lm2:25354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25354) · [box.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-58)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2e4a6a4288f13c1b).

  <a id="reading-method-capi_2e4a6a4288f13c1b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_aabb_sphere`](../../docs/core_catalog/bindings/math.lm2#L20379)

  **Call shape [`glmc_aabb_sphere`](../../docs/core_catalog/bindings/math.lm2#L20379):**

  ```lm2
  math.linear\cglm\glmc_aabb_sphere(input_box input_s)
  ```

  **C implementation:** [box.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-94)

  Source: [box.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=en#line-73) · [LMX adapter: math.lm2:20372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20372) · [box.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-94)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fa45c4ecfd0e6fb9).

  <a id="reading-method-capi_fa45c4ecfd0e6fb9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_aabb_transform`](../../docs/core_catalog/bindings/math.lm2#L20290)

  **Call shape [`glmc_aabb_transform`](../../docs/core_catalog/bindings/math.lm2#L20290):**

  ```lm2
  math.linear\cglm\glmc_aabb_transform(input_box input_m input_dest)
  ```

  **C implementation:** [box.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-13)

  Source: [box.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=en#line-18) · [LMX adapter: math.lm2:20274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20274) · [box.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5dbc9cccb13019cc).

  <a id="reading-method-capi_5dbc9cccb13019cc"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_aabb2d_`](../../docs/core_catalog/bindings/math.lm2#L24010)

  apply transform to Axis-Aligned Bounding Box

  **Call shape [`glms_aabb2d_`](../../docs/core_catalog/bindings/math.lm2#L24010):**

  ```lm2
  math.linear\cglm\glms_aabb2d_(input_arg1)
  ```

  <details>
  <summary>Implementation in header — source variants (14)</summary>

  - [aabb2d.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-30) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24003)
  - [aabb2d.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-51) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24003)
  - [aabb2d.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-75) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24003)
  - [aabb2d.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-100) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24003)
  - [aabb2d.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-115) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24003)
  - [aabb2d.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-127) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24003)
  - [aabb2d.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-140) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24003)
  - [aabb2d.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-155) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24003)
  - [aabb2d.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-170) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24003)
  - [aabb2d.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-182) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24003)
  - [aabb2d.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-194) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24003)
  - [aabb2d.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-214) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24003)
  - [aabb2d.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-229) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24003)
  - [aabb2d.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-244) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24003)

  </details>

  Source: [aabb2d.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-21) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24003) · [aabb2d.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-30) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24003)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ee2178e4b03b390c).

  <a id="reading-method-capi_ee2178e4b03b390c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_aabb_`](../../docs/core_catalog/bindings/math.lm2#L24018)

  apply transform to Axis-Aligned Bounding Box

  **Call shape [`glms_aabb_`](../../docs/core_catalog/bindings/math.lm2#L24018):**

  ```lm2
  math.linear\cglm\glms_aabb_(input_arg1)
  ```

  <details>
  <summary>Implementation in header — source variants (14)</summary>

  - [box.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-30) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24003)
  - [box.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-51) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24003)
  - [box.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-75) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24003)
  - [box.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-100) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24003)
  - [box.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-124) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24003)
  - [box.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-140) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24003)
  - [box.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-152) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24003)
  - [box.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-165) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24003)
  - [box.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-176) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24003)
  - [box.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-188) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24003)
  - [box.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-200) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24003)
  - [box.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-220) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24003)
  - [box.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-235) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24003)
  - [box.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-250) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24003)

  </details>

  Source: [box.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-21) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24003) · [box.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-30) · [LMX adapter: math.lm2:24003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24003)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c91e74e3cadc005f).

  <a id="reading-method-capi_c91e74e3cadc005f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_aabb_aabb`](../../docs/core_catalog/bindings/math.lm2#L27111)

  **Call shape [`glms_aabb_aabb`](../../docs/core_catalog/bindings/math.lm2#L27111):**

  ```lm2
  math.linear\cglm\glms_aabb_aabb(input_box input_other)
  ```

  **Implementation in header:** [box.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-200) · [LMX adapter: math.lm2:27105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27105)

  Source: [box.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-200) · [LMX adapter: math.lm2:27105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27105) · [box.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-195) · [LMX adapter: math.lm2:27105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27105)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d99fe93337d30443).

  <a id="reading-method-capi_d99fe93337d30443"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_aabb_center`](../../docs/core_catalog/bindings/math.lm2#L27196)

  **Call shape [`glms_aabb_center`](../../docs/core_catalog/bindings/math.lm2#L27196):**

  ```lm2
  math.linear\cglm\glms_aabb_center(input_box)
  ```

  **Implementation in header:** [box.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-188) · [LMX adapter: math.lm2:27190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27190)

  Source: [box.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-188) · [LMX adapter: math.lm2:27190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27190) · [box.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-183) · [LMX adapter: math.lm2:27190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27190)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9b3819837b5ed58c).

  <a id="reading-method-capi_9b3819837b5ed58c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_aabb_contains`](../../docs/core_catalog/bindings/math.lm2#L27118)

  **Call shape [`glms_aabb_contains`](../../docs/core_catalog/bindings/math.lm2#L27118):**

  ```lm2
  math.linear\cglm\glms_aabb_contains(input_box input_other)
  ```

  **Implementation in header:** [box.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-250) · [LMX adapter: math.lm2:27105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27105)

  Source: [box.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-250) · [LMX adapter: math.lm2:27105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27105) · [box.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-245) · [LMX adapter: math.lm2:27105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27105)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6989d7677ab5cab0).

  <a id="reading-method-capi_6989d7677ab5cab0"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_aabb_crop`](../../docs/core_catalog/bindings/math.lm2#L27101)

  **Call shape [`glms_aabb_crop`](../../docs/core_catalog/bindings/math.lm2#L27101):**

  ```lm2
  math.linear\cglm\glms_aabb_crop(input_box input_cropBox input_dest)
  ```

  **Implementation in header:** [box.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-75) · [LMX adapter: math.lm2:27094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27094)

  Source: [box.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-75) · [LMX adapter: math.lm2:27094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27094) · [box.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-69) · [LMX adapter: math.lm2:27094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27094)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_02c4c4575e82c4b4).

  <a id="reading-method-capi_02c4c4575e82c4b4"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_aabb_crop_until`](../../docs/core_catalog/bindings/math.lm2#L27090)

  **Call shape [`glms_aabb_crop_until`](../../docs/core_catalog/bindings/math.lm2#L27090):**

  ```lm2
  math.linear\cglm\glms_aabb_crop_until(input_box input_cropBox input_clampBox input_dest)
  ```

  **Implementation in header:** [box.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-100) · [LMX adapter: math.lm2:27082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27082)

  Source: [box.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-100) · [LMX adapter: math.lm2:27082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27082) · [box.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-93) · [LMX adapter: math.lm2:27082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27082)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c97a3fe6c00265b4).

  <a id="reading-method-capi_c97a3fe6c00265b4"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_aabb_invalidate`](../../docs/core_catalog/bindings/math.lm2#L27205)

  **Call shape [`glms_aabb_invalidate`](../../docs/core_catalog/bindings/math.lm2#L27205):**

  ```lm2
  math.linear\cglm\glms_aabb_invalidate(input_box)
  ```

  **Implementation in header:** [box.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-140) · [LMX adapter: math.lm2:27200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27200)

  Source: [box.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-140) · [LMX adapter: math.lm2:27200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27200) · [box.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-136) · [LMX adapter: math.lm2:27200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27200)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e198c112459b7baf).

  <a id="reading-method-capi_e198c112459b7baf"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_aabb_isvalid`](../../docs/core_catalog/bindings/math.lm2#L27127)

  **Call shape [`glms_aabb_isvalid`](../../docs/core_catalog/bindings/math.lm2#L27127):**

  ```lm2
  math.linear\cglm\glms_aabb_isvalid(input_box)
  ```

  **Implementation in header:** [box.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-152) · [LMX adapter: math.lm2:27122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27122)

  Source: [box.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-152) · [LMX adapter: math.lm2:27122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27122) · [box.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-148) · [LMX adapter: math.lm2:27122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27122)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2a5c334c8dd33eed).

  <a id="reading-method-capi_2a5c334c8dd33eed"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_aabb_merge`](../../docs/core_catalog/bindings/math.lm2#L27078)

  **Call shape [`glms_aabb_merge`](../../docs/core_catalog/bindings/math.lm2#L27078):**

  ```lm2
  math.linear\cglm\glms_aabb_merge(input_box1 input_box2 input_dest)
  ```

  **Implementation in header:** [box.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-51) · [LMX adapter: math.lm2:27072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27072)

  Source: [box.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-51) · [LMX adapter: math.lm2:27072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27072) · [box.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-45) · [LMX adapter: math.lm2:27072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27072)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ad2bcb2ff621b0bf).

  <a id="reading-method-capi_ad2bcb2ff621b0bf"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_aabb_point`](../../docs/core_catalog/bindings/math.lm2#L21961)

  **Call shape [`glms_aabb_point`](../../docs/core_catalog/bindings/math.lm2#L21961):**

  ```lm2
  math.linear\cglm\glms_aabb_point(input_box input_point)
  ```

  **Implementation in header:** [box.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-235) · [LMX adapter: math.lm2:21954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21954)

  Source: [box.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-235) · [LMX adapter: math.lm2:21954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21954) · [box.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-230) · [LMX adapter: math.lm2:21954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21954)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b830bd1a1a9433d9).

  <a id="reading-method-capi_b830bd1a1a9433d9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_aabb_print`](../../docs/core_catalog/bindings/math.lm2#L21839)

  **Call shape [`glms_aabb_print`](../../docs/core_catalog/bindings/math.lm2#L21839):**

  ```lm2
  math.linear\cglm\glms_aabb_print(input_bbox input_tag input_ostream)
  ```

  **Implementation in header:** [io.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-98) · [LMX adapter: math.lm2:21831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21831)

  Source: [io.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-98) · [LMX adapter: math.lm2:21831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21831) · [io.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-98) · [LMX adapter: math.lm2:21831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21831)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9ee63e0e35bd067f).

  <a id="reading-method-capi_9ee63e0e35bd067f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_aabb_radius`](../../docs/core_catalog/bindings/math.lm2#L27137)

  **Call shape [`glms_aabb_radius`](../../docs/core_catalog/bindings/math.lm2#L27137):**

  ```lm2
  math.linear\cglm\glms_aabb_radius(input_box)
  ```

  **Implementation in header:** [box.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-176) · [LMX adapter: math.lm2:27131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27131)

  Source: [box.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-176) · [LMX adapter: math.lm2:27131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27131) · [box.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-172) · [LMX adapter: math.lm2:27131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27131)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_83c7a23529a12a5c).

  <a id="reading-method-capi_83c7a23529a12a5c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_aabb_size`](../../docs/core_catalog/bindings/math.lm2#L27143)

  **Call shape [`glms_aabb_size`](../../docs/core_catalog/bindings/math.lm2#L27143):**

  ```lm2
  math.linear\cglm\glms_aabb_size(input_box)
  ```

  **Implementation in header:** [box.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-165) · [LMX adapter: math.lm2:27131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27131)

  Source: [box.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-165) · [LMX adapter: math.lm2:27131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27131) · [box.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-161) · [LMX adapter: math.lm2:27131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27131)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_68fc20b29964a443).

  <a id="reading-method-capi_68fc20b29964a443"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_aabb_sphere`](../../docs/core_catalog/bindings/math.lm2#L21973)

  **Call shape [`glms_aabb_sphere`](../../docs/core_catalog/bindings/math.lm2#L21973):**

  ```lm2
  math.linear\cglm\glms_aabb_sphere(input_box input_s)
  ```

  **Implementation in header:** [box.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-220) · [LMX adapter: math.lm2:21966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21966)

  Source: [box.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-220) · [LMX adapter: math.lm2:21966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21966) · [box.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-215) · [LMX adapter: math.lm2:21966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21966)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_702b0b463b24f238).

  <a id="reading-method-capi_702b0b463b24f238"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_aabb_transform`](../../docs/core_catalog/bindings/math.lm2#L21949)

  **Call shape [`glms_aabb_transform`](../../docs/core_catalog/bindings/math.lm2#L21949):**

  ```lm2
  math.linear\cglm\glms_aabb_transform(input_box input_m input_dest)
  ```

  **Implementation in header:** [box.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-30) · [LMX adapter: math.lm2:21938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21938)

  Source: [box.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-30) · [LMX adapter: math.lm2:21938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21938) · [box.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-24) · [LMX adapter: math.lm2:21938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21938)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2e5731df520eee5b).

  <a id="reading-method-capi_2e5731df520eee5b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

<a id="family-ray"></a>
### Rays and intersections

| Arguments | Meaning and use |
| --- | --- |
| `orig`, `origin`, `dir`, `direction` | Ray origin and direction are three-component vectors. |
| `v0`, `v1`, `v2` | The three triangle vertices. |
| `t`, `point` | `ray_at` computes `point = orig + t × dir`; `t` is the ray parameter. |
| `d` | Output ray–triangle intersection parameter. With a unit direction, it equals distance. |

- [`math.linear\ray_at`](../../docs/core_catalog/bindings/math.lm2#L21159)

  point using t by 𝐏(𝑡)=𝐀+𝑡𝐛

  **Call shape [`glm_ray_at`](../../docs/core_catalog/bindings/math.lm2#L21159):**

  ```lm2
  math.linear\cglm\ray_at(input_orig input_dir input_t input_point)
  ```

  **Implementation in header:** [ray.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fray.h&lang=en#line-168) · [LMX adapter: math.lm2:21141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21141)

  Source: [ray.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fray.h&lang=en#line-158) · [LMX adapter: math.lm2:21141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21141) · [ray.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fray.h&lang=en#line-168) · [LMX adapter: math.lm2:21141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21141)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3a438c598ed24fcb).

  <a id="reading-method-capi_3a438c598ed24fcb"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ray_triangle`](../../docs/core_catalog/bindings/math.lm2#L21518)

  Möller–Trumbore ray-triangle intersection algorithm

  **Result:** whether there is intersection

  **Call shape [`glm_ray_triangle`](../../docs/core_catalog/bindings/math.lm2#L21518):**

  ```lm2
  math.linear\cglm\ray_triangle(input_origin input_direction input_v0 input_v1 input_v2 input_d)
  ```

  **Implementation in header:** [ray.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fray.h&lang=en#line-42) · [LMX adapter: math.lm2:21505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21505)

  Source: [ray.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fray.h&lang=en#line-29) · [LMX adapter: math.lm2:21505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21505) · [ray.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fray.h&lang=en#line-42) · [LMX adapter: math.lm2:21505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21505)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d61be7030c99e806).

  <a id="reading-method-capi_d61be7030c99e806"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ray_at`](../../docs/core_catalog/bindings/math.lm2#L21150)

  **Call shape [`glmc_ray_at`](../../docs/core_catalog/bindings/math.lm2#L21150):**

  ```lm2
  math.linear\cglm\glmc_ray_at(input_orig input_dir input_t input_point)
  ```

  **C implementation:** [ray.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fray.c&lang=en#line-27)

  Source: [ray.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fray.h&lang=en#line-35) · [LMX adapter: math.lm2:21141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21141) · [ray.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fray.c&lang=en#line-27)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a9d1be2722ee1fbd).

  <a id="reading-method-capi_a9d1be2722ee1fbd"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ray_triangle`](../../docs/core_catalog/bindings/math.lm2#L21533)

  **Call shape [`glmc_ray_triangle`](../../docs/core_catalog/bindings/math.lm2#L21533):**

  ```lm2
  math.linear\cglm\glmc_ray_triangle(input_origin input_direction input_v0 input_v1 input_v2 input_d)
  ```

  **C implementation:** [ray.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fray.c&lang=en#line-6)

  Source: [ray.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fray.h&lang=en#line-18) · [LMX adapter: math.lm2:21522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21522) · [ray.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fray.c&lang=en#line-6)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_aa6b57a94c99d110).

  <a id="reading-method-capi_aa6b57a94c99d110"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ray_`](../../docs/core_catalog/bindings/math.lm2#L24032)

  Möller–Trumbore ray-triangle intersection algorithm

  **Result:** whether there is intersection

  **Call shape [`glms_ray_`](../../docs/core_catalog/bindings/math.lm2#L24032):**

  ```lm2
  math.linear\cglm\glms_ray_(input_arg1)
  ```

  <a id="worked-capi_a7e6b3d48f352a9b"></a>
  **LMX example · `glms_ray_`**

  Record the answer from `glms_ray_` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool math.linear\cglm\glms_ray_(inputTriangle1)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **Implementation in header — source variants:** [ray.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-31) · [LMX adapter: math.lm2:24023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24023) · [ray.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-62) · [LMX adapter: math.lm2:24023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24023) · [ray.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-80) · [LMX adapter: math.lm2:24023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24023)

  Source: [ray.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-18) · [LMX adapter: math.lm2:24023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24023) · [ray.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-31) · [LMX adapter: math.lm2:24023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24023)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a7e6b3d48f352a9b).

  <a id="reading-method-capi_a7e6b3d48f352a9b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ray_at`](../../docs/core_catalog/bindings/math.lm2#L22388)

  **Call shape [`glms_ray_at`](../../docs/core_catalog/bindings/math.lm2#L22388):**

  ```lm2
  math.linear\cglm\glms_ray_at(input_orig input_dir input_t)
  ```

  **Implementation in header:** [ray.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-80) · [LMX adapter: math.lm2:22380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22380)

  Source: [ray.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-80) · [LMX adapter: math.lm2:22380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22380) · [ray.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-74) · [LMX adapter: math.lm2:22380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22380)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e360991de0403c9d).

  <a id="reading-method-capi_e360991de0403c9d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ray_triangle`](../../docs/core_catalog/bindings/math.lm2#L22429)

  **Call shape [`glms_ray_triangle`](../../docs/core_catalog/bindings/math.lm2#L22429):**

  ```lm2
  math.linear\cglm\glms_ray_triangle(input_origin input_direction input_v0 input_v1 input_v2 input_d)
  ```

  **Implementation in header:** [ray.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-31) · [LMX adapter: math.lm2:22412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22412)

  Source: [ray.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-31) · [LMX adapter: math.lm2:22412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22412) · [ray.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-26) · [LMX adapter: math.lm2:22412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22412)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0ea4c7d7c0482a54).

  <a id="reading-method-capi_0ea4c7d7c0482a54"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

<a id="family-spheres"></a>
### Spheres and circles

| Arguments | Meaning and use |
| --- | --- |
| `s`, `s1`, `s2` | A sphere is stored as `[center.x, center.y, center.z, radius]`. |
| `origin`, `dir`, `point` | Ray origin, unit direction or point to test: three-component vectors. |
| `t1`, `t2` | Output parameters for the nearer and farther ray–sphere intersections. |
| `m`, `dest` | Transformation matrix and destination for the resulting sphere. |

- [`math.linear\ray_sphere`](../../docs/core_catalog/bindings/math.lm2#L21573)

  ray sphere intersection

  **Result:** whether there is intersection

  **Call shape [`glm_ray_sphere`](../../docs/core_catalog/bindings/math.lm2#L21573):**

  ```lm2
  math.linear\cglm\ray_sphere(input_origin input_dir input_s input_t1 input_t2)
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

  **Implementation in header:** [ray.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fray.h&lang=en#line-104) · [LMX adapter: math.lm2:21560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21560)

  Source: [ray.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fray.h&lang=en#line-82) · [LMX adapter: math.lm2:21560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21560) · [ray.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fray.h&lang=en#line-104) · [LMX adapter: math.lm2:21560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21560)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ef4c41f693a242ad).

  <a id="reading-method-capi_ef4c41f693a242ad"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\sphere_merge`](../../docs/core_catalog/bindings/math.lm2#L27642)

  merges two spheres and creates a new one

  **Call shape [`glm_sphere_merge`](../../docs/core_catalog/bindings/math.lm2#L27642):**

  ```lm2
  math.linear\cglm\sphere_merge(input_s1 input_s2 input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  two sphere must be in same space, for instance if one in world space then
  the other must be in world space too, not in local space.

  </details>

  **Implementation in header:** [sphere.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-60) · [LMX adapter: math.lm2:27628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27628)

  Source: [sphere.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-48) · [LMX adapter: math.lm2:27628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27628) · [sphere.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-60) · [LMX adapter: math.lm2:27628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27628)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7fadeea9b2968fd6).

  <a id="reading-method-capi_7fadeea9b2968fd6"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\sphere_point`](../../docs/core_catalog/bindings/math.lm2#L22871)

  check if sphere intersects with point

  **Call shape [`glm_sphere_point`](../../docs/core_catalog/bindings/math.lm2#L22871):**

  ```lm2
  math.linear\cglm\sphere_point(input_s input_point)
  ```

  **Implementation in header:** [sphere.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-93) · [LMX adapter: math.lm2:22863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22863)

  Source: [sphere.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-85) · [LMX adapter: math.lm2:22863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22863) · [sphere.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-93) · [LMX adapter: math.lm2:22863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22863)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8ce141ff67e4c26b).

  <a id="reading-method-capi_8ce141ff67e4c26b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\sphere_radii`](../../docs/core_catalog/bindings/math.lm2#L27679)

  helper for getting sphere radius

  **Result:** returns radii

  **Call shape [`glm_sphere_radii`](../../docs/core_catalog/bindings/math.lm2#L27679):**

  ```lm2
  math.linear\cglm\sphere_radii(input_s)
  ```

  **Implementation in header:** [sphere.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-30) · [LMX adapter: math.lm2:27667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27667)

  Source: [sphere.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-21) · [LMX adapter: math.lm2:27667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27667) · [sphere.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-30) · [LMX adapter: math.lm2:27667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27667)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7c20d9e0798da726).

  <a id="reading-method-capi_7c20d9e0798da726"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\sphere_sphere`](../../docs/core_catalog/bindings/math.lm2#L27653)

  check if two sphere intersects

  **Call shape [`glm_sphere_sphere`](../../docs/core_catalog/bindings/math.lm2#L27653):**

  ```lm2
  math.linear\cglm\sphere_sphere(input_s1 input_s2)
  ```

  **Implementation in header:** [sphere.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-81) · [LMX adapter: math.lm2:27646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27646)

  Source: [sphere.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-73) · [LMX adapter: math.lm2:27646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27646) · [sphere.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-81) · [LMX adapter: math.lm2:27646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27646)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e2ad1aeca575a8dc).

  <a id="reading-method-capi_e2ad1aeca575a8dc"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\sphere_transform`](../../docs/core_catalog/bindings/math.lm2#L22847)

  apply transform to sphere, it is just wrapper for glm_mat4_mulv3

  **Call shape [`glm_sphere_transform`](../../docs/core_catalog/bindings/math.lm2#L22847):**

  ```lm2
  math.linear\cglm\sphere_transform(input_s input_m input_dest)
  ```

  **Implementation in header:** [sphere.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-43) · [LMX adapter: math.lm2:22831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22831)

  Source: [sphere.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-34) · [LMX adapter: math.lm2:22831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22831) · [sphere.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-43) · [LMX adapter: math.lm2:22831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22831)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5c7b560c2dc5cc25).

  <a id="reading-method-capi_5c7b560c2dc5cc25"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ray_sphere`](../../docs/core_catalog/bindings/math.lm2#L21588)

  **Call shape [`glmc_ray_sphere`](../../docs/core_catalog/bindings/math.lm2#L21588):**

  ```lm2
  math.linear\cglm\glmc_ray_sphere(input_origin input_dir input_s input_t1 input_t2)
  ```

  **C implementation:** [ray.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fray.c&lang=en#line-17)

  Source: [ray.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fray.h&lang=en#line-27) · [LMX adapter: math.lm2:21577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21577) · [ray.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fray.c&lang=en#line-17)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_28493b2c09dad03b).

  <a id="reading-method-capi_28493b2c09dad03b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_sphere_merge`](../../docs/core_catalog/bindings/math.lm2#L27634)

  **Call shape [`glmc_sphere_merge`](../../docs/core_catalog/bindings/math.lm2#L27634):**

  ```lm2
  math.linear\cglm\glmc_sphere_merge(input_s1 input_s2 input_dest)
  ```

  **C implementation:** [sphere.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fsphere.c&lang=en#line-25)

  Source: [sphere.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fsphere.h&lang=en#line-26) · [LMX adapter: math.lm2:27628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27628) · [sphere.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fsphere.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b76fd02cf9369839).

  <a id="reading-method-capi_b76fd02cf9369839"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_sphere_point`](../../docs/core_catalog/bindings/math.lm2#L22882)

  **Call shape [`glmc_sphere_point`](../../docs/core_catalog/bindings/math.lm2#L22882):**

  ```lm2
  math.linear\cglm\glmc_sphere_point(input_s input_point)
  ```

  <a id="worked-capi_5be135cb6187089f"></a>
  **LMX example · `glmc_sphere_point`**

  Record the answer from `glmc_sphere_point` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool math.linear\cglm\glmc_sphere_point(s point)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [sphere.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fsphere.c&lang=en#line-37)

  Source: [sphere.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fsphere.h&lang=en#line-34) · [LMX adapter: math.lm2:22875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22875) · [sphere.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fsphere.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5be135cb6187089f).

  <a id="reading-method-capi_5be135cb6187089f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_sphere_radii`](../../docs/core_catalog/bindings/math.lm2#L27672)

  **Call shape [`glmc_sphere_radii`](../../docs/core_catalog/bindings/math.lm2#L27672):**

  ```lm2
  math.linear\cglm\glmc_sphere_radii(input_s)
  ```

  **C implementation:** [sphere.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fsphere.c&lang=en#line-13)

  Source: [sphere.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fsphere.h&lang=en#line-18) · [LMX adapter: math.lm2:27667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27667) · [sphere.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fsphere.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_77b5287c87616db1).

  <a id="reading-method-capi_77b5287c87616db1"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_sphere_sphere`](../../docs/core_catalog/bindings/math.lm2#L27663)

  **Call shape [`glmc_sphere_sphere`](../../docs/core_catalog/bindings/math.lm2#L27663):**

  ```lm2
  math.linear\cglm\glmc_sphere_sphere(input_s1 input_s2)
  ```

  **C implementation:** [sphere.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fsphere.c&lang=en#line-31)

  Source: [sphere.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fsphere.h&lang=en#line-30) · [LMX adapter: math.lm2:27657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27657) · [sphere.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fsphere.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d83aa1e10050efb5).

  <a id="reading-method-capi_d83aa1e10050efb5"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_sphere_transform`](../../docs/core_catalog/bindings/math.lm2#L22839)

  **Call shape [`glmc_sphere_transform`](../../docs/core_catalog/bindings/math.lm2#L22839):**

  ```lm2
  math.linear\cglm\glmc_sphere_transform(input_s input_m input_dest)
  ```

  **C implementation:** [sphere.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fsphere.c&lang=en#line-19)

  Source: [sphere.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fsphere.h&lang=en#line-22) · [LMX adapter: math.lm2:22831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22831) · [sphere.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fsphere.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9df210a308d27562).

  <a id="reading-method-capi_9df210a308d27562"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_ray_sphere`](../../docs/core_catalog/bindings/math.lm2#L22450)

  **Call shape [`glms_ray_sphere`](../../docs/core_catalog/bindings/math.lm2#L22450):**

  ```lm2
  math.linear\cglm\glms_ray_sphere(input_origin input_dir input_s input_t1 input_t2)
  ```

  **Implementation in header:** [ray.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-62) · [LMX adapter: math.lm2:22434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22434)

  Source: [ray.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-62) · [LMX adapter: math.lm2:22434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22434) · [ray.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-53) · [LMX adapter: math.lm2:22434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22434)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7e2a38b6fdbc0109).

  <a id="reading-method-capi_7e2a38b6fdbc0109"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_sphere_merge`](../../docs/core_catalog/bindings/math.lm2#L28247)

  merges two spheres and creates a new one

  **Call shape [`glms_sphere_merge`](../../docs/core_catalog/bindings/math.lm2#L28247):**

  ```lm2
  math.linear\cglm\glms_sphere_merge(input_s1 input_s2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  two sphere must be in same space, for instance if one in world space then
  the other must be in world space too, not in local space.

  </details>

  **Implementation in header:** [sphere.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-63) · [LMX adapter: math.lm2:28240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28240)

  Source: [sphere.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-51) · [LMX adapter: math.lm2:28240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28240) · [sphere.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-63) · [LMX adapter: math.lm2:28240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28240)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0846154801d91465).

  <a id="reading-method-capi_0846154801d91465"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_sphere_point`](../../docs/core_catalog/bindings/math.lm2#L23280)

  check if sphere intersects with point

  **Call shape [`glms_sphere_point`](../../docs/core_catalog/bindings/math.lm2#L23280):**

  ```lm2
  math.linear\cglm\glms_sphere_point(input_s input_point)
  ```

  **Implementation in header:** [sphere.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-89) · [LMX adapter: math.lm2:23272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23272)

  Source: [sphere.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-81) · [LMX adapter: math.lm2:23272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23272) · [sphere.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-89) · [LMX adapter: math.lm2:23272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23272)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9d21bd586d1c6392).

  <a id="reading-method-capi_9d21bd586d1c6392"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_sphere_radii`](../../docs/core_catalog/bindings/math.lm2#L28269)

  helper for getting sphere radius

  **Result:** returns radii

  **Call shape [`glms_sphere_radii`](../../docs/core_catalog/bindings/math.lm2#L28269):**

  ```lm2
  math.linear\cglm\glms_sphere_radii(input_s)
  ```

  **Implementation in header:** [sphere.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-32) · [LMX adapter: math.lm2:28262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28262)

  Source: [sphere.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-23) · [LMX adapter: math.lm2:28262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28262) · [sphere.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-32) · [LMX adapter: math.lm2:28262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28262)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0145ba8cc1e796ec).

  <a id="reading-method-capi_0145ba8cc1e796ec"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_sphere_sphere`](../../docs/core_catalog/bindings/math.lm2#L28258)

  check if two sphere intersects

  **Call shape [`glms_sphere_sphere`](../../docs/core_catalog/bindings/math.lm2#L28258):**

  ```lm2
  math.linear\cglm\glms_sphere_sphere(input_s1 input_s2)
  ```

  **Implementation in header:** [sphere.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-77) · [LMX adapter: math.lm2:28251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28251)

  Source: [sphere.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-69) · [LMX adapter: math.lm2:28251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28251) · [sphere.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-77) · [LMX adapter: math.lm2:28251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28251)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9ce15f706395ac37).

  <a id="reading-method-capi_9ce15f706395ac37"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_sphere_transform`](../../docs/core_catalog/bindings/math.lm2#L23253)

  apply transform to sphere, it is just wrapper for glm_mat4_mulv3

  **Result:** transformed sphere

  **Call shape [`glms_sphere_transform`](../../docs/core_catalog/bindings/math.lm2#L23253):**

  ```lm2
  math.linear\cglm\glms_sphere_transform(input_s input_m)
  ```

  **Implementation in header:** [sphere.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-45) · [LMX adapter: math.lm2:23244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23244)

  Source: [sphere.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-36) · [LMX adapter: math.lm2:23244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23244) · [sphere.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-45) · [LMX adapter: math.lm2:23244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23244)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3aadf71d48aac879).

  <a id="reading-method-capi_3aadf71d48aac879"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
