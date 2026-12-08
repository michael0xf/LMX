# Bounds, intersections and visibility

Bounds, intersections and visibility — the cglm and libfixmatrix libraries.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\linear`.

Bounding volumes simplify object selection: an AABB specifies axis intervals, a sphere a center and radius, and a frustum the camera's visible region. Choose intersection or full containment according to the task.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lm2) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8980) | Vectors, matrices, quaternions and graphics transforms. |
| libfixmatrix | [Help](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lm2) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L33366) | Small matrices, vectors and quaternions built on libfixmath Q16.16 values. |

<a id="purpose-bounds"></a>
## Bounds, intersections and visibility


<a id="family-fixed"></a>
### Q16.16 calculations

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `n` | Q16.16 arrays and the number of elements used. |
| `a_stride`, `b_stride` | Distance between elements, measured in `fix16_t` elements. |
| `dest`, `tmp`, `size` | For `fa16_unalias`: destination, temporary buffer and region size in bytes. |

- [`math\linear\fa16_dot`](../../docs/core_catalog/bindings/math.lm2#L33532)

  Calculates the dotproduct of two vectors of size n. If overflow happens, returns fix16_overflow.

  **Call shape [`fa16_dot`](../../docs/core_catalog/bindings/math.lm2#L33532):**

  ```lm2
  math\linear\libfixmatrix\fa16_dot(input_a input_a_stride input_b input_b_stride input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [fixarray.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=en#line-8) · [fixarray.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=en#line-40)

  Source: [fixarray.h:8](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixarray.h#L8) · [fixarray.h:10](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixarray.h#L10)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_b300240bbb38e718).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Dot product](https://en.wikipedia.org/wiki/Dot_product) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)

- [`math\linear\fa16_norm`](../../docs/core_catalog/bindings/math.lm2#L33547)

  Calculates the norm of a vector of size n.

  **Call shape [`fa16_norm`](../../docs/core_catalog/bindings/math.lm2#L33547):**

  ```lm2
  math\linear\libfixmatrix\fa16_norm(input_a input_a_stride input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [fixarray.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=en#line-121) · [fixarray.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=en#line-161)

  Source: [fixarray.c:120](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixarray.c#L120) · [fixarray.h:14](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixarray.h#L14)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_c894517d45a4f507).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)

- [`math\linear\fa16_unalias`](../../docs/core_catalog/bindings/math.lm2#L33513)

  Unalias function arguments using a temporary storage if necessary (not really related to arrays, but common to fixquat/fixvector/fixmatrix)

  **Call shape [`fa16_unalias`](../../docs/core_catalog/bindings/math.lm2#L33513):**

  ```lm2
  math\linear\libfixmatrix\fa16_unalias(input_dest input_a input_b input_tmp input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fixarray.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=en#line-199)

  Source: [fixarray.h:17](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixarray.h#L17) · [fixarray.h:19](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixarray.h#L19)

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

- [`math\linear\aabb2d_aabb`](../../docs/core_catalog/bindings/math.lm2#L25254)

  check if two AABB intersects

  **Call shape [`glm_aabb2d_aabb`](../../docs/core_catalog/bindings/math.lm2#L25254):**

  ```lm2
  math\linear\cglm\aabb2d_aabb(input_aabb input_other)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [aabb2d.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-216)

  Source: [aabb2d.h:208](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/aabb2d.h#L208) · [aabb2d.h:216](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/aabb2d.h#L216)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6ce50acf2815dffb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb2d_center`](../../docs/core_catalog/bindings/math.lm2#L20325)

  computes center point of AABB

  **Call shape [`glm_aabb2d_center`](../../docs/core_catalog/bindings/math.lm2#L20325):**

  ```lm2
  math\linear\cglm\aabb2d_center(input_aabb input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [aabb2d.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-204)

  Source: [aabb2d.h:196](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/aabb2d.h#L196) · [aabb2d.h:204](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/aabb2d.h#L204)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e64e049e0b8ec2ac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb2d_circle`](../../docs/core_catalog/bindings/math.lm2#L20380)

  check if AABB intersects with a circle

  **Call shape [`glm_aabb2d_circle`](../../docs/core_catalog/bindings/math.lm2#L20380):**

  ```lm2
  math\linear\cglm\aabb2d_circle(input_aabb input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [aabb2d.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-231)

  Source: [aabb2d.h:221](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/aabb2d.h#L221) · [aabb2d.h:231](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/aabb2d.h#L231)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_34995e756c6c080b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb2d_contains`](../../docs/core_catalog/bindings/math.lm2#L25261)

  check if AABB contains other AABB

  **Call shape [`glm_aabb2d_contains`](../../docs/core_catalog/bindings/math.lm2#L25261):**

  ```lm2
  math\linear\cglm\aabb2d_contains(input_aabb input_other)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [aabb2d.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-265)

  Source: [aabb2d.h:257](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/aabb2d.h#L257) · [aabb2d.h:265](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/aabb2d.h#L265)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6f20727aa6b2a2f8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb2d_copy`](../../docs/core_catalog/bindings/math.lm2#L25236)

  copy all members of [aabb] to [dest]

  **Call shape [`glm_aabb2d_copy`](../../docs/core_catalog/bindings/math.lm2#L25236):**

  ```lm2
  math\linear\cglm\aabb2d_copy(input_aabb input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [aabb2d.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-38)

  Source: [aabb2d.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/aabb2d.h#L30) · [aabb2d.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/aabb2d.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0add44387619f4c9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb2d_crop`](../../docs/core_catalog/bindings/math.lm2#L25218)

  crops a bounding aabb with another one.

  **Call shape [`glm_aabb2d_crop`](../../docs/core_catalog/bindings/math.lm2#L25218):**

  ```lm2
  math\linear\cglm\aabb2d_crop(input_aabb input_cropAabb input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [aabb2d.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-108)

  Source: [aabb2d.h:95](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/aabb2d.h#L95) · [aabb2d.h:108](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/aabb2d.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fc7e439f92baee43).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb2d_crop_until`](../../docs/core_catalog/bindings/math.lm2#L25197)

  crops a bounding aabb with another one.

  **Call shape [`glm_aabb2d_crop_until`](../../docs/core_catalog/bindings/math.lm2#L25197):**

  ```lm2
  math\linear\cglm\aabb2d_crop_until(input_aabb input_cropAabb input_clampAabb input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [aabb2d.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-130)

  Source: [aabb2d.h:116](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/aabb2d.h#L116) · [aabb2d.h:130](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/aabb2d.h#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cff46a17191757e3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb2d_diag`](../../docs/core_catalog/bindings/math.lm2#L25298)

  distance between of min and max

  **Call shape [`glm_aabb2d_diag`](../../docs/core_catalog/bindings/math.lm2#L25298):**

  ```lm2
  math\linear\cglm\aabb2d_diag(input_aabb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [aabb2d.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-169)

  Source: [aabb2d.h:162](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/aabb2d.h#L162) · [aabb2d.h:169](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/aabb2d.h#L169)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d17d15fc291b7f13).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb2d_invalidate`](../../docs/core_catalog/bindings/math.lm2#L25332)

  invalidate AABB min and max values

  **Call shape [`glm_aabb2d_invalidate`](../../docs/core_catalog/bindings/math.lm2#L25332):**

  ```lm2
  math\linear\cglm\aabb2d_invalidate(input_aabb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [aabb2d.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-145)

  Source: [aabb2d.h:138](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/aabb2d.h#L138) · [aabb2d.h:145](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/aabb2d.h#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1790d63a15ce56cd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb2d_isvalid`](../../docs/core_catalog/bindings/math.lm2#L25288)

  check if AABB is valid or not

  **Call shape [`glm_aabb2d_isvalid`](../../docs/core_catalog/bindings/math.lm2#L25288):**

  ```lm2
  math\linear\cglm\aabb2d_isvalid(input_aabb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [aabb2d.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-157)

  Source: [aabb2d.h:150](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/aabb2d.h#L150) · [aabb2d.h:157](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/aabb2d.h#L157)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0059f91b7a1d57b8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb2d_merge`](../../docs/core_catalog/bindings/math.lm2#L25175)

  merges two AABB bounding aabb and creates new one

  **Call shape [`glm_aabb2d_merge`](../../docs/core_catalog/bindings/math.lm2#L25175):**

  ```lm2
  math\linear\cglm\aabb2d_merge(input_aabb1 input_aabb2 input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [aabb2d.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-87)

  Source: [aabb2d.h:75](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/aabb2d.h#L75) · [aabb2d.h:87](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/aabb2d.h#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_366cbd151b20ae34).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb2d_point`](../../docs/core_catalog/bindings/math.lm2#L20356)

  check if point is inside of AABB

  **Call shape [`glm_aabb2d_point`](../../docs/core_catalog/bindings/math.lm2#L20356):**

  ```lm2
  math\linear\cglm\aabb2d_point(input_aabb input_point)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [aabb2d.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-252)

  Source: [aabb2d.h:244](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/aabb2d.h#L244) · [aabb2d.h:252](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/aabb2d.h#L252)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c41524256d026b3c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb2d_radius`](../../docs/core_catalog/bindings/math.lm2#L25304)

  radius of sphere which surrounds AABB

  **Call shape [`glm_aabb2d_radius`](../../docs/core_catalog/bindings/math.lm2#L25304):**

  ```lm2
  math\linear\cglm\aabb2d_radius(input_aabb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [aabb2d.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-192)

  Source: [aabb2d.h:185](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/aabb2d.h#L185) · [aabb2d.h:192](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/aabb2d.h#L192)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_70c7cdf81efebe28).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb2d_sizev`](../../docs/core_catalog/bindings/math.lm2#L20332)

  size of aabb

  **Call shape [`glm_aabb2d_sizev`](../../docs/core_catalog/bindings/math.lm2#L20332):**

  ```lm2
  math\linear\cglm\aabb2d_sizev(input_aabb input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [aabb2d.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-181)

  Source: [aabb2d.h:173](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/aabb2d.h#L173) · [aabb2d.h:181](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/aabb2d.h#L181)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4fbb723693997f13).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb2d_transform`](../../docs/core_catalog/bindings/math.lm2#L20306)

  apply transform to Axis-Aligned Bounding aabb

  **Call shape [`glm_aabb2d_transform`](../../docs/core_catalog/bindings/math.lm2#L20306):**

  ```lm2
  math\linear\cglm\aabb2d_transform(input_aabb input_m input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [aabb2d.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-52)

  Source: [aabb2d.h:43](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/aabb2d.h#L43) · [aabb2d.h:52](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/aabb2d.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5dc151aaf118ea24).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb2d_zero`](../../docs/core_catalog/bindings/math.lm2#L25338)

  make [aabb] zero

  **Call shape [`glm_aabb2d_zero`](../../docs/core_catalog/bindings/math.lm2#L25338):**

  ```lm2
  math\linear\cglm\aabb2d_zero(input_aabb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [aabb2d.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faabb2d.h&lang=en#line-25)

  Source: [aabb2d.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/aabb2d.h#L18) · [aabb2d.h:25](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/aabb2d.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_04a567549c3a0f39).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb_aabb`](../../docs/core_catalog/bindings/math.lm2#L26534)

  check if two AABB intersects

  **Call shape [`glm_aabb_aabb`](../../docs/core_catalog/bindings/math.lm2#L26534):**

  ```lm2
  math\linear\cglm\aabb_aabb(input_box input_other)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [box.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-219)

  Source: [box.h:211](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/box.h#L211) · [box.h:219](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/box.h#L219)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_164da08c98386c28).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb_center`](../../docs/core_catalog/bindings/math.lm2#L21298)

  computes center point of AABB

  **Call shape [`glm_aabb_center`](../../docs/core_catalog/bindings/math.lm2#L21298):**

  ```lm2
  math\linear\cglm\aabb_center(input_box input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [box.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-207)

  Source: [box.h:199](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/box.h#L199) · [box.h:207](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/box.h#L207)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c5e656cb24232502).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb_contains`](../../docs/core_catalog/bindings/math.lm2#L26541)

  check if AABB contains other AABB

  **Call shape [`glm_aabb_contains`](../../docs/core_catalog/bindings/math.lm2#L26541):**

  ```lm2
  math\linear\cglm\aabb_contains(input_box input_other)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [box.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-275)

  Source: [box.h:267](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/box.h#L267) · [box.h:275](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/box.h#L275)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cc7b4afeb969b474).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb_crop`](../../docs/core_catalog/bindings/math.lm2#L26515)

  crops a bounding box with another one.

  **Call shape [`glm_aabb_crop`](../../docs/core_catalog/bindings/math.lm2#L26515):**

  ```lm2
  math\linear\cglm\aabb_crop(input_box input_cropBox input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [box.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-88)

  Source: [box.h:75](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/box.h#L75) · [box.h:88](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/box.h#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d993c328a052268e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb_crop_until`](../../docs/core_catalog/bindings/math.lm2#L26494)

  crops a bounding box with another one.

  **Call shape [`glm_aabb_crop_until`](../../docs/core_catalog/bindings/math.lm2#L26494):**

  ```lm2
  math\linear\cglm\aabb_crop_until(input_box input_cropBox input_clampBox input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [box.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-112)

  Source: [box.h:98](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/box.h#L98) · [box.h:112](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/box.h#L112)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ce29ef2b6e5b059c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb_invalidate`](../../docs/core_catalog/bindings/math.lm2#L26612)

  invalidate AABB min and max values

  **Call shape [`glm_aabb_invalidate`](../../docs/core_catalog/bindings/math.lm2#L26612):**

  ```lm2
  math\linear\cglm\aabb_invalidate(input_box)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [box.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-160)

  Source: [box.h:153](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/box.h#L153) · [box.h:160](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/box.h#L160)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d05e7563fd47c378).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb_isvalid`](../../docs/core_catalog/bindings/math.lm2#L26568)

  check if AABB is valid or not

  **Call shape [`glm_aabb_isvalid`](../../docs/core_catalog/bindings/math.lm2#L26568):**

  ```lm2
  math\linear\cglm\aabb_isvalid(input_box)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [box.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-172)

  Source: [box.h:165](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/box.h#L165) · [box.h:172](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/box.h#L172)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6b6ab7c5a02440f9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb_merge`](../../docs/core_catalog/bindings/math.lm2#L26472)

  merges two AABB bounding box and creates new one

  **Call shape [`glm_aabb_merge`](../../docs/core_catalog/bindings/math.lm2#L26472):**

  ```lm2
  math\linear\cglm\aabb_merge(input_box1 input_box2 input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [box.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-65)

  Source: [box.h:53](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/box.h#L53) · [box.h:65](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/box.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cda4552b32831709).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb_point`](../../docs/core_catalog/bindings/math.lm2#L21316)

  check if point is inside of AABB

  **Call shape [`glm_aabb_point`](../../docs/core_catalog/bindings/math.lm2#L21316):**

  ```lm2
  math\linear\cglm\aabb_point(input_box input_point)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [box.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-261)

  Source: [box.h:253](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/box.h#L253) · [box.h:261](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/box.h#L261)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6f755a9cae58c27c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb_print`](../../docs/core_catalog/bindings/math.lm2#L21027)

  **Call shape [`glm_aabb_print`](../../docs/core_catalog/bindings/math.lm2#L21027):**

  ```lm2
  math\linear\cglm\aabb_print(input_bbox input_tag input_ostream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [io.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-390)

  Source: [io.h:390](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/io.h#L390) · [io.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/io.h#L390)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c724aec6bd95f2d7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb_radius`](../../docs/core_catalog/bindings/math.lm2#L26578)

  radius of sphere which surrounds AABB

  **Call shape [`glm_aabb_radius`](../../docs/core_catalog/bindings/math.lm2#L26578):**

  ```lm2
  math\linear\cglm\aabb_radius(input_box)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [box.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-195)

  Source: [box.h:188](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/box.h#L188) · [box.h:195](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/box.h#L195)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f72151c2cab619a4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb_size`](../../docs/core_catalog/bindings/math.lm2#L26584)

  distance between of min and max

  **Call shape [`glm_aabb_size`](../../docs/core_catalog/bindings/math.lm2#L26584):**

  ```lm2
  math\linear\cglm\aabb_size(input_box)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [box.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-184)

  Source: [box.h:177](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/box.h#L177) · [box.h:184](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/box.h#L184)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2991a9ea85b46c5e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb_sphere`](../../docs/core_catalog/bindings/math.lm2#L21364)

  check if AABB intersects with sphere

  **Call shape [`glm_aabb_sphere`](../../docs/core_catalog/bindings/math.lm2#L21364):**

  ```lm2
  math\linear\cglm\aabb_sphere(input_box input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [box.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-238)

  Source: [box.h:225](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/box.h#L225) · [box.h:238](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/box.h#L238)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_497a394f59373836).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\aabb_transform`](../../docs/core_catalog/bindings/math.lm2#L21279)

  apply transform to Axis-Aligned Bounding Box

  **Call shape [`glm_aabb_transform`](../../docs/core_catalog/bindings/math.lm2#L21279):**

  ```lm2
  math\linear\cglm\aabb_transform(input_box input_m input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [box.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-25)

  Source: [box.h:16](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/box.h#L16) · [box.h:25](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/box.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_221f0e7d2821e3ea).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_aabb`](../../docs/core_catalog/bindings/math.lm2#L25272)

  **Call shape [`glmc_aabb2d_aabb`](../../docs/core_catalog/bindings/math.lm2#L25272):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_aabb(input_aabb input_other)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [aabb2d.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-88)

  Source: [aabb2d.h:72](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/aabb2d.h#L72) · [aabb2d.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/aabb2d.c#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_69a995d926fbb135).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_center`](../../docs/core_catalog/bindings/math.lm2#L20338)

  **Call shape [`glmc_aabb2d_center`](../../docs/core_catalog/bindings/math.lm2#L20338):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_center(input_aabb input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [aabb2d.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-82)

  Source: [aabb2d.h:68](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/aabb2d.h#L68) · [aabb2d.c:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/aabb2d.c#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d22106a823580d46).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_circle`](../../docs/core_catalog/bindings/math.lm2#L20391)

  **Call shape [`glmc_aabb2d_circle`](../../docs/core_catalog/bindings/math.lm2#L20391):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_circle(input_aabb input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [aabb2d.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-106)

  Source: [aabb2d.h:84](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/aabb2d.h#L84) · [aabb2d.c:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/aabb2d.c#L106)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e1fced1a645b8278).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_contains`](../../docs/core_catalog/bindings/math.lm2#L25278)

  **Call shape [`glmc_aabb2d_contains`](../../docs/core_catalog/bindings/math.lm2#L25278):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_contains(input_aabb input_other)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [aabb2d.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-100)

  Source: [aabb2d.h:80](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/aabb2d.h#L80) · [aabb2d.c:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/aabb2d.c#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_71c1c5a79016cd4b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_copy`](../../docs/core_catalog/bindings/math.lm2#L25242)

  **Call shape [`glmc_aabb2d_copy`](../../docs/core_catalog/bindings/math.lm2#L25242):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_copy(input_aabb input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [aabb2d.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-19)

  Source: [aabb2d.h:25](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/aabb2d.h#L25) · [aabb2d.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/aabb2d.c#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3092f31a0c6382f7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_crop`](../../docs/core_catalog/bindings/math.lm2#L25225)

  **Call shape [`glmc_aabb2d_crop`](../../docs/core_catalog/bindings/math.lm2#L25225):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_crop(input_aabb input_cropAabb input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [aabb2d.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-37)

  Source: [aabb2d.h:37](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/aabb2d.h#L37) · [aabb2d.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/aabb2d.c#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0ab4772e9b5274e8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_crop_until`](../../docs/core_catalog/bindings/math.lm2#L25205)

  **Call shape [`glmc_aabb2d_crop_until`](../../docs/core_catalog/bindings/math.lm2#L25205):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_crop_until(input_aabb input_cropAabb input_clampAabb input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [aabb2d.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-43)

  Source: [aabb2d.h:41](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/aabb2d.h#L41) · [aabb2d.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/aabb2d.c#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7929d382702227cd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_diag`](../../docs/core_catalog/bindings/math.lm2#L25309)

  **Call shape [`glmc_aabb2d_diag`](../../docs/core_catalog/bindings/math.lm2#L25309):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_diag(input_aabb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [aabb2d.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-64)

  Source: [aabb2d.h:56](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/aabb2d.h#L56) · [aabb2d.c:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/aabb2d.c#L64)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8910433192d20747).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_invalidate`](../../docs/core_catalog/bindings/math.lm2#L25343)

  **Call shape [`glmc_aabb2d_invalidate`](../../docs/core_catalog/bindings/math.lm2#L25343):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_invalidate(input_aabb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [aabb2d.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-52)

  Source: [aabb2d.h:48](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/aabb2d.h#L48) · [aabb2d.c:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/aabb2d.c#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c88db1c999ba7b2a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_isvalid`](../../docs/core_catalog/bindings/math.lm2#L25323)

  **Call shape [`glmc_aabb2d_isvalid`](../../docs/core_catalog/bindings/math.lm2#L25323):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_isvalid(input_aabb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [aabb2d.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-58)

  Source: [aabb2d.h:52](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/aabb2d.h#L52) · [aabb2d.c:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/aabb2d.c#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3037a517dbcfddb1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_merge`](../../docs/core_catalog/bindings/math.lm2#L25182)

  **Call shape [`glmc_aabb2d_merge`](../../docs/core_catalog/bindings/math.lm2#L25182):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_merge(input_aabb1 input_aabb2 input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [aabb2d.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-31)

  Source: [aabb2d.h:33](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/aabb2d.h#L33) · [aabb2d.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/aabb2d.c#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_efd88be539aafa85).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_point`](../../docs/core_catalog/bindings/math.lm2#L20367)

  **Call shape [`glmc_aabb2d_point`](../../docs/core_catalog/bindings/math.lm2#L20367):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_point(input_aabb input_point)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [aabb2d.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-94)

  Source: [aabb2d.h:76](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/aabb2d.h#L76) · [aabb2d.c:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/aabb2d.c#L94)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e8cef601fd8cb849).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_radius`](../../docs/core_catalog/bindings/math.lm2#L25314)

  **Call shape [`glmc_aabb2d_radius`](../../docs/core_catalog/bindings/math.lm2#L25314):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_radius(input_aabb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [aabb2d.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-76)

  Source: [aabb2d.h:64](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/aabb2d.h#L64) · [aabb2d.c:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/aabb2d.c#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f32ee43e2dde2b08).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_sizev`](../../docs/core_catalog/bindings/math.lm2#L20344)

  **Call shape [`glmc_aabb2d_sizev`](../../docs/core_catalog/bindings/math.lm2#L20344):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_sizev(input_aabb input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [aabb2d.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-70)

  Source: [aabb2d.h:60](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/aabb2d.h#L60) · [aabb2d.c:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/aabb2d.c#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9d7a566c2adcad47).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_transform`](../../docs/core_catalog/bindings/math.lm2#L20313)

  **Call shape [`glmc_aabb2d_transform`](../../docs/core_catalog/bindings/math.lm2#L20313):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_transform(input_aabb input_m input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [aabb2d.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-25)

  Source: [aabb2d.h:29](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/aabb2d.h#L29) · [aabb2d.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/aabb2d.c#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_701a98564c199162).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb2d_zero`](../../docs/core_catalog/bindings/math.lm2#L25349)

  DEPRECATED! use _diag

  **Call shape [`glmc_aabb2d_zero`](../../docs/core_catalog/bindings/math.lm2#L25349):**

  ```lm2
  math\linear\cglm\glmc_aabb2d_zero(input_aabb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [aabb2d.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faabb2d.c&lang=en#line-13)

  Source: [aabb2d.h:16](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/aabb2d.h#L16) · [aabb2d.h:21](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/aabb2d.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8752de98eceda354).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb_aabb`](../../docs/core_catalog/bindings/math.lm2#L26552)

  **Call shape [`glmc_aabb_aabb`](../../docs/core_catalog/bindings/math.lm2#L26552):**

  ```lm2
  math\linear\cglm\glmc_aabb_aabb(input_box input_other)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [box.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-76)

  Source: [box.h:61](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/box.h#L61) · [box.c:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/box.c#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_701275b47c4f527e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb_center`](../../docs/core_catalog/bindings/math.lm2#L21304)

  **Call shape [`glmc_aabb_center`](../../docs/core_catalog/bindings/math.lm2#L21304):**

  ```lm2
  math\linear\cglm\glmc_aabb_center(input_box input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [box.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-70)

  Source: [box.h:57](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/box.h#L57) · [box.c:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/box.c#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_afd745a2f1ba8ca3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb_contains`](../../docs/core_catalog/bindings/math.lm2#L26558)

  **Call shape [`glmc_aabb_contains`](../../docs/core_catalog/bindings/math.lm2#L26558):**

  ```lm2
  math\linear\cglm\glmc_aabb_contains(input_box input_other)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [box.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-88)

  Source: [box.h:69](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/box.h#L69) · [box.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/box.c#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b3739c87a6bf21f0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb_crop`](../../docs/core_catalog/bindings/math.lm2#L26522)

  **Call shape [`glmc_aabb_crop`](../../docs/core_catalog/bindings/math.lm2#L26522):**

  ```lm2
  math\linear\cglm\glmc_aabb_crop(input_box input_cropBox input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [box.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-25)

  Source: [box.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/box.h#L26) · [box.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/box.c#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1bb2dd3cc444f10f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb_crop_until`](../../docs/core_catalog/bindings/math.lm2#L26502)

  **Call shape [`glmc_aabb_crop_until`](../../docs/core_catalog/bindings/math.lm2#L26502):**

  ```lm2
  math\linear\cglm\glmc_aabb_crop_until(input_box input_cropBox input_clampBox input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [box.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-31)

  Source: [box.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/box.h#L30) · [box.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/box.c#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6d1232b70b8d96aa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb_invalidate`](../../docs/core_catalog/bindings/math.lm2#L26617)

  **Call shape [`glmc_aabb_invalidate`](../../docs/core_catalog/bindings/math.lm2#L26617):**

  ```lm2
  math\linear\cglm\glmc_aabb_invalidate(input_box)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [box.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-46)

  Source: [box.h:41](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/box.h#L41) · [box.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/box.c#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_48a6d45004febaf5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb_isvalid`](../../docs/core_catalog/bindings/math.lm2#L26603)

  **Call shape [`glmc_aabb_isvalid`](../../docs/core_catalog/bindings/math.lm2#L26603):**

  ```lm2
  math\linear\cglm\glmc_aabb_isvalid(input_box)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [box.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-52)

  Source: [box.h:45](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/box.h#L45) · [box.c:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/box.c#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1e6e2f1b49b2ec0f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb_merge`](../../docs/core_catalog/bindings/math.lm2#L26479)

  **Call shape [`glmc_aabb_merge`](../../docs/core_catalog/bindings/math.lm2#L26479):**

  ```lm2
  math\linear\cglm\glmc_aabb_merge(input_box1 input_box2 input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [box.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-19)

  Source: [box.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/box.h#L22) · [box.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/box.c#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8bab67cf938fd728).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb_point`](../../docs/core_catalog/bindings/math.lm2#L21327)

  **Call shape [`glmc_aabb_point`](../../docs/core_catalog/bindings/math.lm2#L21327):**

  ```lm2
  math\linear\cglm\glmc_aabb_point(input_box input_point)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [box.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-82)

  Source: [box.h:65](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/box.h#L65) · [box.c:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/box.c#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_23a3dc4c534e98f5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb_radius`](../../docs/core_catalog/bindings/math.lm2#L26589)

  **Call shape [`glmc_aabb_radius`](../../docs/core_catalog/bindings/math.lm2#L26589):**

  ```lm2
  math\linear\cglm\glmc_aabb_radius(input_box)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [box.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-64)

  Source: [box.h:53](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/box.h#L53) · [box.c:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/box.c#L64)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2a45d861b958b5e5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb_size`](../../docs/core_catalog/bindings/math.lm2#L26594)

  **Call shape [`glmc_aabb_size`](../../docs/core_catalog/bindings/math.lm2#L26594):**

  ```lm2
  math\linear\cglm\glmc_aabb_size(input_box)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [box.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-58)

  Source: [box.h:49](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/box.h#L49) · [box.c:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/box.c#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2e4a6a4288f13c1b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb_sphere`](../../docs/core_catalog/bindings/math.lm2#L21375)

  **Call shape [`glmc_aabb_sphere`](../../docs/core_catalog/bindings/math.lm2#L21375):**

  ```lm2
  math\linear\cglm\glmc_aabb_sphere(input_box input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [box.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-94)

  Source: [box.h:73](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/box.h#L73) · [box.c:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/box.c#L94)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fa45c4ecfd0e6fb9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb_transform`](../../docs/core_catalog/bindings/math.lm2#L21286)

  **Call shape [`glmc_aabb_transform`](../../docs/core_catalog/bindings/math.lm2#L21286):**

  ```lm2
  math\linear\cglm\glmc_aabb_transform(input_box input_m input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [box.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-13)

  Source: [box.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/box.h#L18) · [box.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/box.c#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5dbc9cccb13019cc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb2d_`](../../docs/core_catalog/bindings/math.lm2#L25113)

  apply transform to Axis-Aligned Bounding Box

  **Call shape [`glms_aabb2d_`](../../docs/core_catalog/bindings/math.lm2#L25113):**

  ```lm2
  math\linear\cglm\glms_aabb2d_(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [aabb2d.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-30) · [aabb2d.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-51) · [aabb2d.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-75) · [aabb2d.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-100) · [aabb2d.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-115) · [aabb2d.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-127) · [aabb2d.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-140) · [aabb2d.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-155) · [aabb2d.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-170) · [aabb2d.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-182) · [aabb2d.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-194) · [aabb2d.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-214) · [aabb2d.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-229) · [aabb2d.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faabb2d.h&lang=en#line-244)

  Source: [aabb2d.h:21](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/aabb2d.h#L21) · [aabb2d.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/aabb2d.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ee2178e4b03b390c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_`](../../docs/core_catalog/bindings/math.lm2#L25119)

  apply transform to Axis-Aligned Bounding Box

  **Call shape [`glms_aabb_`](../../docs/core_catalog/bindings/math.lm2#L25119):**

  ```lm2
  math\linear\cglm\glms_aabb_(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [box.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-30) · [box.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-51) · [box.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-75) · [box.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-100) · [box.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-124) · [box.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-140) · [box.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-152) · [box.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-165) · [box.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-176) · [box.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-188) · [box.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-200) · [box.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-220) · [box.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-235) · [box.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-250)

  Source: [box.h:21](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/box.h#L21) · [box.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/box.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c91e74e3cadc005f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_aabb`](../../docs/core_catalog/bindings/math.lm2#L28407)

  **Call shape [`glms_aabb_aabb`](../../docs/core_catalog/bindings/math.lm2#L28407):**

  ```lm2
  math\linear\cglm\glms_aabb_aabb(input_box input_other)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [box.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-200)

  Source: [box.h:200](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/box.h#L200) · [box.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/box.h#L195)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d99fe93337d30443).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_center`](../../docs/core_catalog/bindings/math.lm2#L28492)

  **Call shape [`glms_aabb_center`](../../docs/core_catalog/bindings/math.lm2#L28492):**

  ```lm2
  math\linear\cglm\glms_aabb_center(input_box)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [box.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-188)

  Source: [box.h:188](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/box.h#L188) · [box.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/box.h#L183)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9b3819837b5ed58c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_contains`](../../docs/core_catalog/bindings/math.lm2#L28414)

  **Call shape [`glms_aabb_contains`](../../docs/core_catalog/bindings/math.lm2#L28414):**

  ```lm2
  math\linear\cglm\glms_aabb_contains(input_box input_other)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [box.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-250)

  Source: [box.h:250](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/box.h#L250) · [box.h:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/box.h#L245)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6989d7677ab5cab0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_crop`](../../docs/core_catalog/bindings/math.lm2#L28396)

  **Call shape [`glms_aabb_crop`](../../docs/core_catalog/bindings/math.lm2#L28396):**

  ```lm2
  math\linear\cglm\glms_aabb_crop(input_box input_cropBox input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [box.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-75)

  Source: [box.h:75](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/box.h#L75) · [box.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/box.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_02c4c4575e82c4b4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_crop_until`](../../docs/core_catalog/bindings/math.lm2#L28383)

  **Call shape [`glms_aabb_crop_until`](../../docs/core_catalog/bindings/math.lm2#L28383):**

  ```lm2
  math\linear\cglm\glms_aabb_crop_until(input_box input_cropBox input_clampBox input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [box.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-100)

  Source: [box.h:100](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/box.h#L100) · [box.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/box.h#L93)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c97a3fe6c00265b4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_invalidate`](../../docs/core_catalog/bindings/math.lm2#L28501)

  **Call shape [`glms_aabb_invalidate`](../../docs/core_catalog/bindings/math.lm2#L28501):**

  ```lm2
  math\linear\cglm\glms_aabb_invalidate(input_box)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [box.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-140)

  Source: [box.h:140](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/box.h#L140) · [box.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/box.h#L136)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e198c112459b7baf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_isvalid`](../../docs/core_catalog/bindings/math.lm2#L28423)

  **Call shape [`glms_aabb_isvalid`](../../docs/core_catalog/bindings/math.lm2#L28423):**

  ```lm2
  math\linear\cglm\glms_aabb_isvalid(input_box)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [box.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-152)

  Source: [box.h:152](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/box.h#L152) · [box.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/box.h#L148)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2a5c334c8dd33eed).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_merge`](../../docs/core_catalog/bindings/math.lm2#L28368)

  **Call shape [`glms_aabb_merge`](../../docs/core_catalog/bindings/math.lm2#L28368):**

  ```lm2
  math\linear\cglm\glms_aabb_merge(input_box1 input_box2 input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [box.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-51)

  Source: [box.h:51](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/box.h#L51) · [box.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/box.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ad2bcb2ff621b0bf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_point`](../../docs/core_catalog/bindings/math.lm2#L22983)

  **Call shape [`glms_aabb_point`](../../docs/core_catalog/bindings/math.lm2#L22983):**

  ```lm2
  math\linear\cglm\glms_aabb_point(input_box input_point)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [box.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-235)

  Source: [box.h:235](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/box.h#L235) · [box.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/box.h#L230)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b830bd1a1a9433d9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_print`](../../docs/core_catalog/bindings/math.lm2#L22861)

  **Call shape [`glms_aabb_print`](../../docs/core_catalog/bindings/math.lm2#L22861):**

  ```lm2
  math\linear\cglm\glms_aabb_print(input_bbox input_tag input_ostream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [io.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-98)

  Source: [io.h:98](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/io.h#L98) · [io.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/io.h#L98)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9ee63e0e35bd067f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_radius`](../../docs/core_catalog/bindings/math.lm2#L28433)

  **Call shape [`glms_aabb_radius`](../../docs/core_catalog/bindings/math.lm2#L28433):**

  ```lm2
  math\linear\cglm\glms_aabb_radius(input_box)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [box.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-176)

  Source: [box.h:176](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/box.h#L176) · [box.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/box.h#L172)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_83c7a23529a12a5c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_size`](../../docs/core_catalog/bindings/math.lm2#L28439)

  **Call shape [`glms_aabb_size`](../../docs/core_catalog/bindings/math.lm2#L28439):**

  ```lm2
  math\linear\cglm\glms_aabb_size(input_box)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [box.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-165)

  Source: [box.h:165](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/box.h#L165) · [box.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/box.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_68fc20b29964a443).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_sphere`](../../docs/core_catalog/bindings/math.lm2#L22995)

  **Call shape [`glms_aabb_sphere`](../../docs/core_catalog/bindings/math.lm2#L22995):**

  ```lm2
  math\linear\cglm\glms_aabb_sphere(input_box input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [box.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-220)

  Source: [box.h:220](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/box.h#L220) · [box.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/box.h#L215)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_702b0b463b24f238).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_transform`](../../docs/core_catalog/bindings/math.lm2#L22971)

  **Call shape [`glms_aabb_transform`](../../docs/core_catalog/bindings/math.lm2#L22971):**

  ```lm2
  math\linear\cglm\glms_aabb_transform(input_box input_m input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [box.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-30)

  Source: [box.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/box.h#L30) · [box.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/box.h#L24)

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

- [`math\linear\ray_at`](../../docs/core_catalog/bindings/math.lm2#L22158)

  point using t by 𝐏(𝑡)=𝐀+𝑡𝐛

  **Call shape [`glm_ray_at`](../../docs/core_catalog/bindings/math.lm2#L22158):**

  ```lm2
  math\linear\cglm\ray_at(input_orig input_dir input_t input_point)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ray.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fray.h&lang=en#line-168)

  Source: [ray.h:158](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ray.h#L158) · [ray.h:168](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ray.h#L168)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3a438c598ed24fcb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ray_triangle`](../../docs/core_catalog/bindings/math.lm2#L22528)

  Möller–Trumbore ray-triangle intersection algorithm

  **Result:** whether there is intersection

  **Call shape [`glm_ray_triangle`](../../docs/core_catalog/bindings/math.lm2#L22528):**

  ```lm2
  math\linear\cglm\ray_triangle(input_origin input_direction input_v0 input_v1 input_v2 input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ray.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fray.h&lang=en#line-42)

  Source: [ray.h:29](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ray.h#L29) · [ray.h:42](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ray.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d61be7030c99e806).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ray_at`](../../docs/core_catalog/bindings/math.lm2#L22149)

  **Call shape [`glmc_ray_at`](../../docs/core_catalog/bindings/math.lm2#L22149):**

  ```lm2
  math\linear\cglm\glmc_ray_at(input_orig input_dir input_t input_point)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ray.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fray.c&lang=en#line-27)

  Source: [ray.h:35](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ray.h#L35) · [ray.c:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ray.c#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a9d1be2722ee1fbd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ray_triangle`](../../docs/core_catalog/bindings/math.lm2#L22547)

  **Call shape [`glmc_ray_triangle`](../../docs/core_catalog/bindings/math.lm2#L22547):**

  ```lm2
  math\linear\cglm\glmc_ray_triangle(input_origin input_direction input_v0 input_v1 input_v2 input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ray.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fray.c&lang=en#line-6)

  Source: [ray.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ray.h#L18) · [ray.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ray.c#L6)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_aa6b57a94c99d110).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ray_`](../../docs/core_catalog/bindings/math.lm2#L25141)

  Möller–Trumbore ray-triangle intersection algorithm

  **Result:** whether there is intersection

  **Call shape [`glms_ray_`](../../docs/core_catalog/bindings/math.lm2#L25141):**

  ```lm2
  math\linear\cglm\glms_ray_(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [ray.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-31) · [ray.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-62) · [ray.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-80)

  Source: [ray.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ray.h#L18) · [ray.h:31](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ray.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a7e6b3d48f352a9b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ray_at`](../../docs/core_catalog/bindings/math.lm2#L23411)

  **Call shape [`glms_ray_at`](../../docs/core_catalog/bindings/math.lm2#L23411):**

  ```lm2
  math\linear\cglm\glms_ray_at(input_orig input_dir input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ray.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-80)

  Source: [ray.h:80](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ray.h#L80) · [ray.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ray.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e360991de0403c9d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ray_triangle`](../../docs/core_catalog/bindings/math.lm2#L23457)

  **Call shape [`glms_ray_triangle`](../../docs/core_catalog/bindings/math.lm2#L23457):**

  ```lm2
  math\linear\cglm\glms_ray_triangle(input_origin input_direction input_v0 input_v1 input_v2 input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ray.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-31)

  Source: [ray.h:31](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ray.h#L31) · [ray.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ray.h#L26)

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

- [`math\linear\ray_sphere`](../../docs/core_catalog/bindings/math.lm2#L22591)

  ray sphere intersection

  **Result:** whether there is intersection

  **Call shape [`glm_ray_sphere`](../../docs/core_catalog/bindings/math.lm2#L22591):**

  ```lm2
  math\linear\cglm\ray_sphere(input_origin input_dir input_s input_t1 input_t2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ray.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fray.h&lang=en#line-104)

  Source: [ray.h:82](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ray.h#L82) · [ray.h:104](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ray.h#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ef4c41f693a242ad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\sphere_merge`](../../docs/core_catalog/bindings/math.lm2#L29013)

  merges two spheres and creates a new one

  **Call shape [`glm_sphere_merge`](../../docs/core_catalog/bindings/math.lm2#L29013):**

  ```lm2
  math\linear\cglm\sphere_merge(input_s1 input_s2 input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sphere.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-60)

  Source: [sphere.h:48](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/sphere.h#L48) · [sphere.h:60](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/sphere.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7fadeea9b2968fd6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\sphere_point`](../../docs/core_catalog/bindings/math.lm2#L23903)

  check if sphere intersects with point

  **Call shape [`glm_sphere_point`](../../docs/core_catalog/bindings/math.lm2#L23903):**

  ```lm2
  math\linear\cglm\sphere_point(input_s input_point)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sphere.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-93)

  Source: [sphere.h:85](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/sphere.h#L85) · [sphere.h:93](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/sphere.h#L93)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8ce141ff67e4c26b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\sphere_radii`](../../docs/core_catalog/bindings/math.lm2#L29052)

  helper for getting sphere radius

  **Result:** returns radii

  **Call shape [`glm_sphere_radii`](../../docs/core_catalog/bindings/math.lm2#L29052):**

  ```lm2
  math\linear\cglm\sphere_radii(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sphere.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-30)

  Source: [sphere.h:21](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/sphere.h#L21) · [sphere.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/sphere.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7c20d9e0798da726).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\sphere_sphere`](../../docs/core_catalog/bindings/math.lm2#L29025)

  check if two sphere intersects

  **Call shape [`glm_sphere_sphere`](../../docs/core_catalog/bindings/math.lm2#L29025):**

  ```lm2
  math\linear\cglm\sphere_sphere(input_s1 input_s2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sphere.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-81)

  Source: [sphere.h:73](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/sphere.h#L73) · [sphere.h:81](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/sphere.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e2ad1aeca575a8dc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\sphere_transform`](../../docs/core_catalog/bindings/math.lm2#L23879)

  apply transform to sphere, it is just wrapper for glm_mat4_mulv3

  **Call shape [`glm_sphere_transform`](../../docs/core_catalog/bindings/math.lm2#L23879):**

  ```lm2
  math\linear\cglm\sphere_transform(input_s input_m input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sphere.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fsphere.h&lang=en#line-43)

  Source: [sphere.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/sphere.h#L34) · [sphere.h:43](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/sphere.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5c7b560c2dc5cc25).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ray_sphere`](../../docs/core_catalog/bindings/math.lm2#L22608)

  **Call shape [`glmc_ray_sphere`](../../docs/core_catalog/bindings/math.lm2#L22608):**

  ```lm2
  math\linear\cglm\glmc_ray_sphere(input_origin input_dir input_s input_t1 input_t2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ray.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fray.c&lang=en#line-17)

  Source: [ray.h:27](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ray.h#L27) · [ray.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/ray.c#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_28493b2c09dad03b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_sphere_merge`](../../docs/core_catalog/bindings/math.lm2#L29005)

  **Call shape [`glmc_sphere_merge`](../../docs/core_catalog/bindings/math.lm2#L29005):**

  ```lm2
  math\linear\cglm\glmc_sphere_merge(input_s1 input_s2 input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sphere.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fsphere.c&lang=en#line-25)

  Source: [sphere.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/sphere.h#L26) · [sphere.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/sphere.c#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b76fd02cf9369839).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_sphere_point`](../../docs/core_catalog/bindings/math.lm2#L23914)

  **Call shape [`glmc_sphere_point`](../../docs/core_catalog/bindings/math.lm2#L23914):**

  ```lm2
  math\linear\cglm\glmc_sphere_point(input_s input_point)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sphere.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fsphere.c&lang=en#line-37)

  Source: [sphere.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/sphere.h#L34) · [sphere.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/sphere.c#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5be135cb6187089f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_sphere_radii`](../../docs/core_catalog/bindings/math.lm2#L29045)

  **Call shape [`glmc_sphere_radii`](../../docs/core_catalog/bindings/math.lm2#L29045):**

  ```lm2
  math\linear\cglm\glmc_sphere_radii(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sphere.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fsphere.c&lang=en#line-13)

  Source: [sphere.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/sphere.h#L18) · [sphere.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/sphere.c#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_77b5287c87616db1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_sphere_sphere`](../../docs/core_catalog/bindings/math.lm2#L29036)

  **Call shape [`glmc_sphere_sphere`](../../docs/core_catalog/bindings/math.lm2#L29036):**

  ```lm2
  math\linear\cglm\glmc_sphere_sphere(input_s1 input_s2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sphere.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fsphere.c&lang=en#line-31)

  Source: [sphere.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/sphere.h#L30) · [sphere.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/sphere.c#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d83aa1e10050efb5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_sphere_transform`](../../docs/core_catalog/bindings/math.lm2#L23871)

  **Call shape [`glmc_sphere_transform`](../../docs/core_catalog/bindings/math.lm2#L23871):**

  ```lm2
  math\linear\cglm\glmc_sphere_transform(input_s input_m input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sphere.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fsphere.c&lang=en#line-19)

  Source: [sphere.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/sphere.h#L22) · [sphere.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/sphere.c#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9df210a308d27562).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ray_sphere`](../../docs/core_catalog/bindings/math.lm2#L23480)

  **Call shape [`glms_ray_sphere`](../../docs/core_catalog/bindings/math.lm2#L23480):**

  ```lm2
  math\linear\cglm\glms_ray_sphere(input_origin input_dir input_s input_t1 input_t2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ray.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fray.h&lang=en#line-62)

  Source: [ray.h:62](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ray.h#L62) · [ray.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/ray.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7e2a38b6fdbc0109).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_sphere_merge`](../../docs/core_catalog/bindings/math.lm2#L29632)

  merges two spheres and creates a new one

  **Call shape [`glms_sphere_merge`](../../docs/core_catalog/bindings/math.lm2#L29632):**

  ```lm2
  math\linear\cglm\glms_sphere_merge(input_s1 input_s2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sphere.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-63)

  Source: [sphere.h:51](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/sphere.h#L51) · [sphere.h:63](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/sphere.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0846154801d91465).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_sphere_point`](../../docs/core_catalog/bindings/math.lm2#L24315)

  check if sphere intersects with point

  **Call shape [`glms_sphere_point`](../../docs/core_catalog/bindings/math.lm2#L24315):**

  ```lm2
  math\linear\cglm\glms_sphere_point(input_s input_point)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sphere.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-89)

  Source: [sphere.h:81](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/sphere.h#L81) · [sphere.h:89](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/sphere.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9d21bd586d1c6392).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_sphere_radii`](../../docs/core_catalog/bindings/math.lm2#L29655)

  helper for getting sphere radius

  **Result:** returns radii

  **Call shape [`glms_sphere_radii`](../../docs/core_catalog/bindings/math.lm2#L29655):**

  ```lm2
  math\linear\cglm\glms_sphere_radii(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sphere.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-32)

  Source: [sphere.h:23](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/sphere.h#L23) · [sphere.h:32](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/sphere.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0145ba8cc1e796ec).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_sphere_sphere`](../../docs/core_catalog/bindings/math.lm2#L29644)

  check if two sphere intersects

  **Call shape [`glms_sphere_sphere`](../../docs/core_catalog/bindings/math.lm2#L29644):**

  ```lm2
  math\linear\cglm\glms_sphere_sphere(input_s1 input_s2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sphere.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-77)

  Source: [sphere.h:69](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/sphere.h#L69) · [sphere.h:77](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/sphere.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9ce15f706395ac37).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_sphere_transform`](../../docs/core_catalog/bindings/math.lm2#L24288)

  apply transform to sphere, it is just wrapper for glm_mat4_mulv3

  **Result:** transformed sphere

  **Call shape [`glms_sphere_transform`](../../docs/core_catalog/bindings/math.lm2#L24288):**

  ```lm2
  math\linear\cglm\glms_sphere_transform(input_s input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sphere.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fsphere.h&lang=en#line-45)

  Source: [sphere.h:36](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/sphere.h#L36) · [sphere.h:45](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/sphere.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3aadf71d48aac879).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
