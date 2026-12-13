# Bounds, intersections and visibility

Bounds, intersections and visibility — the cglm and libfixmatrix libraries.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\linear`.

Bounding volumes simplify object selection: an AABB specifies axis intervals, a sphere a center and radius, and a frustum the camera's visible region. Choose intersection or full containment according to the task.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lm2) · [Example](../../docs/core_catalog/bindings/help/extras_cglm.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8999) | Vectors, matrices, quaternions and graphics transforms. |
| libfixmatrix | [Help](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lm2) · [Example](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L33097) | Small matrices, vectors and quaternions built on libfixmath Q16.16 values. |

<a id="purpose-bounds"></a>
## Bounds, intersections and visibility


<a id="family-fixed"></a>
### Q16.16 calculations

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `n` | Q16.16 arrays and the number of elements used. |
| `a_stride`, `b_stride` | Distance between elements, measured in `fix16_t` elements. |
| `dest`, `tmp`, `size` | For `fa16_unalias`: destination, temporary buffer and region size in bytes. |

- [`math\linear\fa16_dot`](../../docs/core_catalog/bindings/math.lm2#L33215)

  Calculates the dotproduct of two vectors of size n. If overflow happens, returns fix16_overflow.

  **Call shape [`fa16_dot`](../../docs/core_catalog/bindings/math.lm2#L33215):**

  ```lm2
  math\linear\libfixmatrix\fa16_dot(input_a input_a_stride input_b input_b_stride input_n)
  ```

  **C implementation — source variants:** [fixarray.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=en#line-8) · [fixarray.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=en#line-40)

  Source: [fixarray.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.h&lang=en#line-8) · [LMX adapter: math.lm2:33199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33199) · [fixarray.h:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.h&lang=en#line-10) · [LMX adapter: math.lm2:33199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33199)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_b300240bbb38e718).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Dot product](https://en.wikipedia.org/wiki/Dot_product) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)

- [`math\linear\fa16_norm`](../../docs/core_catalog/bindings/math.lm2#L33231)

  Calculates the norm of a vector of size n.

  **Call shape [`fa16_norm`](../../docs/core_catalog/bindings/math.lm2#L33231):**

  ```lm2
  math\linear\libfixmatrix\fa16_norm(input_a input_a_stride input_n)
  ```

  <a id="worked-capi_c894517d45a4f507"></a>
  **LMX example · `fa16_norm`**

  Collect the inputs of `fa16_norm` in one method description.

  ```lm2
  ReadFa16Norm:
      const: @math\linear\libfixmatrix\fix16_t: a
      uint_fast8_t: a_stride
      uint_fast8_t: n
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

  Source: [fixarray.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=en#line-120) · [fixarray.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.h&lang=en#line-14) · [LMX adapter: math.lm2:33220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33220)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_c894517d45a4f507).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)

- [`math\linear\fa16_unalias`](../../docs/core_catalog/bindings/math.lm2#L33194)

  Unalias function arguments using a temporary storage if necessary (not really related to arrays, but common to fixquat/fixvector/fixmatrix)

  **Call shape [`fa16_unalias`](../../docs/core_catalog/bindings/math.lm2#L33194):**

  ```lm2
  math\linear\libfixmatrix\fa16_unalias(input_dest input_a input_b input_tmp input_size)
  ```

  **C implementation:** [fixarray.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=en#line-199)

  Source: [fixarray.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.h&lang=en#line-17) · [LMX adapter: math.lm2:33180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33180) · [fixarray.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.h&lang=en#line-19) · [LMX adapter: math.lm2:33180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33180)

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

- [`math\linear\aabb2d_aabb`](../../docs/core_catalog/bindings/math.lm2#L25129)

  check if two AABB intersects

  **Call shape [`glm_aabb2d_aabb`](../../docs/core_catalog/bindings/math.lm2#L25129):**

  ```lm2
  math\linear\cglm\aabb2d_aabb(input_aabb input_other)
  ```

  **Implementation in header:** [aabb2d.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-216) · [LMX adapter: math.lm2:25121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25121)

  Source: [aabb2d.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-208) · [LMX adapter: math.lm2:25121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25121) · [aabb2d.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-216) · [LMX adapter: math.lm2:25121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25121)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6ce50acf2815dffb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb2d_center`](../../docs/core_catalog/bindings/math.lm2#L20205)

  computes center point of AABB

  **Call shape [`glm_aabb2d_center`](../../docs/core_catalog/bindings/math.lm2#L20205):**

  ```lm2
  math\linear\cglm\aabb2d_center(input_aabb input_dest)
  ```

  **Implementation in header:** [aabb2d.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-204) · [LMX adapter: math.lm2:20198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20198)

  Source: [aabb2d.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-196) · [LMX adapter: math.lm2:20198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20198) · [aabb2d.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-204) · [LMX adapter: math.lm2:20198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20198)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e64e049e0b8ec2ac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb2d_circle`](../../docs/core_catalog/bindings/math.lm2#L20260)

  check if AABB intersects with a circle

  **Call shape [`glm_aabb2d_circle`](../../docs/core_catalog/bindings/math.lm2#L20260):**

  ```lm2
  math\linear\cglm\aabb2d_circle(input_aabb input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Circle Representation in cglm: [center.x, center.y, radii]

  </details>

  **Implementation in header:** [aabb2d.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-231) · [LMX adapter: math.lm2:20252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20252)

  Source: [aabb2d.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-221) · [LMX adapter: math.lm2:20252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20252) · [aabb2d.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-231) · [LMX adapter: math.lm2:20252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20252)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_34995e756c6c080b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb2d_contains`](../../docs/core_catalog/bindings/math.lm2#L25136)

  check if AABB contains other AABB

  **Call shape [`glm_aabb2d_contains`](../../docs/core_catalog/bindings/math.lm2#L25136):**

  ```lm2
  math\linear\cglm\aabb2d_contains(input_aabb input_other)
  ```

  **Implementation in header:** [aabb2d.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-265) · [LMX adapter: math.lm2:25121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25121)

  Source: [aabb2d.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-257) · [LMX adapter: math.lm2:25121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25121) · [aabb2d.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-265) · [LMX adapter: math.lm2:25121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25121)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6f20727aa6b2a2f8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb2d_copy`](../../docs/core_catalog/bindings/math.lm2#L25111)

  copy all members of [aabb] to [dest]

  **Call shape [`glm_aabb2d_copy`](../../docs/core_catalog/bindings/math.lm2#L25111):**

  ```lm2
  math\linear\cglm\aabb2d_copy(input_aabb input_dest)
  ```

  **Implementation in header:** [aabb2d.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-38) · [LMX adapter: math.lm2:25104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25104)

  Source: [aabb2d.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-30) · [LMX adapter: math.lm2:25104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25104) · [aabb2d.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-38) · [LMX adapter: math.lm2:25104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25104)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0add44387619f4c9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb2d_crop`](../../docs/core_catalog/bindings/math.lm2#L25093)

  crops a bounding aabb with another one.

  **Call shape [`glm_aabb2d_crop`](../../docs/core_catalog/bindings/math.lm2#L25093):**

  ```lm2
  math\linear\cglm\aabb2d_crop(input_aabb input_cropAabb input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this could be useful for getting a baabb which fits with view frustum and
  object bounding aabbes. In this case you crop view frustum aabb with objects
  aabb

  </details>

  **Implementation in header:** [aabb2d.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-108) · [LMX adapter: math.lm2:25084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25084)

  Source: [aabb2d.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-95) · [LMX adapter: math.lm2:25084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25084) · [aabb2d.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-108) · [LMX adapter: math.lm2:25084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25084)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fc7e439f92baee43).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb2d_crop_until`](../../docs/core_catalog/bindings/math.lm2#L25072)

  crops a bounding aabb with another one.

  **Call shape [`glm_aabb2d_crop_until`](../../docs/core_catalog/bindings/math.lm2#L25072):**

  ```lm2
  math\linear\cglm\aabb2d_crop_until(input_aabb input_cropAabb input_clampAabb input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this could be useful for getting a baabb which fits with view frustum and
  object bounding aabbes. In this case you crop view frustum aabb with objects
  aabb

  </details>

  **Implementation in header:** [aabb2d.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-130) · [LMX adapter: math.lm2:25061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25061)

  Source: [aabb2d.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-116) · [LMX adapter: math.lm2:25061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25061) · [aabb2d.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-130) · [LMX adapter: math.lm2:25061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25061)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cff46a17191757e3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb2d_diag`](../../docs/core_catalog/bindings/math.lm2#L25173)

  distance between of min and max

  **Call shape [`glm_aabb2d_diag`](../../docs/core_catalog/bindings/math.lm2#L25173):**

  ```lm2
  math\linear\cglm\aabb2d_diag(input_aabb)
  ```

  **Implementation in header:** [aabb2d.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-169) · [LMX adapter: math.lm2:25167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25167)

  Source: [aabb2d.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-162) · [LMX adapter: math.lm2:25167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25167) · [aabb2d.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-169) · [LMX adapter: math.lm2:25167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25167)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d17d15fc291b7f13).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb2d_invalidate`](../../docs/core_catalog/bindings/math.lm2#L25207)

  invalidate AABB min and max values

  **Call shape [`glm_aabb2d_invalidate`](../../docs/core_catalog/bindings/math.lm2#L25207):**

  ```lm2
  math\linear\cglm\aabb2d_invalidate(input_aabb)
  ```

  **Implementation in header:** [aabb2d.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-145) · [LMX adapter: math.lm2:25202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25202)

  Source: [aabb2d.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-138) · [LMX adapter: math.lm2:25202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25202) · [aabb2d.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-145) · [LMX adapter: math.lm2:25202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25202)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1790d63a15ce56cd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb2d_isvalid`](../../docs/core_catalog/bindings/math.lm2#L25163)

  check if AABB is valid or not

  **Call shape [`glm_aabb2d_isvalid`](../../docs/core_catalog/bindings/math.lm2#L25163):**

  ```lm2
  math\linear\cglm\aabb2d_isvalid(input_aabb)
  ```

  **Implementation in header:** [aabb2d.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-157) · [LMX adapter: math.lm2:25157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25157)

  Source: [aabb2d.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-150) · [LMX adapter: math.lm2:25157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25157) · [aabb2d.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-157) · [LMX adapter: math.lm2:25157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25157)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0059f91b7a1d57b8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb2d_merge`](../../docs/core_catalog/bindings/math.lm2#L25050)

  merges two AABB bounding aabb and creates new one

  **Call shape [`glm_aabb2d_merge`](../../docs/core_catalog/bindings/math.lm2#L25050):**

  ```lm2
  math\linear\cglm\aabb2d_merge(input_aabb1 input_aabb2 input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  two aabb must be in same space, if one of aabb is in different space then
  you should consider to convert it's space by glm_aabb_space

  </details>

  **Implementation in header:** [aabb2d.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-87) · [LMX adapter: math.lm2:25041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25041)

  Source: [aabb2d.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-75) · [LMX adapter: math.lm2:25041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25041) · [aabb2d.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-87) · [LMX adapter: math.lm2:25041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25041)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_366cbd151b20ae34).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb2d_point`](../../docs/core_catalog/bindings/math.lm2#L20236)

  check if point is inside of AABB

  **Call shape [`glm_aabb2d_point`](../../docs/core_catalog/bindings/math.lm2#L20236):**

  ```lm2
  math\linear\cglm\aabb2d_point(input_aabb input_point)
  ```

  **Implementation in header:** [aabb2d.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-252) · [LMX adapter: math.lm2:20228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20228)

  Source: [aabb2d.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-244) · [LMX adapter: math.lm2:20228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20228) · [aabb2d.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-252) · [LMX adapter: math.lm2:20228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20228)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c41524256d026b3c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb2d_radius`](../../docs/core_catalog/bindings/math.lm2#L25179)

  radius of sphere which surrounds AABB

  **Call shape [`glm_aabb2d_radius`](../../docs/core_catalog/bindings/math.lm2#L25179):**

  ```lm2
  math\linear\cglm\aabb2d_radius(input_aabb)
  ```

  **Implementation in header:** [aabb2d.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-192) · [LMX adapter: math.lm2:25167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25167)

  Source: [aabb2d.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-185) · [LMX adapter: math.lm2:25167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25167) · [aabb2d.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-192) · [LMX adapter: math.lm2:25167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25167)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_70c7cdf81efebe28).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb2d_sizev`](../../docs/core_catalog/bindings/math.lm2#L20212)

  size of aabb

  **Call shape [`glm_aabb2d_sizev`](../../docs/core_catalog/bindings/math.lm2#L20212):**

  ```lm2
  math\linear\cglm\aabb2d_sizev(input_aabb input_dest)
  ```

  **Implementation in header:** [aabb2d.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-181) · [LMX adapter: math.lm2:20198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20198)

  Source: [aabb2d.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-173) · [LMX adapter: math.lm2:20198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20198) · [aabb2d.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-181) · [LMX adapter: math.lm2:20198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20198)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4fbb723693997f13).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb2d_transform`](../../docs/core_catalog/bindings/math.lm2#L20186)

  apply transform to Axis-Aligned Bounding aabb

  **Call shape [`glm_aabb2d_transform`](../../docs/core_catalog/bindings/math.lm2#L20186):**

  ```lm2
  math\linear\cglm\aabb2d_transform(input_aabb input_m input_dest)
  ```

  **Implementation in header:** [aabb2d.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-52) · [LMX adapter: math.lm2:20177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20177)

  Source: [aabb2d.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-43) · [LMX adapter: math.lm2:20177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20177) · [aabb2d.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-52) · [LMX adapter: math.lm2:20177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20177)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5dc151aaf118ea24).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb2d_zero`](../../docs/core_catalog/bindings/math.lm2#L25213)

  make [aabb] zero

  **Call shape [`glm_aabb2d_zero`](../../docs/core_catalog/bindings/math.lm2#L25213):**

  ```lm2
  math\linear\cglm\aabb2d_zero(input_aabb)
  ```

  **Implementation in header:** [aabb2d.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-25) · [LMX adapter: math.lm2:25202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25202)

  Source: [aabb2d.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-18) · [LMX adapter: math.lm2:25202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25202) · [aabb2d.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-25) · [LMX adapter: math.lm2:25202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25202)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_04a567549c3a0f39).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb_aabb`](../../docs/core_catalog/bindings/math.lm2#L26379)

  check if two AABB intersects

  **Call shape [`glm_aabb_aabb`](../../docs/core_catalog/bindings/math.lm2#L26379):**

  ```lm2
  math\linear\cglm\aabb_aabb(input_box input_other)
  ```

  **Implementation in header:** [box.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-219) · [LMX adapter: math.lm2:26371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26371)

  Source: [box.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-211) · [LMX adapter: math.lm2:26371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26371) · [box.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-219) · [LMX adapter: math.lm2:26371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26371)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_164da08c98386c28).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb_center`](../../docs/core_catalog/bindings/math.lm2#L21180)

  computes center point of AABB

  **Call shape [`glm_aabb_center`](../../docs/core_catalog/bindings/math.lm2#L21180):**

  ```lm2
  math\linear\cglm\aabb_center(input_box input_dest)
  ```

  **Implementation in header:** [box.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-207) · [LMX adapter: math.lm2:21173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21173)

  Source: [box.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-199) · [LMX adapter: math.lm2:21173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21173) · [box.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-207) · [LMX adapter: math.lm2:21173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21173)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c5e656cb24232502).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb_contains`](../../docs/core_catalog/bindings/math.lm2#L26386)

  check if AABB contains other AABB

  **Call shape [`glm_aabb_contains`](../../docs/core_catalog/bindings/math.lm2#L26386):**

  ```lm2
  math\linear\cglm\aabb_contains(input_box input_other)
  ```

  **Implementation in header:** [box.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-275) · [LMX adapter: math.lm2:26371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26371)

  Source: [box.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-267) · [LMX adapter: math.lm2:26371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26371) · [box.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-275) · [LMX adapter: math.lm2:26371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26371)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cc7b4afeb969b474).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb_crop`](../../docs/core_catalog/bindings/math.lm2#L26360)

  crops a bounding box with another one.

  **Call shape [`glm_aabb_crop`](../../docs/core_catalog/bindings/math.lm2#L26360):**

  ```lm2
  math\linear\cglm\aabb_crop(input_box input_cropBox input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this could be useful for getting a bbox which fits with view frustum and
  object bounding boxes. In this case you crop view frustum box with objects
  box

  </details>

  **Implementation in header:** [box.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-88) · [LMX adapter: math.lm2:26351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26351)

  Source: [box.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-75) · [LMX adapter: math.lm2:26351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26351) · [box.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-88) · [LMX adapter: math.lm2:26351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26351)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d993c328a052268e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb_crop_until`](../../docs/core_catalog/bindings/math.lm2#L26339)

  crops a bounding box with another one.

  **Call shape [`glm_aabb_crop_until`](../../docs/core_catalog/bindings/math.lm2#L26339):**

  ```lm2
  math\linear\cglm\aabb_crop_until(input_box input_cropBox input_clampBox input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this could be useful for getting a bbox which fits with view frustum and
  object bounding boxes. In this case you crop view frustum box with objects
  box

  </details>

  **Implementation in header:** [box.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-112) · [LMX adapter: math.lm2:26328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26328)

  Source: [box.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-98) · [LMX adapter: math.lm2:26328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26328) · [box.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-112) · [LMX adapter: math.lm2:26328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26328)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ce29ef2b6e5b059c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb_invalidate`](../../docs/core_catalog/bindings/math.lm2#L26457)

  invalidate AABB min and max values

  **Call shape [`glm_aabb_invalidate`](../../docs/core_catalog/bindings/math.lm2#L26457):**

  ```lm2
  math\linear\cglm\aabb_invalidate(input_box)
  ```

  **Implementation in header:** [box.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-160) · [LMX adapter: math.lm2:26452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26452)

  Source: [box.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-153) · [LMX adapter: math.lm2:26452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26452) · [box.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-160) · [LMX adapter: math.lm2:26452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26452)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d05e7563fd47c378).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb_isvalid`](../../docs/core_catalog/bindings/math.lm2#L26413)

  check if AABB is valid or not

  **Call shape [`glm_aabb_isvalid`](../../docs/core_catalog/bindings/math.lm2#L26413):**

  ```lm2
  math\linear\cglm\aabb_isvalid(input_box)
  ```

  **Implementation in header:** [box.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-172) · [LMX adapter: math.lm2:26407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26407)

  Source: [box.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-165) · [LMX adapter: math.lm2:26407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26407) · [box.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-172) · [LMX adapter: math.lm2:26407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26407)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6b6ab7c5a02440f9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb_merge`](../../docs/core_catalog/bindings/math.lm2#L26317)

  merges two AABB bounding box and creates new one

  **Call shape [`glm_aabb_merge`](../../docs/core_catalog/bindings/math.lm2#L26317):**

  ```lm2
  math\linear\cglm\aabb_merge(input_box1 input_box2 input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  two box must be in same space, if one of box is in different space then
  you should consider to convert it's space by glm_box_space

  </details>

  **Implementation in header:** [box.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-65) · [LMX adapter: math.lm2:26308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26308)

  Source: [box.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-53) · [LMX adapter: math.lm2:26308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26308) · [box.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-65) · [LMX adapter: math.lm2:26308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26308)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cda4552b32831709).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb_point`](../../docs/core_catalog/bindings/math.lm2#L21198)

  check if point is inside of AABB

  **Call shape [`glm_aabb_point`](../../docs/core_catalog/bindings/math.lm2#L21198):**

  ```lm2
  math\linear\cglm\aabb_point(input_box input_point)
  ```

  **Implementation in header:** [box.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-261) · [LMX adapter: math.lm2:21190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21190)

  Source: [box.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-253) · [LMX adapter: math.lm2:21190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21190) · [box.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-261) · [LMX adapter: math.lm2:21190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21190)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6f755a9cae58c27c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb_print`](../../docs/core_catalog/bindings/math.lm2#L20909)

  **Call shape [`glm_aabb_print`](../../docs/core_catalog/bindings/math.lm2#L20909):**

  ```lm2
  math\linear\cglm\aabb_print(input_bbox input_tag input_ostream)
  ```

  **Implementation in header:** [io.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-390) · [LMX adapter: math.lm2:20901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20901)

  Source: [io.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-390) · [LMX adapter: math.lm2:20901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20901) · [io.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-390) · [LMX adapter: math.lm2:20901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20901)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c724aec6bd95f2d7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb_radius`](../../docs/core_catalog/bindings/math.lm2#L26423)

  radius of sphere which surrounds AABB

  **Call shape [`glm_aabb_radius`](../../docs/core_catalog/bindings/math.lm2#L26423):**

  ```lm2
  math\linear\cglm\aabb_radius(input_box)
  ```

  **Implementation in header:** [box.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-195) · [LMX adapter: math.lm2:26417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26417)

  Source: [box.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-188) · [LMX adapter: math.lm2:26417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26417) · [box.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-195) · [LMX adapter: math.lm2:26417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26417)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f72151c2cab619a4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb_size`](../../docs/core_catalog/bindings/math.lm2#L26429)

  distance between of min and max

  **Call shape [`glm_aabb_size`](../../docs/core_catalog/bindings/math.lm2#L26429):**

  ```lm2
  math\linear\cglm\aabb_size(input_box)
  ```

  <a id="worked-capi_2991a9ea85b46c5e"></a>
  **LMX example · `glm_aabb_size`**

  A box measures 3 by 4 by 12. Find the radius of the sphere through its corners.

  ```lm2
  float: diagonal := math\linear\cglm\aabb_size(box)
  float: radius := diagonal / 2.0
  ```

  The diagonal is 13 and the radius is 6.5.

  **Implementation in header:** [box.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-184) · [LMX adapter: math.lm2:26417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26417)

  Source: [box.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-177) · [LMX adapter: math.lm2:26417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26417) · [box.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-184) · [LMX adapter: math.lm2:26417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26417)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2991a9ea85b46c5e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb_sphere`](../../docs/core_catalog/bindings/math.lm2#L21246)

  check if AABB intersects with sphere

  **Call shape [`glm_aabb_sphere`](../../docs/core_catalog/bindings/math.lm2#L21246):**

  ```lm2
  math\linear\cglm\aabb_sphere(input_box input_s)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  https://github.com/erich666/GraphicsGems/blob/master/gems/BoxSphere.c
  Solid Box - Solid Sphere test.

  Sphere Representation in cglm: [center.x, center.y, center.z, radii]

  </details>

  **Implementation in header:** [box.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-238) · [LMX adapter: math.lm2:21238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21238)

  Source: [box.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-225) · [LMX adapter: math.lm2:21238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21238) · [box.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-238) · [LMX adapter: math.lm2:21238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21238)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_497a394f59373836).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb_transform`](../../docs/core_catalog/bindings/math.lm2#L21161)

  apply transform to Axis-Aligned Bounding Box

  **Call shape [`glm_aabb_transform`](../../docs/core_catalog/bindings/math.lm2#L21161):**

  ```lm2
  math\linear\cglm\aabb_transform(input_box input_m input_dest)
  ```

  **Implementation in header:** [box.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-25) · [LMX adapter: math.lm2:21152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21152)

  Source: [box.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-16) · [LMX adapter: math.lm2:21152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21152) · [box.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-25) · [LMX adapter: math.lm2:21152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21152)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_221f0e7d2821e3ea).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_aabb`](../../docs/core_catalog/bindings/math.lm2#L25147)

  **Call shape [`glmc_aabb2d_aabb`](../../docs/core_catalog/bindings/math.lm2#L25147):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_aabb(input_aabb input_other)
  ```

  **C implementation:** [aabb2d.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-88)

  Source: [aabb2d.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-72) · [LMX adapter: math.lm2:25140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25140) · [aabb2d.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-88)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_69a995d926fbb135).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_center`](../../docs/core_catalog/bindings/math.lm2#L20218)

  **Call shape [`glmc_aabb2d_center`](../../docs/core_catalog/bindings/math.lm2#L20218):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_center(input_aabb input_dest)
  ```

  **C implementation:** [aabb2d.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-82)

  Source: [aabb2d.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-68) · [LMX adapter: math.lm2:20198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20198) · [aabb2d.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-82)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d22106a823580d46).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_circle`](../../docs/core_catalog/bindings/math.lm2#L20271)

  **Call shape [`glmc_aabb2d_circle`](../../docs/core_catalog/bindings/math.lm2#L20271):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_circle(input_aabb input_s)
  ```

  **C implementation:** [aabb2d.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-106)

  Source: [aabb2d.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-84) · [LMX adapter: math.lm2:20264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20264) · [aabb2d.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-106)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e1fced1a645b8278).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_contains`](../../docs/core_catalog/bindings/math.lm2#L25153)

  **Call shape [`glmc_aabb2d_contains`](../../docs/core_catalog/bindings/math.lm2#L25153):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_contains(input_aabb input_other)
  ```

  **C implementation:** [aabb2d.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-100)

  Source: [aabb2d.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-80) · [LMX adapter: math.lm2:25140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25140) · [aabb2d.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-100)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_71c1c5a79016cd4b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_copy`](../../docs/core_catalog/bindings/math.lm2#L25117)

  **Call shape [`glmc_aabb2d_copy`](../../docs/core_catalog/bindings/math.lm2#L25117):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_copy(input_aabb input_dest)
  ```

  **C implementation:** [aabb2d.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-19)

  Source: [aabb2d.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-25) · [LMX adapter: math.lm2:25104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25104) · [aabb2d.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3092f31a0c6382f7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_crop`](../../docs/core_catalog/bindings/math.lm2#L25100)

  **Call shape [`glmc_aabb2d_crop`](../../docs/core_catalog/bindings/math.lm2#L25100):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_crop(input_aabb input_cropAabb input_dest)
  ```

  **C implementation:** [aabb2d.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-37)

  Source: [aabb2d.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-37) · [LMX adapter: math.lm2:25084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25084) · [aabb2d.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0ab4772e9b5274e8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_crop_until`](../../docs/core_catalog/bindings/math.lm2#L25080)

  **Call shape [`glmc_aabb2d_crop_until`](../../docs/core_catalog/bindings/math.lm2#L25080):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_crop_until(input_aabb input_cropAabb input_clampAabb input_dest)
  ```

  **C implementation:** [aabb2d.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-43)

  Source: [aabb2d.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-41) · [LMX adapter: math.lm2:25061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25061) · [aabb2d.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7929d382702227cd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_diag`](../../docs/core_catalog/bindings/math.lm2#L25184)

  **Call shape [`glmc_aabb2d_diag`](../../docs/core_catalog/bindings/math.lm2#L25184):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_diag(input_aabb)
  ```

  **C implementation:** [aabb2d.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-64)

  Source: [aabb2d.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-56) · [LMX adapter: math.lm2:25167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25167) · [aabb2d.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-64)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8910433192d20747).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_invalidate`](../../docs/core_catalog/bindings/math.lm2#L25218)

  **Call shape [`glmc_aabb2d_invalidate`](../../docs/core_catalog/bindings/math.lm2#L25218):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_invalidate(input_aabb)
  ```

  **C implementation:** [aabb2d.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-52)

  Source: [aabb2d.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-48) · [LMX adapter: math.lm2:25202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25202) · [aabb2d.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-52)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c88db1c999ba7b2a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_isvalid`](../../docs/core_catalog/bindings/math.lm2#L25198)

  **Call shape [`glmc_aabb2d_isvalid`](../../docs/core_catalog/bindings/math.lm2#L25198):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_isvalid(input_aabb)
  ```

  **C implementation:** [aabb2d.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-58)

  Source: [aabb2d.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-52) · [LMX adapter: math.lm2:25193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25193) · [aabb2d.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-58)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3037a517dbcfddb1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_merge`](../../docs/core_catalog/bindings/math.lm2#L25057)

  **Call shape [`glmc_aabb2d_merge`](../../docs/core_catalog/bindings/math.lm2#L25057):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_merge(input_aabb1 input_aabb2 input_dest)
  ```

  **C implementation:** [aabb2d.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-31)

  Source: [aabb2d.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-33) · [LMX adapter: math.lm2:25041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25041) · [aabb2d.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_efd88be539aafa85).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_point`](../../docs/core_catalog/bindings/math.lm2#L20247)

  **Call shape [`glmc_aabb2d_point`](../../docs/core_catalog/bindings/math.lm2#L20247):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_point(input_aabb input_point)
  ```

  **C implementation:** [aabb2d.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-94)

  Source: [aabb2d.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-76) · [LMX adapter: math.lm2:20240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20240) · [aabb2d.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-94)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e8cef601fd8cb849).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_radius`](../../docs/core_catalog/bindings/math.lm2#L25189)

  **Call shape [`glmc_aabb2d_radius`](../../docs/core_catalog/bindings/math.lm2#L25189):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_radius(input_aabb)
  ```

  **C implementation:** [aabb2d.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-76)

  Source: [aabb2d.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-64) · [LMX adapter: math.lm2:25167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25167) · [aabb2d.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-76)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f32ee43e2dde2b08).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_sizev`](../../docs/core_catalog/bindings/math.lm2#L20224)

  **Call shape [`glmc_aabb2d_sizev`](../../docs/core_catalog/bindings/math.lm2#L20224):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_sizev(input_aabb input_dest)
  ```

  **C implementation:** [aabb2d.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-70)

  Source: [aabb2d.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-60) · [LMX adapter: math.lm2:20198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20198) · [aabb2d.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-70)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9d7a566c2adcad47).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_transform`](../../docs/core_catalog/bindings/math.lm2#L20193)

  **Call shape [`glmc_aabb2d_transform`](../../docs/core_catalog/bindings/math.lm2#L20193):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_transform(input_aabb input_m input_dest)
  ```

  **C implementation:** [aabb2d.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-25)

  Source: [aabb2d.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-29) · [LMX adapter: math.lm2:20177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20177) · [aabb2d.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_701a98564c199162).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_zero`](../../docs/core_catalog/bindings/math.lm2#L25224)

  DEPRECATED! use _diag

  **Call shape [`glmc_aabb2d_zero`](../../docs/core_catalog/bindings/math.lm2#L25224):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_zero(input_aabb)
  ```

  **C implementation:** [aabb2d.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-13)

  Source: [aabb2d.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-16) · [LMX adapter: math.lm2:25202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25202) · [aabb2d.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faabb2d.h&lang=en#line-21) · [LMX adapter: math.lm2:25202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25202)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8752de98eceda354).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb_aabb`](../../docs/core_catalog/bindings/math.lm2#L26397)

  **Call shape [`glmc_aabb_aabb`](../../docs/core_catalog/bindings/math.lm2#L26397):**

  ```lm2
  math\linear\cglm\glmc_aabb_aabb(input_box input_other)
  ```

  **C implementation:** [box.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-76)

  Source: [box.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=en#line-61) · [LMX adapter: math.lm2:26390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26390) · [box.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-76)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_701275b47c4f527e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb_center`](../../docs/core_catalog/bindings/math.lm2#L21186)

  **Call shape [`glmc_aabb_center`](../../docs/core_catalog/bindings/math.lm2#L21186):**

  ```lm2
  math\linear\cglm\glmc_aabb_center(input_box input_dest)
  ```

  **C implementation:** [box.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-70)

  Source: [box.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=en#line-57) · [LMX adapter: math.lm2:21173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21173) · [box.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-70)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_afd745a2f1ba8ca3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb_contains`](../../docs/core_catalog/bindings/math.lm2#L26403)

  **Call shape [`glmc_aabb_contains`](../../docs/core_catalog/bindings/math.lm2#L26403):**

  ```lm2
  math\linear\cglm\glmc_aabb_contains(input_box input_other)
  ```

  **C implementation:** [box.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-88)

  Source: [box.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=en#line-69) · [LMX adapter: math.lm2:26390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26390) · [box.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-88)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b3739c87a6bf21f0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb_crop`](../../docs/core_catalog/bindings/math.lm2#L26367)

  **Call shape [`glmc_aabb_crop`](../../docs/core_catalog/bindings/math.lm2#L26367):**

  ```lm2
  math\linear\cglm\glmc_aabb_crop(input_box input_cropBox input_dest)
  ```

  **C implementation:** [box.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-25)

  Source: [box.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=en#line-26) · [LMX adapter: math.lm2:26351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26351) · [box.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1bb2dd3cc444f10f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb_crop_until`](../../docs/core_catalog/bindings/math.lm2#L26347)

  **Call shape [`glmc_aabb_crop_until`](../../docs/core_catalog/bindings/math.lm2#L26347):**

  ```lm2
  math\linear\cglm\glmc_aabb_crop_until(input_box input_cropBox input_clampBox input_dest)
  ```

  **C implementation:** [box.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-31)

  Source: [box.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=en#line-30) · [LMX adapter: math.lm2:26328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26328) · [box.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6d1232b70b8d96aa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb_invalidate`](../../docs/core_catalog/bindings/math.lm2#L26462)

  **Call shape [`glmc_aabb_invalidate`](../../docs/core_catalog/bindings/math.lm2#L26462):**

  ```lm2
  math\linear\cglm\glmc_aabb_invalidate(input_box)
  ```

  **C implementation:** [box.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-46)

  Source: [box.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=en#line-41) · [LMX adapter: math.lm2:26452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26452) · [box.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_48a6d45004febaf5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb_isvalid`](../../docs/core_catalog/bindings/math.lm2#L26448)

  **Call shape [`glmc_aabb_isvalid`](../../docs/core_catalog/bindings/math.lm2#L26448):**

  ```lm2
  math\linear\cglm\glmc_aabb_isvalid(input_box)
  ```

  **C implementation:** [box.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-52)

  Source: [box.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=en#line-45) · [LMX adapter: math.lm2:26443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26443) · [box.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-52)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1e6e2f1b49b2ec0f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb_merge`](../../docs/core_catalog/bindings/math.lm2#L26324)

  **Call shape [`glmc_aabb_merge`](../../docs/core_catalog/bindings/math.lm2#L26324):**

  ```lm2
  math\linear\cglm\glmc_aabb_merge(input_box1 input_box2 input_dest)
  ```

  **C implementation:** [box.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-19)

  Source: [box.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=en#line-22) · [LMX adapter: math.lm2:26308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26308) · [box.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8bab67cf938fd728).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb_point`](../../docs/core_catalog/bindings/math.lm2#L21209)

  **Call shape [`glmc_aabb_point`](../../docs/core_catalog/bindings/math.lm2#L21209):**

  ```lm2
  math\linear\cglm\glmc_aabb_point(input_box input_point)
  ```

  **C implementation:** [box.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-82)

  Source: [box.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=en#line-65) · [LMX adapter: math.lm2:21202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21202) · [box.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-82)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_23a3dc4c534e98f5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb_radius`](../../docs/core_catalog/bindings/math.lm2#L26434)

  **Call shape [`glmc_aabb_radius`](../../docs/core_catalog/bindings/math.lm2#L26434):**

  ```lm2
  math\linear\cglm\glmc_aabb_radius(input_box)
  ```

  **C implementation:** [box.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-64)

  Source: [box.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=en#line-53) · [LMX adapter: math.lm2:26417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26417) · [box.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-64)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2a45d861b958b5e5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb_size`](../../docs/core_catalog/bindings/math.lm2#L26439)

  **Call shape [`glmc_aabb_size`](../../docs/core_catalog/bindings/math.lm2#L26439):**

  ```lm2
  math\linear\cglm\glmc_aabb_size(input_box)
  ```

  **C implementation:** [box.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-58)

  Source: [box.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=en#line-49) · [LMX adapter: math.lm2:26417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26417) · [box.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-58)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2e4a6a4288f13c1b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb_sphere`](../../docs/core_catalog/bindings/math.lm2#L21257)

  **Call shape [`glmc_aabb_sphere`](../../docs/core_catalog/bindings/math.lm2#L21257):**

  ```lm2
  math\linear\cglm\glmc_aabb_sphere(input_box input_s)
  ```

  **C implementation:** [box.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-94)

  Source: [box.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=en#line-73) · [LMX adapter: math.lm2:21250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21250) · [box.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-94)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fa45c4ecfd0e6fb9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb_transform`](../../docs/core_catalog/bindings/math.lm2#L21168)

  **Call shape [`glmc_aabb_transform`](../../docs/core_catalog/bindings/math.lm2#L21168):**

  ```lm2
  math\linear\cglm\glmc_aabb_transform(input_box input_m input_dest)
  ```

  **C implementation:** [box.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-13)

  Source: [box.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=en#line-18) · [LMX adapter: math.lm2:21152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21152) · [box.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5dbc9cccb13019cc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb2d_`](../../docs/core_catalog/bindings/math.lm2#L25004)

  apply transform to Axis-Aligned Bounding Box

  **Call shape [`glms_aabb2d_`](../../docs/core_catalog/bindings/math.lm2#L25004):**

  ```lm2
  math\linear\cglm\glms_aabb2d_(input_arg1)
  ```

  <details>
  <summary>Implementation in header — source variants (14)</summary>

  - [aabb2d.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-30) · [LMX adapter: math.lm2:24997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24997)
  - [aabb2d.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-51) · [LMX adapter: math.lm2:24997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24997)
  - [aabb2d.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-75) · [LMX adapter: math.lm2:24997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24997)
  - [aabb2d.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-100) · [LMX adapter: math.lm2:24997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24997)
  - [aabb2d.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-115) · [LMX adapter: math.lm2:24997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24997)
  - [aabb2d.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-127) · [LMX adapter: math.lm2:24997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24997)
  - [aabb2d.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-140) · [LMX adapter: math.lm2:24997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24997)
  - [aabb2d.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-155) · [LMX adapter: math.lm2:24997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24997)
  - [aabb2d.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-170) · [LMX adapter: math.lm2:24997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24997)
  - [aabb2d.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-182) · [LMX adapter: math.lm2:24997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24997)
  - [aabb2d.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-194) · [LMX adapter: math.lm2:24997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24997)
  - [aabb2d.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-214) · [LMX adapter: math.lm2:24997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24997)
  - [aabb2d.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-229) · [LMX adapter: math.lm2:24997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24997)
  - [aabb2d.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-244) · [LMX adapter: math.lm2:24997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24997)

  </details>

  Source: [aabb2d.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-21) · [LMX adapter: math.lm2:24997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24997) · [aabb2d.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-30) · [LMX adapter: math.lm2:24997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24997)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ee2178e4b03b390c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_`](../../docs/core_catalog/bindings/math.lm2#L25012)

  apply transform to Axis-Aligned Bounding Box

  **Call shape [`glms_aabb_`](../../docs/core_catalog/bindings/math.lm2#L25012):**

  ```lm2
  math\linear\cglm\glms_aabb_(input_arg1)
  ```

  <details>
  <summary>Implementation in header — source variants (14)</summary>

  - [box.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-30) · [LMX adapter: math.lm2:24997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24997)
  - [box.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-51) · [LMX adapter: math.lm2:24997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24997)
  - [box.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-75) · [LMX adapter: math.lm2:24997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24997)
  - [box.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-100) · [LMX adapter: math.lm2:24997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24997)
  - [box.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-124) · [LMX adapter: math.lm2:24997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24997)
  - [box.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-140) · [LMX adapter: math.lm2:24997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24997)
  - [box.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-152) · [LMX adapter: math.lm2:24997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24997)
  - [box.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-165) · [LMX adapter: math.lm2:24997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24997)
  - [box.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-176) · [LMX adapter: math.lm2:24997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24997)
  - [box.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-188) · [LMX adapter: math.lm2:24997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24997)
  - [box.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-200) · [LMX adapter: math.lm2:24997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24997)
  - [box.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-220) · [LMX adapter: math.lm2:24997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24997)
  - [box.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-235) · [LMX adapter: math.lm2:24997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24997)
  - [box.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-250) · [LMX adapter: math.lm2:24997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24997)

  </details>

  Source: [box.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-21) · [LMX adapter: math.lm2:24997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24997) · [box.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-30) · [LMX adapter: math.lm2:24997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24997)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c91e74e3cadc005f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_aabb`](../../docs/core_catalog/bindings/math.lm2#L28242)

  **Call shape [`glms_aabb_aabb`](../../docs/core_catalog/bindings/math.lm2#L28242):**

  ```lm2
  math\linear\cglm\glms_aabb_aabb(input_box input_other)
  ```

  **Implementation in header:** [box.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-200) · [LMX adapter: math.lm2:28235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28235)

  Source: [box.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-200) · [LMX adapter: math.lm2:28235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28235) · [box.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-195) · [LMX adapter: math.lm2:28235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28235)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d99fe93337d30443).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_center`](../../docs/core_catalog/bindings/math.lm2#L28327)

  **Call shape [`glms_aabb_center`](../../docs/core_catalog/bindings/math.lm2#L28327):**

  ```lm2
  math\linear\cglm\glms_aabb_center(input_box)
  ```

  **Implementation in header:** [box.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-188) · [LMX adapter: math.lm2:28321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28321)

  Source: [box.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-188) · [LMX adapter: math.lm2:28321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28321) · [box.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-183) · [LMX adapter: math.lm2:28321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28321)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9b3819837b5ed58c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_contains`](../../docs/core_catalog/bindings/math.lm2#L28249)

  **Call shape [`glms_aabb_contains`](../../docs/core_catalog/bindings/math.lm2#L28249):**

  ```lm2
  math\linear\cglm\glms_aabb_contains(input_box input_other)
  ```

  **Implementation in header:** [box.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-250) · [LMX adapter: math.lm2:28235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28235)

  Source: [box.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-250) · [LMX adapter: math.lm2:28235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28235) · [box.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-245) · [LMX adapter: math.lm2:28235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28235)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6989d7677ab5cab0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_crop`](../../docs/core_catalog/bindings/math.lm2#L28231)

  **Call shape [`glms_aabb_crop`](../../docs/core_catalog/bindings/math.lm2#L28231):**

  ```lm2
  math\linear\cglm\glms_aabb_crop(input_box input_cropBox input_dest)
  ```

  **Implementation in header:** [box.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-75) · [LMX adapter: math.lm2:28222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28222)

  Source: [box.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-75) · [LMX adapter: math.lm2:28222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28222) · [box.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-69) · [LMX adapter: math.lm2:28222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28222)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_02c4c4575e82c4b4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_crop_until`](../../docs/core_catalog/bindings/math.lm2#L28218)

  **Call shape [`glms_aabb_crop_until`](../../docs/core_catalog/bindings/math.lm2#L28218):**

  ```lm2
  math\linear\cglm\glms_aabb_crop_until(input_box input_cropBox input_clampBox input_dest)
  ```

  **Implementation in header:** [box.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-100) · [LMX adapter: math.lm2:28207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28207)

  Source: [box.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-100) · [LMX adapter: math.lm2:28207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28207) · [box.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-93) · [LMX adapter: math.lm2:28207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28207)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c97a3fe6c00265b4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_invalidate`](../../docs/core_catalog/bindings/math.lm2#L28336)

  **Call shape [`glms_aabb_invalidate`](../../docs/core_catalog/bindings/math.lm2#L28336):**

  ```lm2
  math\linear\cglm\glms_aabb_invalidate(input_box)
  ```

  **Implementation in header:** [box.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-140) · [LMX adapter: math.lm2:28331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28331)

  Source: [box.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-140) · [LMX adapter: math.lm2:28331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28331) · [box.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-136) · [LMX adapter: math.lm2:28331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28331)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e198c112459b7baf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_isvalid`](../../docs/core_catalog/bindings/math.lm2#L28258)

  **Call shape [`glms_aabb_isvalid`](../../docs/core_catalog/bindings/math.lm2#L28258):**

  ```lm2
  math\linear\cglm\glms_aabb_isvalid(input_box)
  ```

  **Implementation in header:** [box.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-152) · [LMX adapter: math.lm2:28253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28253)

  Source: [box.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-152) · [LMX adapter: math.lm2:28253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28253) · [box.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-148) · [LMX adapter: math.lm2:28253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28253)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2a5c334c8dd33eed).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_merge`](../../docs/core_catalog/bindings/math.lm2#L28203)

  **Call shape [`glms_aabb_merge`](../../docs/core_catalog/bindings/math.lm2#L28203):**

  ```lm2
  math\linear\cglm\glms_aabb_merge(input_box1 input_box2 input_dest)
  ```

  **Implementation in header:** [box.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-51) · [LMX adapter: math.lm2:28195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28195)

  Source: [box.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-51) · [LMX adapter: math.lm2:28195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28195) · [box.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-45) · [LMX adapter: math.lm2:28195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28195)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ad2bcb2ff621b0bf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_point`](../../docs/core_catalog/bindings/math.lm2#L22865)

  **Call shape [`glms_aabb_point`](../../docs/core_catalog/bindings/math.lm2#L22865):**

  ```lm2
  math\linear\cglm\glms_aabb_point(input_box input_point)
  ```

  **Implementation in header:** [box.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-235) · [LMX adapter: math.lm2:22858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22858)

  Source: [box.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-235) · [LMX adapter: math.lm2:22858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22858) · [box.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-230) · [LMX adapter: math.lm2:22858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22858)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b830bd1a1a9433d9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_print`](../../docs/core_catalog/bindings/math.lm2#L22743)

  **Call shape [`glms_aabb_print`](../../docs/core_catalog/bindings/math.lm2#L22743):**

  ```lm2
  math\linear\cglm\glms_aabb_print(input_bbox input_tag input_ostream)
  ```

  **Implementation in header:** [io.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-98) · [LMX adapter: math.lm2:22735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22735)

  Source: [io.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-98) · [LMX adapter: math.lm2:22735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22735) · [io.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-98) · [LMX adapter: math.lm2:22735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22735)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9ee63e0e35bd067f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_radius`](../../docs/core_catalog/bindings/math.lm2#L28268)

  **Call shape [`glms_aabb_radius`](../../docs/core_catalog/bindings/math.lm2#L28268):**

  ```lm2
  math\linear\cglm\glms_aabb_radius(input_box)
  ```

  **Implementation in header:** [box.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-176) · [LMX adapter: math.lm2:28262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28262)

  Source: [box.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-176) · [LMX adapter: math.lm2:28262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28262) · [box.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-172) · [LMX adapter: math.lm2:28262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28262)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_83c7a23529a12a5c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_size`](../../docs/core_catalog/bindings/math.lm2#L28274)

  **Call shape [`glms_aabb_size`](../../docs/core_catalog/bindings/math.lm2#L28274):**

  ```lm2
  math\linear\cglm\glms_aabb_size(input_box)
  ```

  **Implementation in header:** [box.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-165) · [LMX adapter: math.lm2:28262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28262)

  Source: [box.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-165) · [LMX adapter: math.lm2:28262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28262) · [box.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-161) · [LMX adapter: math.lm2:28262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28262)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_68fc20b29964a443).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_sphere`](../../docs/core_catalog/bindings/math.lm2#L22877)

  **Call shape [`glms_aabb_sphere`](../../docs/core_catalog/bindings/math.lm2#L22877):**

  ```lm2
  math\linear\cglm\glms_aabb_sphere(input_box input_s)
  ```

  **Implementation in header:** [box.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-220) · [LMX adapter: math.lm2:22870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22870)

  Source: [box.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-220) · [LMX adapter: math.lm2:22870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22870) · [box.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-215) · [LMX adapter: math.lm2:22870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22870)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_702b0b463b24f238).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_transform`](../../docs/core_catalog/bindings/math.lm2#L22853)

  **Call shape [`glms_aabb_transform`](../../docs/core_catalog/bindings/math.lm2#L22853):**

  ```lm2
  math\linear\cglm\glms_aabb_transform(input_box input_m input_dest)
  ```

  **Implementation in header:** [box.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-30) · [LMX adapter: math.lm2:22842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22842)

  Source: [box.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-30) · [LMX adapter: math.lm2:22842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22842) · [box.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-24) · [LMX adapter: math.lm2:22842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22842)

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

- [`math\linear\ray_at`](../../docs/core_catalog/bindings/math.lm2#L22040)

  point using t by 𝐏(𝑡)=𝐀+𝑡𝐛

  **Call shape [`glm_ray_at`](../../docs/core_catalog/bindings/math.lm2#L22040):**

  ```lm2
  math\linear\cglm\ray_at(input_orig input_dir input_t input_point)
  ```

  **Implementation in header:** [ray.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fray.h&lang=en#line-168) · [LMX adapter: math.lm2:22021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22021)

  Source: [ray.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fray.h&lang=en#line-158) · [LMX adapter: math.lm2:22021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22021) · [ray.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fray.h&lang=en#line-168) · [LMX adapter: math.lm2:22021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22021)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3a438c598ed24fcb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ray_triangle`](../../docs/core_catalog/bindings/math.lm2#L22410)

  Möller–Trumbore ray-triangle intersection algorithm

  **Result:** whether there is intersection

  **Call shape [`glm_ray_triangle`](../../docs/core_catalog/bindings/math.lm2#L22410):**

  ```lm2
  math\linear\cglm\ray_triangle(input_origin input_direction input_v0 input_v1 input_v2 input_d)
  ```

  **Implementation in header:** [ray.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fray.h&lang=en#line-42) · [LMX adapter: math.lm2:22393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22393)

  Source: [ray.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fray.h&lang=en#line-29) · [LMX adapter: math.lm2:22393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22393) · [ray.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fray.h&lang=en#line-42) · [LMX adapter: math.lm2:22393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22393)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d61be7030c99e806).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ray_at`](../../docs/core_catalog/bindings/math.lm2#L22031)

  **Call shape [`glmc_ray_at`](../../docs/core_catalog/bindings/math.lm2#L22031):**

  ```lm2
  math\linear\cglm\glmc_ray_at(input_orig input_dir input_t input_point)
  ```

  **C implementation:** [ray.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fray.c&lang=en#line-27)

  Source: [ray.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fray.h&lang=en#line-35) · [LMX adapter: math.lm2:22021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22021) · [ray.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fray.c&lang=en#line-27)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a9d1be2722ee1fbd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ray_triangle`](../../docs/core_catalog/bindings/math.lm2#L22429)

  **Call shape [`glmc_ray_triangle`](../../docs/core_catalog/bindings/math.lm2#L22429):**

  ```lm2
  math\linear\cglm\glmc_ray_triangle(input_origin input_direction input_v0 input_v1 input_v2 input_d)
  ```

  **C implementation:** [ray.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fray.c&lang=en#line-6)

  Source: [ray.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fray.h&lang=en#line-18) · [LMX adapter: math.lm2:22414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22414) · [ray.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fray.c&lang=en#line-6)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_aa6b57a94c99d110).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ray_`](../../docs/core_catalog/bindings/math.lm2#L25036)

  Möller–Trumbore ray-triangle intersection algorithm

  **Result:** whether there is intersection

  **Call shape [`glms_ray_`](../../docs/core_catalog/bindings/math.lm2#L25036):**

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

  **Implementation in header — source variants:** [ray.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-31) · [LMX adapter: math.lm2:25027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25027) · [ray.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-62) · [LMX adapter: math.lm2:25027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25027) · [ray.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-80) · [LMX adapter: math.lm2:25027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25027)

  Source: [ray.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-18) · [LMX adapter: math.lm2:25027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25027) · [ray.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-31) · [LMX adapter: math.lm2:25027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25027)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a7e6b3d48f352a9b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ray_at`](../../docs/core_catalog/bindings/math.lm2#L23295)

  **Call shape [`glms_ray_at`](../../docs/core_catalog/bindings/math.lm2#L23295):**

  ```lm2
  math\linear\cglm\glms_ray_at(input_orig input_dir input_t)
  ```

  **Implementation in header:** [ray.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-80) · [LMX adapter: math.lm2:23286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23286)

  Source: [ray.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-80) · [LMX adapter: math.lm2:23286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23286) · [ray.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-74) · [LMX adapter: math.lm2:23286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23286)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e360991de0403c9d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ray_triangle`](../../docs/core_catalog/bindings/math.lm2#L23341)

  **Call shape [`glms_ray_triangle`](../../docs/core_catalog/bindings/math.lm2#L23341):**

  ```lm2
  math\linear\cglm\glms_ray_triangle(input_origin input_direction input_v0 input_v1 input_v2 input_d)
  ```

  **Implementation in header:** [ray.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-31) · [LMX adapter: math.lm2:23320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23320)

  Source: [ray.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-31) · [LMX adapter: math.lm2:23320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23320) · [ray.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-26) · [LMX adapter: math.lm2:23320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23320)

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

- [`math\linear\ray_sphere`](../../docs/core_catalog/bindings/math.lm2#L22473)

  ray sphere intersection

  **Result:** whether there is intersection

  **Call shape [`glm_ray_sphere`](../../docs/core_catalog/bindings/math.lm2#L22473):**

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

  **Implementation in header:** [ray.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fray.h&lang=en#line-104) · [LMX adapter: math.lm2:22458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22458)

  Source: [ray.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fray.h&lang=en#line-82) · [LMX adapter: math.lm2:22458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22458) · [ray.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fray.h&lang=en#line-104) · [LMX adapter: math.lm2:22458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22458)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ef4c41f693a242ad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\sphere_merge`](../../docs/core_catalog/bindings/math.lm2#L28798)

  merges two spheres and creates a new one

  **Call shape [`glm_sphere_merge`](../../docs/core_catalog/bindings/math.lm2#L28798):**

  ```lm2
  math\linear\cglm\sphere_merge(input_s1 input_s2 input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  two sphere must be in same space, for instance if one in world space then
  the other must be in world space too, not in local space.

  </details>

  **Implementation in header:** [sphere.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-60) · [LMX adapter: math.lm2:28782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28782)

  Source: [sphere.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-48) · [LMX adapter: math.lm2:28782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28782) · [sphere.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-60) · [LMX adapter: math.lm2:28782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28782)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7fadeea9b2968fd6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\sphere_point`](../../docs/core_catalog/bindings/math.lm2#L23787)

  check if sphere intersects with point

  **Call shape [`glm_sphere_point`](../../docs/core_catalog/bindings/math.lm2#L23787):**

  ```lm2
  math\linear\cglm\sphere_point(input_s input_point)
  ```

  **Implementation in header:** [sphere.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-93) · [LMX adapter: math.lm2:23779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23779)

  Source: [sphere.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-85) · [LMX adapter: math.lm2:23779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23779) · [sphere.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-93) · [LMX adapter: math.lm2:23779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23779)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8ce141ff67e4c26b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\sphere_radii`](../../docs/core_catalog/bindings/math.lm2#L28837)

  helper for getting sphere radius

  **Result:** returns radii

  **Call shape [`glm_sphere_radii`](../../docs/core_catalog/bindings/math.lm2#L28837):**

  ```lm2
  math\linear\cglm\sphere_radii(input_s)
  ```

  **Implementation in header:** [sphere.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-30) · [LMX adapter: math.lm2:28825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28825)

  Source: [sphere.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-21) · [LMX adapter: math.lm2:28825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28825) · [sphere.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-30) · [LMX adapter: math.lm2:28825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28825)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7c20d9e0798da726).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\sphere_sphere`](../../docs/core_catalog/bindings/math.lm2#L28810)

  check if two sphere intersects

  **Call shape [`glm_sphere_sphere`](../../docs/core_catalog/bindings/math.lm2#L28810):**

  ```lm2
  math\linear\cglm\sphere_sphere(input_s1 input_s2)
  ```

  **Implementation in header:** [sphere.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-81) · [LMX adapter: math.lm2:28802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28802)

  Source: [sphere.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-73) · [LMX adapter: math.lm2:28802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28802) · [sphere.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-81) · [LMX adapter: math.lm2:28802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28802)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e2ad1aeca575a8dc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\sphere_transform`](../../docs/core_catalog/bindings/math.lm2#L23763)

  apply transform to sphere, it is just wrapper for glm_mat4_mulv3

  **Call shape [`glm_sphere_transform`](../../docs/core_catalog/bindings/math.lm2#L23763):**

  ```lm2
  math\linear\cglm\sphere_transform(input_s input_m input_dest)
  ```

  **Implementation in header:** [sphere.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-43) · [LMX adapter: math.lm2:23747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23747)

  Source: [sphere.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-34) · [LMX adapter: math.lm2:23747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23747) · [sphere.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-43) · [LMX adapter: math.lm2:23747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23747)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5c7b560c2dc5cc25).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ray_sphere`](../../docs/core_catalog/bindings/math.lm2#L22490)

  **Call shape [`glmc_ray_sphere`](../../docs/core_catalog/bindings/math.lm2#L22490):**

  ```lm2
  math\linear\cglm\glmc_ray_sphere(input_origin input_dir input_s input_t1 input_t2)
  ```

  **C implementation:** [ray.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fray.c&lang=en#line-17)

  Source: [ray.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fray.h&lang=en#line-27) · [LMX adapter: math.lm2:22477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22477) · [ray.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fray.c&lang=en#line-17)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_28493b2c09dad03b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_sphere_merge`](../../docs/core_catalog/bindings/math.lm2#L28790)

  **Call shape [`glmc_sphere_merge`](../../docs/core_catalog/bindings/math.lm2#L28790):**

  ```lm2
  math\linear\cglm\glmc_sphere_merge(input_s1 input_s2 input_dest)
  ```

  **C implementation:** [sphere.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fsphere.c&lang=en#line-25)

  Source: [sphere.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fsphere.h&lang=en#line-26) · [LMX adapter: math.lm2:28782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28782) · [sphere.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fsphere.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b76fd02cf9369839).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_sphere_point`](../../docs/core_catalog/bindings/math.lm2#L23798)

  **Call shape [`glmc_sphere_point`](../../docs/core_catalog/bindings/math.lm2#L23798):**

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

  Source: [sphere.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fsphere.h&lang=en#line-34) · [LMX adapter: math.lm2:23791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23791) · [sphere.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fsphere.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5be135cb6187089f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_sphere_radii`](../../docs/core_catalog/bindings/math.lm2#L28830)

  **Call shape [`glmc_sphere_radii`](../../docs/core_catalog/bindings/math.lm2#L28830):**

  ```lm2
  math\linear\cglm\glmc_sphere_radii(input_s)
  ```

  **C implementation:** [sphere.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fsphere.c&lang=en#line-13)

  Source: [sphere.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fsphere.h&lang=en#line-18) · [LMX adapter: math.lm2:28825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28825) · [sphere.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fsphere.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_77b5287c87616db1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_sphere_sphere`](../../docs/core_catalog/bindings/math.lm2#L28821)

  **Call shape [`glmc_sphere_sphere`](../../docs/core_catalog/bindings/math.lm2#L28821):**

  ```lm2
  math\linear\cglm\glmc_sphere_sphere(input_s1 input_s2)
  ```

  **C implementation:** [sphere.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fsphere.c&lang=en#line-31)

  Source: [sphere.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fsphere.h&lang=en#line-30) · [LMX adapter: math.lm2:28814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28814) · [sphere.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fsphere.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d83aa1e10050efb5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_sphere_transform`](../../docs/core_catalog/bindings/math.lm2#L23755)

  **Call shape [`glmc_sphere_transform`](../../docs/core_catalog/bindings/math.lm2#L23755):**

  ```lm2
  math\linear\cglm\glmc_sphere_transform(input_s input_m input_dest)
  ```

  **C implementation:** [sphere.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fsphere.c&lang=en#line-19)

  Source: [sphere.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fsphere.h&lang=en#line-22) · [LMX adapter: math.lm2:23747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23747) · [sphere.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fsphere.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9df210a308d27562).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ray_sphere`](../../docs/core_catalog/bindings/math.lm2#L23364)

  **Call shape [`glms_ray_sphere`](../../docs/core_catalog/bindings/math.lm2#L23364):**

  ```lm2
  math\linear\cglm\glms_ray_sphere(input_origin input_dir input_s input_t1 input_t2)
  ```

  **Implementation in header:** [ray.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-62) · [LMX adapter: math.lm2:23346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23346)

  Source: [ray.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-62) · [LMX adapter: math.lm2:23346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23346) · [ray.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-53) · [LMX adapter: math.lm2:23346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23346)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7e2a38b6fdbc0109).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_sphere_merge`](../../docs/core_catalog/bindings/math.lm2#L29427)

  merges two spheres and creates a new one

  **Call shape [`glms_sphere_merge`](../../docs/core_catalog/bindings/math.lm2#L29427):**

  ```lm2
  math\linear\cglm\glms_sphere_merge(input_s1 input_s2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  two sphere must be in same space, for instance if one in world space then
  the other must be in world space too, not in local space.

  </details>

  **Implementation in header:** [sphere.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-63) · [LMX adapter: math.lm2:29419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29419)

  Source: [sphere.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-51) · [LMX adapter: math.lm2:29419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29419) · [sphere.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-63) · [LMX adapter: math.lm2:29419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29419)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0846154801d91465).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_sphere_point`](../../docs/core_catalog/bindings/math.lm2#L24201)

  check if sphere intersects with point

  **Call shape [`glms_sphere_point`](../../docs/core_catalog/bindings/math.lm2#L24201):**

  ```lm2
  math\linear\cglm\glms_sphere_point(input_s input_point)
  ```

  **Implementation in header:** [sphere.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-89) · [LMX adapter: math.lm2:24193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24193)

  Source: [sphere.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-81) · [LMX adapter: math.lm2:24193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24193) · [sphere.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-89) · [LMX adapter: math.lm2:24193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24193)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9d21bd586d1c6392).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_sphere_radii`](../../docs/core_catalog/bindings/math.lm2#L29450)

  helper for getting sphere radius

  **Result:** returns radii

  **Call shape [`glms_sphere_radii`](../../docs/core_catalog/bindings/math.lm2#L29450):**

  ```lm2
  math\linear\cglm\glms_sphere_radii(input_s)
  ```

  **Implementation in header:** [sphere.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-32) · [LMX adapter: math.lm2:29443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29443)

  Source: [sphere.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-23) · [LMX adapter: math.lm2:29443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29443) · [sphere.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-32) · [LMX adapter: math.lm2:29443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29443)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0145ba8cc1e796ec).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_sphere_sphere`](../../docs/core_catalog/bindings/math.lm2#L29439)

  check if two sphere intersects

  **Call shape [`glms_sphere_sphere`](../../docs/core_catalog/bindings/math.lm2#L29439):**

  ```lm2
  math\linear\cglm\glms_sphere_sphere(input_s1 input_s2)
  ```

  **Implementation in header:** [sphere.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-77) · [LMX adapter: math.lm2:29431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29431)

  Source: [sphere.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-69) · [LMX adapter: math.lm2:29431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29431) · [sphere.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-77) · [LMX adapter: math.lm2:29431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29431)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9ce15f706395ac37).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_sphere_transform`](../../docs/core_catalog/bindings/math.lm2#L24174)

  apply transform to sphere, it is just wrapper for glm_mat4_mulv3

  **Result:** transformed sphere

  **Call shape [`glms_sphere_transform`](../../docs/core_catalog/bindings/math.lm2#L24174):**

  ```lm2
  math\linear\cglm\glms_sphere_transform(input_s input_m)
  ```

  **Implementation in header:** [sphere.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-45) · [LMX adapter: math.lm2:24165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24165)

  Source: [sphere.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-36) · [LMX adapter: math.lm2:24165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24165) · [sphere.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-45) · [LMX adapter: math.lm2:24165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-24165)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3aadf71d48aac879).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
