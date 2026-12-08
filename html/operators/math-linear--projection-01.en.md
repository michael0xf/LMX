# Cameras and projections — 1

Cameras and projections — the cglm library.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\linear`.

A view matrix defines the camera placement; a projection matrix maps camera space to clip space. The `lh` and `rh` suffixes select left- and right-handed coordinates; `zo` and `no` select depth ranges `[0, 1]` and `[-1, 1]`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lm2) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8980) | Vectors, matrices, quaternions and graphics transforms. |

<a id="purpose-projection"></a>
## Cameras and projections

View and projection matrices and conversion between screen and spatial coordinates.


<a id="family-perspective"></a>
### Perspective projection

| Arguments | Meaning and use |
| --- | --- |
| `left`, `right`, `bottom`, `top`, `nearZ`, `farZ` | Projection-volume bounds and distances to the near/far planes. |
| `fovy`, `aspect` | Vertical field of view in radians and width-to-height ratio. |
| `box` | `box` contains the minimum and maximum AABB corners; `padding` expands its bounds. `size` sets volume size in `_default_s` forms. |
| `proj`, `deltaFar` | Existing projection matrix and the change to the far-plane distance in `persp_move_far`. |
| `invMat`, `corners`, `planes`, `splitDist`, `farDist` | Inverse matrix for constructing eight frustum corners; `planes` stores six planes. Distances specify a frustum slice. |
| `dest` | Result matrix or array; `glms_*` returns the corresponding structure by value. |

- [`math\linear\aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L21340)

  check if AABB intersects with frustum planes

  **Call shape [`glm_aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L21340):**

  ```lm2
  math\linear\cglm\aabb_frustum(input_box input_planes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [box.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-136)

  Source: [box.h:120](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/box.h#L120) · [box.h:136](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/box.h#L136)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d8f3ad8110823e84).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\frustum`](../../docs/core_catalog/bindings/math.lm2#L13974)

  set up perspective projection matrix

  **Call shape [`glm_frustum`](../../docs/core_catalog/bindings/math.lm2#L13974):**

  ```lm2
  math\linear\cglm\frustum(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cam.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-107)

  Source: [cam.h:94](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L94) · [cam.h:107](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ac22bf1b147665fe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\frustum_box`](../../docs/core_catalog/bindings/math.lm2#L23531)

  finds bounding box of frustum relative to given matrix e.g. view mat

  **Call shape [`glm_frustum_box`](../../docs/core_catalog/bindings/math.lm2#L23531):**

  ```lm2
  math\linear\cglm\frustum_box(input_corners input_m input_box)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [frustum.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=en#line-185)

  Source: [frustum.h:176](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/frustum.h#L176) · [frustum.h:185](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/frustum.h#L185)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d5f52dd163d0b847).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\frustum_center`](../../docs/core_catalog/bindings/math.lm2#L23550)

  finds center of view frustum

  **Call shape [`glm_frustum_center`](../../docs/core_catalog/bindings/math.lm2#L23550):**

  ```lm2
  math\linear\cglm\frustum_center(input_corners input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [frustum.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=en#line-160)

  Source: [frustum.h:152](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/frustum.h#L152) · [frustum.h:160](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/frustum.h#L160)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b35fa9020eaebc03).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L18999)

  extracts view frustum corners using clip-space coordinates

  **Call shape [`glm_frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L18999):**

  ```lm2
  math\linear\cglm\frustum_corners(input_invMat input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [frustum.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=en#line-117)

  Source: [frustum.h:92](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/frustum.h#L92) · [frustum.h:117](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/frustum.h#L117)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_040d92d452dccbe4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L23509)

  finds planes corners which is between near and far planes (parallel)

  **Call shape [`glm_frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L23509):**

  ```lm2
  math\linear\cglm\frustum_corners_at(input_corners input_splitDist input_farDist input_planeCorners)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [frustum.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=en#line-223)

  Source: [frustum.h:209](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/frustum.h#L209) · [frustum.h:223](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/frustum.h#L223)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8bc8345847424a56).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13986)

  set up perspective peprojection matrix with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13986):**

  ```lm2
  math\linear\cglm\frustum_lh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_lh_no.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-72)

  Source: [persp_lh_no.h:57](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L57) · [persp_lh_no.h:72](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4d5e6e87827a2946).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13998)

  set up perspective peprojection matrix with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13998):**

  ```lm2
  math\linear\cglm\frustum_lh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_lh_zo.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-71)

  Source: [persp_lh_zo.h:57](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L57) · [persp_lh_zo.h:71](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_732973e5b9786f0b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L18981)

  extracts view frustum planes

  **Call shape [`glm_frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L18981):**

  ```lm2
  math\linear\cglm\frustum_planes(input_m input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [frustum.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=en#line-72)

  Source: [frustum.h:53](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/frustum.h#L53) · [frustum.h:72](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/frustum.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_843dd914354301dd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14010)

  set up perspective peprojection matrix with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14010):**

  ```lm2
  math\linear\cglm\frustum_rh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_rh_no.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-72)

  Source: [persp_rh_no.h:57](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L57) · [persp_rh_no.h:72](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6ea71e90f9c76050).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14022)

  set up perspective peprojection matrix with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14022):**

  ```lm2
  math\linear\cglm\frustum_rh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_rh_zo.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-71)

  Source: [persp_rh_zo.h:57](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L57) · [persp_rh_zo.h:71](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ccc8316aa183c9ff).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_move_far`](../../docs/core_catalog/bindings/math.lm2#L17683)

  extend perspective projection matrix's far distance

  **Call shape [`glm_persp_move_far`](../../docs/core_catalog/bindings/math.lm2#L17683):**

  ```lm2
  math\linear\cglm\persp_move_far(input_proj input_deltaFar)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cam.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-314)

  Source: [cam.h:304](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L304) · [cam.h:314](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L314)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_341aa9f3bead5391).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_move_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17691)

  extend perspective projection matrix's far distance with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_persp_move_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17691):**

  ```lm2
  math\linear\cglm\persp_move_far_lh_no(input_proj input_deltaFar)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_lh_no.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-213)

  Source: [persp_lh_no.h:201](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L201) · [persp_lh_no.h:213](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L213)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_82337247923c953a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_move_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17699)

  extend perspective projection matrix's far distance with a left-hand coordinate system and a clip-space with depth values from zero to one.

  **Call shape [`glm_persp_move_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17699):**

  ```lm2
  math\linear\cglm\persp_move_far_lh_zo(input_proj input_deltaFar)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_lh_zo.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-165)

  Source: [persp_lh_zo.h:153](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L153) · [persp_lh_zo.h:165](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_786df3d8fe20b7d8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_move_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17707)

  extend perspective projection matrix's far distance with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_persp_move_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17707):**

  ```lm2
  math\linear\cglm\persp_move_far_rh_no(input_proj input_deltaFar)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_rh_no.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-213)

  Source: [persp_rh_no.h:201](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L201) · [persp_rh_no.h:213](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L213)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_57858236b6d9a642).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_move_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17715)

  extend perspective projection matrix's far distance with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_persp_move_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17715):**

  ```lm2
  math\linear\cglm\persp_move_far_rh_zo(input_proj input_deltaFar)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_rh_zo.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-210)

  Source: [persp_rh_zo.h:199](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L199) · [persp_rh_zo.h:210](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L210)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7523249a534f1ad7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective`](../../docs/core_catalog/bindings/math.lm2#L14322)

  set up perspective projection matrix

  **Call shape [`glm_perspective`](../../docs/core_catalog/bindings/math.lm2#L14322):**

  ```lm2
  math\linear\cglm\perspective(input_fovy input_aspect input_nearZ input_farZ input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cam.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-270)

  Source: [cam.h:259](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L259) · [cam.h:270](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L270)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6545221e52f076ab).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_default`](../../docs/core_catalog/bindings/math.lm2#L14678)

  set up perspective projection matrix with default near/far and angle values

  **Call shape [`glm_perspective_default`](../../docs/core_catalog/bindings/math.lm2#L14678):**

  ```lm2
  math\linear\cglm\perspective_default(input_aspect input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cam.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-335)

  Source: [cam.h:326](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L326) · [cam.h:335](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L335)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_21958ac5cf7302d2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_default_infinite`](../../docs/core_catalog/bindings/math.lm2#L14685)

  set up infinite perspective projection matrix with default near and angle values

  **Call shape [`glm_perspective_default_infinite`](../../docs/core_catalog/bindings/math.lm2#L14685):**

  ```lm2
  math\linear\cglm\perspective_default_infinite(input_aspect input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cam.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-356)

  Source: [cam.h:347](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L347) · [cam.h:356](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L356)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c2881cd2f356dcf3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_default_infinite_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14693)

  set up infinite perspective projection matrix with default near and angle values with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_perspective_default_infinite_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14693):**

  ```lm2
  math\linear\cglm\perspective_default_infinite_lh_no(input_aspect input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_lh_no.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-179)

  Source: [persp_lh_no.h:169](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L169) · [persp_lh_no.h:179](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L179)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f3665eea07e42a83).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_default_infinite_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14701)

  set up infinite perspective projection matrix with default near and angle values with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_perspective_default_infinite_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14701):**

  ```lm2
  math\linear\cglm\perspective_default_infinite_lh_zo(input_aspect input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_lh_zo.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-203)

  Source: [persp_lh_zo.h:193](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L193) · [persp_lh_zo.h:203](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L203)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0d9b45be416e5240).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_default_infinite_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14709)

  set up infinite perspective projection matrix with default near and angle values with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_perspective_default_infinite_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14709):**

  ```lm2
  math\linear\cglm\perspective_default_infinite_rh_no(input_aspect input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_rh_no.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-179)

  Source: [persp_rh_no.h:169](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L169) · [persp_rh_no.h:179](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L179)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4417c4fae0e99283).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_default_infinite_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14717)

  set up infinite perspective projection matrix with default near and angle values with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_perspective_default_infinite_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14717):**

  ```lm2
  math\linear\cglm\perspective_default_infinite_rh_zo(input_aspect input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_rh_zo.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-177)

  Source: [persp_rh_zo.h:167](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L167) · [persp_rh_zo.h:177](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L177)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3e58f8b0028d1679).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14725)

  set up perspective projection matrix with default near/far and angle values with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_perspective_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14725):**

  ```lm2
  math\linear\cglm\perspective_default_lh_no(input_aspect input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_lh_no.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-165)

  Source: [persp_lh_no.h:155](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L155) · [persp_lh_no.h:165](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e9388c568f9f8abc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14733)

  set up perspective projection matrix with default near/far and angle values with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_perspective_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14733):**

  ```lm2
  math\linear\cglm\perspective_default_lh_zo(input_aspect input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_lh_zo.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-189)

  Source: [persp_lh_zo.h:179](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L179) · [persp_lh_zo.h:189](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L189)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1d72d757134efc03).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14741)

  set up perspective projection matrix with default near/far and angle values with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_perspective_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14741):**

  ```lm2
  math\linear\cglm\perspective_default_rh_no(input_aspect input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_rh_no.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-165)

  Source: [persp_rh_no.h:155](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L155) · [persp_rh_no.h:165](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1d204f949635a30b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14749)

  set up perspective projection matrix with default near/far and angle values with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_perspective_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14749):**

  ```lm2
  math\linear\cglm\perspective_default_rh_zo(input_aspect input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_rh_zo.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-163)

  Source: [persp_rh_zo.h:153](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L153) · [persp_rh_zo.h:163](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L163)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_aecd997912fb65e2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_infinite`](../../docs/core_catalog/bindings/math.lm2#L14386)

  set up perspective projection matrix with infinite far plane

  **Call shape [`glm_perspective_infinite`](../../docs/core_catalog/bindings/math.lm2#L14386):**

  ```lm2
  math\linear\cglm\perspective_infinite(input_fovy input_aspect input_nearZ input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cam.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-292)

  Source: [cam.h:282](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L282) · [cam.h:292](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L292)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5405e15cb64c37c0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_infinite_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14395)

  set up infinite perspective projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_perspective_infinite_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14395):**

  ```lm2
  math\linear\cglm\perspective_infinite_lh_no(input_fovy input_aspect input_nearZ input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_lh_no.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-138)

  Source: [persp_lh_no.h:126](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L126) · [persp_lh_no.h:138](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_73e65ac9733866a5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_infinite_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14404)

  set up infinite perspective projection matrix with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_perspective_infinite_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14404):**

  ```lm2
  math\linear\cglm\perspective_infinite_lh_zo(input_fovy input_aspect input_nearZ input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_lh_zo.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-136)

  Source: [persp_lh_zo.h:124](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L124) · [persp_lh_zo.h:136](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L136)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5ed40277063ad9c7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_infinite_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14413)

  set up infinite perspective projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_perspective_infinite_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14413):**

  ```lm2
  math\linear\cglm\perspective_infinite_rh_no(input_fovy input_aspect input_nearZ input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_rh_no.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-138)

  Source: [persp_rh_no.h:126](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L126) · [persp_rh_no.h:138](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9d143fea10dad88c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_infinite_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14422)

  set up infinite perspective projection matrix with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_perspective_infinite_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14422):**

  ```lm2
  math\linear\cglm\perspective_infinite_rh_zo(input_fovy input_aspect input_nearZ input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_rh_zo.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-136)

  Source: [persp_rh_zo.h:124](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L124) · [persp_rh_zo.h:136](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L136)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_94365d9f6fb7a044).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14332)

  set up perspective projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_perspective_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14332):**

  ```lm2
  math\linear\cglm\perspective_lh_no(input_fovy input_aspect input_nearZ input_farZ input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_lh_no.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-107)

  Source: [persp_lh_no.h:94](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L94) · [persp_lh_no.h:107](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_49aa166c871b6e60).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14342)

  set up perspective projection matrix with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_perspective_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14342):**

  ```lm2
  math\linear\cglm\perspective_lh_zo(input_fovy input_aspect input_nearZ input_farZ input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_lh_zo.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-105)

  Source: [persp_lh_zo.h:93](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L93) · [persp_lh_zo.h:105](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L105)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_054e053bec04ce21).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_resize`](../../docs/core_catalog/bindings/math.lm2#L14791)

  resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized

  **Call shape [`glm_perspective_resize`](../../docs/core_catalog/bindings/math.lm2#L14791):**

  ```lm2
  math\linear\cglm\perspective_resize(input_aspect input_proj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cam.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-378)

  Source: [cam.h:368](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L368) · [cam.h:378](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L378)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6d0eec64aebcedf7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_resize_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14799)

  resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport resized with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_perspective_resize_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14799):**

  ```lm2
  math\linear\cglm\perspective_resize_lh_no(input_aspect input_proj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_lh_no.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-194)

  Source: [persp_lh_no.h:183](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L183) · [persp_lh_no.h:194](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L194)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_89609f84d9c19df9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_resize_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14807)

  resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized

  **Call shape [`glm_perspective_resize_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14807):**

  ```lm2
  math\linear\cglm\perspective_resize_lh_zo(input_aspect input_proj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_lh_zo.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-217)

  Source: [persp_lh_zo.h:207](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L207) · [persp_lh_zo.h:217](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L217)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f1034e9245063997).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_resize_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14815)

  resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport resized with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_perspective_resize_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14815):**

  ```lm2
  math\linear\cglm\perspective_resize_rh_no(input_aspect input_proj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_rh_no.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-194)

  Source: [persp_rh_no.h:183](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L183) · [persp_rh_no.h:194](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L194)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7da8acd62cad6f02).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_resize_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14823)

  resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport resized with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_perspective_resize_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14823):**

  ```lm2
  math\linear\cglm\perspective_resize_rh_zo(input_aspect input_proj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_rh_zo.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-192)

  Source: [persp_rh_zo.h:181](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L181) · [persp_rh_zo.h:192](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L192)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_83613593b4780730).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14352)

  set up perspective projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_perspective_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14352):**

  ```lm2
  math\linear\cglm\perspective_rh_no(input_fovy input_aspect input_nearZ input_farZ input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_rh_no.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-107)

  Source: [persp_rh_no.h:94](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L94) · [persp_rh_no.h:107](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3ee546d476f0ac13).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14362)

  set up perspective projection matrix with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_perspective_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14362):**

  ```lm2
  math\linear\cglm\perspective_rh_zo(input_fovy input_aspect input_nearZ input_farZ input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_rh_zo.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-105)

  Source: [persp_rh_zo.h:93](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L93) · [persp_rh_zo.h:105](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L105)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ca180f438d646ab3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L21351)

  **Call shape [`glmc_aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L21351):**

  ```lm2
  math\linear\cglm\glmc_aabb_frustum(input_box input_planes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [box.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-40)

  Source: [box.h:37](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/box.h#L37) · [box.c:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/box.c#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1d1434935fdf4747).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_frustum`](../../docs/core_catalog/bindings/math.lm2#L14033)

  **Call shape [`glmc_frustum`](../../docs/core_catalog/bindings/math.lm2#L14033):**

  ```lm2
  math\linear\cglm\glmc_frustum(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cam.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-13)

  Source: [cam.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L18) · [cam.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_21e5d6fb9cc03775).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_frustum_box`](../../docs/core_catalog/bindings/math.lm2#L23538)

  **Call shape [`glmc_frustum_box`](../../docs/core_catalog/bindings/math.lm2#L23538):**

  ```lm2
  math\linear\cglm\glmc_frustum_box(input_corners input_m input_box)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [frustum.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Ffrustum.c&lang=en#line-31)

  Source: [frustum.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/frustum.h#L30) · [frustum.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/frustum.c#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_eb193ae2c8ca590b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_frustum_center`](../../docs/core_catalog/bindings/math.lm2#L23556)

  **Call shape [`glmc_frustum_center`](../../docs/core_catalog/bindings/math.lm2#L23556):**

  ```lm2
  math\linear\cglm\glmc_frustum_center(input_corners input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [frustum.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Ffrustum.c&lang=en#line-25)

  Source: [frustum.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/frustum.h#L26) · [frustum.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/frustum.c#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_20b00c93d452ec63).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L19005)

  **Call shape [`glmc_frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L19005):**

  ```lm2
  math\linear\cglm\glmc_frustum_corners(input_invMat input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [frustum.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Ffrustum.c&lang=en#line-19)

  Source: [frustum.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/frustum.h#L22) · [frustum.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/frustum.c#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8d1eb8a94189b646).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L23517)

  **Call shape [`glmc_frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L23517):**

  ```lm2
  math\linear\cglm\glmc_frustum_corners_at(input_corners input_splitDist input_farDist input_planeCorners)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [frustum.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Ffrustum.c&lang=en#line-37)

  Source: [frustum.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/frustum.h#L34) · [frustum.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/frustum.c#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3aedad845427f083).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14044)

  **Call shape [`glmc_frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14044):**

  ```lm2
  math\linear\cglm\glmc_frustum_lh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_lh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-13)

  Source: [persp_lh_no.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_no.h#L18) · [persp_lh_no.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_no.c#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_565b94abe1ee9203).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14055)

  **Call shape [`glmc_frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14055):**

  ```lm2
  math\linear\cglm\glmc_frustum_lh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_lh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-13)

  Source: [persp_lh_zo.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_zo.h#L18) · [persp_lh_zo.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_zo.c#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7e0bfbd2524e42bd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L18987)

  **Call shape [`glmc_frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L18987):**

  ```lm2
  math\linear\cglm\glmc_frustum_planes(input_m input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [frustum.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Ffrustum.c&lang=en#line-13)

  Source: [frustum.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/frustum.h#L18) · [frustum.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/frustum.c#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8b0fe8249d8d779f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14066)

  **Call shape [`glmc_frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14066):**

  ```lm2
  math\linear\cglm\glmc_frustum_rh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_rh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-13)

  Source: [persp_rh_no.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_no.h#L18) · [persp_rh_no.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_no.c#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e9352ce7355b11ec).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14077)

  **Call shape [`glmc_frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14077):**

  ```lm2
  math\linear\cglm\glmc_frustum_rh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_rh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-13)

  Source: [persp_rh_zo.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_zo.h#L18) · [persp_rh_zo.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_zo.c#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_74a6f118eb73ad78).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_move_far`](../../docs/core_catalog/bindings/math.lm2#L17652)

  **Call shape [`glmc_persp_move_far`](../../docs/core_catalog/bindings/math.lm2#L17652):**

  ```lm2
  math\linear\cglm\glmc_persp_move_far(input_proj input_deltaFar)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cam.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-73)

  Source: [cam.h:60](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L60) · [cam.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4c7f3dc456ca6798).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_move_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17658)

  **Call shape [`glmc_persp_move_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17658):**

  ```lm2
  math\linear\cglm\glmc_persp_move_far_lh_no(input_proj input_deltaFar)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_lh_no.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-45)

  Source: [persp_lh_no.h:37](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_no.h#L37) · [persp_lh_no.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_no.c#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_43bb165b36a58555).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_move_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17664)

  **Call shape [`glmc_persp_move_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17664):**

  ```lm2
  math\linear\cglm\glmc_persp_move_far_lh_zo(input_proj input_deltaFar)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_lh_zo.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-45)

  Source: [persp_lh_zo.h:37](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_zo.h#L37) · [persp_lh_zo.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_zo.c#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_af974bfdf6ab58fb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_move_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17670)

  **Call shape [`glmc_persp_move_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17670):**

  ```lm2
  math\linear\cglm\glmc_persp_move_far_rh_no(input_proj input_deltaFar)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_rh_no.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-45)

  Source: [persp_rh_no.h:37](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_no.h#L37) · [persp_rh_no.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_no.c#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c5e80dd7424d2beb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_move_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17676)

  **Call shape [`glmc_persp_move_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17676):**

  ```lm2
  math\linear\cglm\glmc_persp_move_far_rh_zo(input_proj input_deltaFar)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_rh_zo.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-45)

  Source: [persp_rh_zo.h:37](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_zo.h#L37) · [persp_rh_zo.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_zo.c#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d5f3c11f75926e3c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_perspective`](../../docs/core_catalog/bindings/math.lm2#L14312)

  **Call shape [`glmc_perspective`](../../docs/core_catalog/bindings/math.lm2#L14312):**

  ```lm2
  math\linear\cglm\glmc_perspective(input_fovy input_aspect input_nearZ input_farZ input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cam.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-61)

  Source: [cam.h:52](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L52) · [cam.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d8d19838f95bdd8a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_perspective_default`](../../docs/core_catalog/bindings/math.lm2#L14630)

  **Call shape [`glmc_perspective_default`](../../docs/core_catalog/bindings/math.lm2#L14630):**

  ```lm2
  math\linear\cglm\glmc_perspective_default(input_aspect input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cam.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-79)

  Source: [cam.h:64](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L64) · [cam.c:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L79)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c075122a5ff90537).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_perspective_default_infinite`](../../docs/core_catalog/bindings/math.lm2#L14636)

  **Call shape [`glmc_perspective_default_infinite`](../../docs/core_catalog/bindings/math.lm2#L14636):**

  ```lm2
  math\linear\cglm\glmc_perspective_default_infinite(input_aspect input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cam.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-85)

  Source: [cam.h:68](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L68) · [cam.c:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a836ccf83eaf6ae7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_perspective_infinite`](../../docs/core_catalog/bindings/math.lm2#L14377)

  **Call shape [`glmc_perspective_infinite`](../../docs/core_catalog/bindings/math.lm2#L14377):**

  ```lm2
  math\linear\cglm\glmc_perspective_infinite(input_fovy input_aspect input_nearZ input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cam.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-67)

  Source: [cam.h:56](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L56) · [cam.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_23a5f3376205c037).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_perspective_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14269)

  **Call shape [`glmc_perspective_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14269):**

  ```lm2
  math\linear\cglm\glmc_perspective_lh_no(input_fovy input_aspect input_nearVal input_farVal input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_lh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-25)

  Source: [persp_lh_no.h:25](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_no.h#L25) · [persp_lh_no.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_no.c#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c939b1fffdb1da6c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_perspective_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14278)

  **Call shape [`glmc_perspective_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14278):**

  ```lm2
  math\linear\cglm\glmc_perspective_lh_zo(input_fovy input_aspect input_nearVal input_farVal input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_lh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-25)

  Source: [persp_lh_zo.h:25](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_zo.h#L25) · [persp_lh_zo.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_zo.c#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8d9a3cf530912be4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_perspective_resize`](../../docs/core_catalog/bindings/math.lm2#L14759)

  **Call shape [`glmc_perspective_resize`](../../docs/core_catalog/bindings/math.lm2#L14759):**

  ```lm2
  math\linear\cglm\glmc_perspective_resize(input_aspect input_proj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cam.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-91)

  Source: [cam.h:72](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L72) · [cam.c:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6551063848a7864a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_perspective_resize_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14765)

  **Call shape [`glmc_perspective_resize_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14765):**

  ```lm2
  math\linear\cglm\glmc_perspective_resize_lh_no(input_aspect input_proj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_lh_no.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-39)

  Source: [persp_lh_no.h:33](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_no.h#L33) · [persp_lh_no.c:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_no.c#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_23dc688da3bf2d85).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_perspective_resize_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14771)

  **Call shape [`glmc_perspective_resize_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14771):**

  ```lm2
  math\linear\cglm\glmc_perspective_resize_lh_zo(input_aspect input_proj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_lh_zo.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-39)

  Source: [persp_lh_zo.h:33](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_zo.h#L33) · [persp_lh_zo.c:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_zo.c#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f2b8ae8269146b1f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_perspective_resize_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14777)

  **Call shape [`glmc_perspective_resize_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14777):**

  ```lm2
  math\linear\cglm\glmc_perspective_resize_rh_no(input_aspect input_proj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_rh_no.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-39)

  Source: [persp_rh_no.h:33](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_no.h#L33) · [persp_rh_no.c:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_no.c#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4091aee1139b1845).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_perspective_resize_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14783)

  **Call shape [`glmc_perspective_resize_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14783):**

  ```lm2
  math\linear\cglm\glmc_perspective_resize_rh_zo(input_aspect input_proj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_rh_zo.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-39)

  Source: [persp_rh_zo.h:33](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_zo.h#L33) · [persp_rh_zo.c:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_zo.c#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_da1fdcdfca82ffd8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_perspective_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14287)

  **Call shape [`glmc_perspective_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14287):**

  ```lm2
  math\linear\cglm\glmc_perspective_rh_no(input_fovy input_aspect input_nearVal input_farVal input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_rh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-25)

  Source: [persp_rh_no.h:25](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_no.h#L25) · [persp_rh_no.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_no.c#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_586cc202f9483802).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_perspective_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14296)

  **Call shape [`glmc_perspective_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14296):**

  ```lm2
  math\linear\cglm\glmc_perspective_rh_zo(input_fovy input_aspect input_nearVal input_farVal input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_rh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-25)

  Source: [persp_rh_zo.h:25](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_zo.h#L25) · [persp_rh_zo.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_zo.c#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d5907e27f721f8ca).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L23007)

  **Call shape [`glms_aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L23007):**

  ```lm2
  math\linear\cglm\glms_aabb_frustum(input_box input_planes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [box.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-124)

  Source: [box.h:124](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/box.h#L124) · [box.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/struct/box.h#L119)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e9b1b178308c52be).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_frustum`](../../docs/core_catalog/bindings/math.lm2#L9566)

  set up perspective peprojection matrix

  **Result:** result matrix

  **Call shape [`glms_frustum`](../../docs/core_catalog/bindings/math.lm2#L9566):**

  ```lm2
  math\linear\cglm\glms_frustum(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cam.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-100)

  Source: [cam.h:87](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L87) · [cam.h:100](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_70ef43710c4afb94).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_frustum_box`](../../docs/core_catalog/bindings/math.lm2#L24124)

  finds bounding box of frustum relative to given matrix e.g. view mat

  **Call shape [`glms_frustum_box`](../../docs/core_catalog/bindings/math.lm2#L24124):**

  ```lm2
  math\linear\cglm\glms_frustum_box(input_corners input_m input_box)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [frustum.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=en#line-120)

  Source: [frustum.h:111](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/frustum.h#L111) · [frustum.h:120](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/frustum.h#L120)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b5e8369de12f5563).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_frustum_center`](../../docs/core_catalog/bindings/math.lm2#L29857)

  finds center of view frustum

  **Result:** view frustum center

  **Call shape [`glms_frustum_center`](../../docs/core_catalog/bindings/math.lm2#L29857):**

  ```lm2
  math\linear\cglm\glms_frustum_center(input_corners)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [frustum.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=en#line-102)

  Source: [frustum.h:94](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/frustum.h#L94) · [frustum.h:102](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/frustum.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c13fd489f70fa7ef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L20006)

  extracts view frustum corners using clip-space coordinates

  **Call shape [`glms_frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L20006):**

  ```lm2
  math\linear\cglm\glms_frustum_corners(input_invMat input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [frustum.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=en#line-88)

  Source: [frustum.h:63](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/frustum.h#L63) · [frustum.h:88](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/frustum.h#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1a883246a5ceed9e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L24110)

  finds planes corners which is between near and far planes (parallel)

  **Call shape [`glms_frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L24110):**

  ```lm2
  math\linear\cglm\glms_frustum_corners_at(input_corners input_splitDist input_farDist input_planeCorners)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [frustum.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=en#line-143)

  Source: [frustum.h:129](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/frustum.h#L129) · [frustum.h:143](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/frustum.h#L143)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c5fb8b52c6b80ec4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9578)

  set up perspective peprojection matrix with a left-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9578):**

  ```lm2
  math\linear\cglm\glms_frustum_lh_no(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_lh_no.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-59)

  Source: [persp_lh_no.h:44](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L44) · [persp_lh_no.h:59](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_no.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0703fb1afd4bef5d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9590)

  set up perspective peprojection matrix with a left-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9590):**

  ```lm2
  math\linear\cglm\glms_frustum_lh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_lh_zo.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-59)

  Source: [persp_lh_zo.h:44](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L44) · [persp_lh_zo.h:59](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_lh_zo.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cb19ab6edb74ad22).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L19994)

  extracts view frustum planes

  **Call shape [`glms_frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L19994):**

  ```lm2
  math\linear\cglm\glms_frustum_planes(input_m input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [frustum.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=en#line-57)

  Source: [frustum.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/frustum.h#L38) · [frustum.h:57](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/frustum.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c7718980b9df1594).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9602)

  set up perspective peprojection matrix with a right-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9602):**

  ```lm2
  math\linear\cglm\glms_frustum_rh_no(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_rh_no.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-59)

  Source: [persp_rh_no.h:44](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L44) · [persp_rh_no.h:59](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_no.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a3d00913285be91b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9614)

  set up perspective peprojection matrix with a right-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9614):**

  ```lm2
  math\linear\cglm\glms_frustum_rh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_rh_zo.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-59)

  Source: [persp_rh_zo.h:44](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L44) · [persp_rh_zo.h:59](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/persp_rh_zo.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9d48281b6565743f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

<a id="family-view"></a>
### Camera placement and view matrix

| Arguments | Meaning and use |
| --- | --- |
| `eye`, `center` | Camera position and target point: two three-component vectors. |
| `dir`, `up` | Viewing direction instead of a target point, and the up direction. |
| `dest` | 4 × 4 view matrix; `glms_*` returns it by value. |

- [`math\linear\look`](../../docs/core_catalog/bindings/math.lm2#L22452)

  set up view matrix

  **Call shape [`glm_look`](../../docs/core_catalog/bindings/math.lm2#L22452):**

  ```lm2
  math\linear\cglm\look(input_eye input_dir input_up input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cam.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-422)

  Source: [cam.h:406](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L406) · [cam.h:422](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L422)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_143b6e3b871d6874).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\look_anyup`](../../docs/core_catalog/bindings/math.lm2#L22239)

  set up view matrix

  **Call shape [`glm_look_anyup`](../../docs/core_catalog/bindings/math.lm2#L22239):**

  ```lm2
  math\linear\cglm\look_anyup(input_eye input_dir input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cam.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-442)

  Source: [cam.h:430](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L430) · [cam.h:442](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L442)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c24f6d3f84eb2e76).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\look_anyup_lh`](../../docs/core_catalog/bindings/math.lm2#L22247)

  set up view matrix with left handed coordinate system

  **Call shape [`glm_look_anyup_lh`](../../docs/core_catalog/bindings/math.lm2#L22247):**

  ```lm2
  math\linear\cglm\look_anyup_lh(input_eye input_dir input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [view_lh.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh.h&lang=en#line-93)

  Source: [view_lh.h:81](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_lh.h#L81) · [view_lh.h:93](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_lh.h#L93)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9f0bfdf25e20b6b9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22255)

  set up view matrix with left handed coordinate system.

  **Call shape [`glm_look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22255):**

  ```lm2
  math\linear\cglm\look_anyup_lh_no(input_eye input_dir input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [view_lh_no.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_no.h&lang=en#line-70)

  Source: [view_lh_no.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_lh_no.h#L58) · [view_lh_no.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_lh_no.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_09a766f66a79c2e0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\look_anyup_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22263)

  set up view matrix with left handed coordinate system.

  **Call shape [`glm_look_anyup_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22263):**

  ```lm2
  math\linear\cglm\look_anyup_lh_zo(input_eye input_dir input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [view_lh_zo.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_zo.h&lang=en#line-70)

  Source: [view_lh_zo.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_lh_zo.h#L58) · [view_lh_zo.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_lh_zo.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1db759747636a7f8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\look_anyup_rh`](../../docs/core_catalog/bindings/math.lm2#L22271)

  set up view matrix with right handed coordinate system.

  **Call shape [`glm_look_anyup_rh`](../../docs/core_catalog/bindings/math.lm2#L22271):**

  ```lm2
  math\linear\cglm\look_anyup_rh(input_eye input_dir input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [view_rh.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh.h&lang=en#line-93)

  Source: [view_rh.h:81](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_rh.h#L81) · [view_rh.h:93](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_rh.h#L93)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ea568fd1da798fc4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\look_anyup_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22279)

  set up view matrix with right handed coordinate system.

  **Call shape [`glm_look_anyup_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22279):**

  ```lm2
  math\linear\cglm\look_anyup_rh_no(input_eye input_dir input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [view_rh_no.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_no.h&lang=en#line-70)

  Source: [view_rh_no.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_rh_no.h#L58) · [view_rh_no.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_rh_no.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9e578a5e77699de8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\look_anyup_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22287)

  set up view matrix with right handed coordinate system.

  **Call shape [`glm_look_anyup_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22287):**

  ```lm2
  math\linear\cglm\look_anyup_rh_zo(input_eye input_dir input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [view_rh_zo.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_zo.h&lang=en#line-70)

  Source: [view_rh_zo.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_rh_zo.h#L58) · [view_rh_zo.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_rh_zo.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c68e72dab62c27f5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\look_lh`](../../docs/core_catalog/bindings/math.lm2#L22461)

  set up view matrix with left handed coordinate system

  **Call shape [`glm_look_lh`](../../docs/core_catalog/bindings/math.lm2#L22461):**

  ```lm2
  math\linear\cglm\look_lh(input_eye input_dir input_up input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [view_lh.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh.h&lang=en#line-75)

  Source: [view_lh.h:59](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_lh.h#L59) · [view_lh.h:75](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_lh.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e5c63caa89b960aa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\look_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22470)

  set up view matrix with left handed coordinate system.

  **Call shape [`glm_look_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22470):**

  ```lm2
  math\linear\cglm\look_lh_no(input_eye input_dir input_up input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [view_lh_no.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_no.h&lang=en#line-54)

  Source: [view_lh_no.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_lh_no.h#L38) · [view_lh_no.h:54](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_lh_no.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_781bfdfa89f2c657).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\look_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22479)

  set up view matrix with left handed coordinate system.

  **Call shape [`glm_look_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22479):**

  ```lm2
  math\linear\cglm\look_lh_zo(input_eye input_dir input_up input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [view_lh_zo.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_zo.h&lang=en#line-54)

  Source: [view_lh_zo.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_lh_zo.h#L38) · [view_lh_zo.h:54](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_lh_zo.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_802a759ec5efc149).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\look_rh`](../../docs/core_catalog/bindings/math.lm2#L22488)

  set up view matrix with right handed coordinate system.

  **Call shape [`glm_look_rh`](../../docs/core_catalog/bindings/math.lm2#L22488):**

  ```lm2
  math\linear\cglm\look_rh(input_eye input_dir input_up input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [view_rh.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh.h&lang=en#line-75)

  Source: [view_rh.h:59](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_rh.h#L59) · [view_rh.h:75](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_rh.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_837a7a3aec28d131).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\look_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22497)

  set up view matrix with right handed coordinate system.

  **Call shape [`glm_look_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22497):**

  ```lm2
  math\linear\cglm\look_rh_no(input_eye input_dir input_up input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [view_rh_no.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_no.h&lang=en#line-54)

  Source: [view_rh_no.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_rh_no.h#L38) · [view_rh_no.h:54](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_rh_no.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f2408e30269957c3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\look_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22506)

  set up view matrix with right handed coordinate system.

  **Call shape [`glm_look_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22506):**

  ```lm2
  math\linear\cglm\look_rh_zo(input_eye input_dir input_up input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [view_rh_zo.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_zo.h&lang=en#line-54)

  Source: [view_rh_zo.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_rh_zo.h#L38) · [view_rh_zo.h:54](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_rh_zo.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_653f8af12894127f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\lookat`](../../docs/core_catalog/bindings/math.lm2#L22343)

  set up view matrix

  **Call shape [`glm_lookat`](../../docs/core_catalog/bindings/math.lm2#L22343):**

  ```lm2
  math\linear\cglm\lookat(input_eye input_center input_up input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cam.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-398)

  Source: [cam.h:385](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L385) · [cam.h:398](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L398)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_73e353c65a8ffad8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\lookat_lh`](../../docs/core_catalog/bindings/math.lm2#L22352)

  set up view matrix (LH)

  **Call shape [`glm_lookat_lh`](../../docs/core_catalog/bindings/math.lm2#L22352):**

  ```lm2
  math\linear\cglm\lookat_lh(input_eye input_center input_up input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [view_lh.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh.h&lang=en#line-34)

  Source: [view_lh.h:21](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_lh.h#L21) · [view_lh.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_lh.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_588a485cda61ad51).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\lookat_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22361)

  set up view matrix with left handed coordinate system.

  **Call shape [`glm_lookat_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22361):**

  ```lm2
  math\linear\cglm\lookat_lh_no(input_eye input_center input_up input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [view_lh_no.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_no.h&lang=en#line-34)

  Source: [view_lh_no.h:21](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_lh_no.h#L21) · [view_lh_no.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_lh_no.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7d121436b3fddbc2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\lookat_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22370)

  set up view matrix with left handed coordinate system.

  **Call shape [`glm_lookat_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22370):**

  ```lm2
  math\linear\cglm\lookat_lh_zo(input_eye input_center input_up input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [view_lh_zo.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_zo.h&lang=en#line-34)

  Source: [view_lh_zo.h:21](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_lh_zo.h#L21) · [view_lh_zo.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_lh_zo.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cb4e7fa9a291053e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\lookat_rh`](../../docs/core_catalog/bindings/math.lm2#L22379)

  set up view matrix with right handed coordinate system.

  **Call shape [`glm_lookat_rh`](../../docs/core_catalog/bindings/math.lm2#L22379):**

  ```lm2
  math\linear\cglm\lookat_rh(input_eye input_center input_up input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [view_rh.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh.h&lang=en#line-34)

  Source: [view_rh.h:21](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_rh.h#L21) · [view_rh.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_rh.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_18d43807e6bf64ab).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\lookat_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22388)

  set up view matrix with right handed coordinate system.

  **Call shape [`glm_lookat_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22388):**

  ```lm2
  math\linear\cglm\lookat_rh_no(input_eye input_center input_up input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [view_rh_no.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_no.h&lang=en#line-34)

  Source: [view_rh_no.h:21](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_rh_no.h#L21) · [view_rh_no.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_rh_no.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ba07661e487cf470).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\lookat_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22397)

  set up view matrix with right handed coordinate system.

  **Call shape [`glm_lookat_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22397):**

  ```lm2
  math\linear\cglm\lookat_rh_zo(input_eye input_center input_up input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [view_rh_zo.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_zo.h&lang=en#line-34)

  Source: [view_rh_zo.h:21](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_rh_zo.h#L21) · [view_rh_zo.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/view_rh_zo.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b204c305db6f0a0a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_look`](../../docs/core_catalog/bindings/math.lm2#L22411)

  **Call shape [`glmc_look`](../../docs/core_catalog/bindings/math.lm2#L22411):**

  ```lm2
  math\linear\cglm\glmc_look(input_eye input_dir input_up input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cam.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-103)

  Source: [cam.h:80](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L80) · [cam.c:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L103)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6968ac60d5b0b277).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_look_anyup`](../../docs/core_catalog/bindings/math.lm2#L22203)

  **Call shape [`glmc_look_anyup`](../../docs/core_catalog/bindings/math.lm2#L22203):**

  ```lm2
  math\linear\cglm\glmc_look_anyup(input_eye input_dir input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cam.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-109)

  Source: [cam.h:84](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L84) · [cam.c:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L109)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_600e6c49981e119b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22210)

  **Call shape [`glmc_look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22210):**

  ```lm2
  math\linear\cglm\glmc_look_anyup_lh_no(input_eye input_dir input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [view_lh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_no.c&lang=en#line-25)

  Source: [view_lh_no.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/view_lh_no.h#L26) · [view_lh_no.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/view_lh_no.c#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cca73733ddac50e9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_look_anyup_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22217)

  **Call shape [`glmc_look_anyup_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22217):**

  ```lm2
  math\linear\cglm\glmc_look_anyup_lh_zo(input_eye input_dir input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [view_lh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_zo.c&lang=en#line-25)

  Source: [view_lh_zo.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/view_lh_zo.h#L26) · [view_lh_zo.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/view_lh_zo.c#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_367446c17ecc476b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_look_anyup_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22224)

  **Call shape [`glmc_look_anyup_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22224):**

  ```lm2
  math\linear\cglm\glmc_look_anyup_rh_no(input_eye input_dir input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [view_rh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_no.c&lang=en#line-25)

  Source: [view_rh_no.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/view_rh_no.h#L26) · [view_rh_no.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/view_rh_no.c#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6f6bd05e51de4292).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_look_anyup_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22231)

  **Call shape [`glmc_look_anyup_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22231):**

  ```lm2
  math\linear\cglm\glmc_look_anyup_rh_zo(input_eye input_dir input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [view_rh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_zo.c&lang=en#line-25)

  Source: [view_rh_zo.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/view_rh_zo.h#L26) · [view_rh_zo.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/view_rh_zo.c#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f78ab03131db3966).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_look_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22419)

  **Call shape [`glmc_look_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22419):**

  ```lm2
  math\linear\cglm\glmc_look_lh_no(input_eye input_dir input_up input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [view_lh_no.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_no.c&lang=en#line-19)

  Source: [view_lh_no.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/view_lh_no.h#L22) · [view_lh_no.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/view_lh_no.c#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_da0f9b97139da85c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_look_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22427)

  **Call shape [`glmc_look_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22427):**

  ```lm2
  math\linear\cglm\glmc_look_lh_zo(input_eye input_dir input_up input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [view_lh_zo.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_zo.c&lang=en#line-19)

  Source: [view_lh_zo.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/view_lh_zo.h#L22) · [view_lh_zo.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/view_lh_zo.c#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_72722057c5b7d249).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_look_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22435)

  **Call shape [`glmc_look_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22435):**

  ```lm2
  math\linear\cglm\glmc_look_rh_no(input_eye input_dir input_up input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [view_rh_no.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_no.c&lang=en#line-19)

  Source: [view_rh_no.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/view_rh_no.h#L22) · [view_rh_no.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/view_rh_no.c#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bd36f3e349ed7d1d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_look_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22443)

  **Call shape [`glmc_look_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22443):**

  ```lm2
  math\linear\cglm\glmc_look_rh_zo(input_eye input_dir input_up input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [view_rh_zo.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_zo.c&lang=en#line-19)

  Source: [view_rh_zo.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/view_rh_zo.h#L22) · [view_rh_zo.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/view_rh_zo.c#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_634c47414b38d259).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_lookat`](../../docs/core_catalog/bindings/math.lm2#L22302)

  **Call shape [`glmc_lookat`](../../docs/core_catalog/bindings/math.lm2#L22302):**

  ```lm2
  math\linear\cglm\glmc_lookat(input_eye input_center input_up input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cam.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-97)

  Source: [cam.h:76](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L76) · [cam.c:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_44c30dcec7fa4334).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_lookat_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22310)

  **Call shape [`glmc_lookat_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22310):**

  ```lm2
  math\linear\cglm\glmc_lookat_lh_no(input_eye input_center input_up input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [view_lh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_no.c&lang=en#line-13)

  Source: [view_lh_no.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/view_lh_no.h#L18) · [view_lh_no.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/view_lh_no.c#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0f49562e06c2c4fe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_lookat_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22318)

  **Call shape [`glmc_lookat_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22318):**

  ```lm2
  math\linear\cglm\glmc_lookat_lh_zo(input_eye input_center input_up input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [view_lh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_zo.c&lang=en#line-13)

  Source: [view_lh_zo.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/view_lh_zo.h#L18) · [view_lh_zo.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/view_lh_zo.c#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5289f6191f985b67).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_lookat_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22326)

  **Call shape [`glmc_lookat_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22326):**

  ```lm2
  math\linear\cglm\glmc_lookat_rh_no(input_eye input_center input_up input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [view_rh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_no.c&lang=en#line-13)

  Source: [view_rh_no.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/view_rh_no.h#L18) · [view_rh_no.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/view_rh_no.c#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_db91dabb6efacddc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_lookat_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22334)

  **Call shape [`glmc_lookat_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22334):**

  ```lm2
  math\linear\cglm\glmc_lookat_rh_zo(input_eye input_center input_up input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [view_rh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_zo.c&lang=en#line-13)

  Source: [view_rh_zo.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/view_rh_zo.h#L18) · [view_rh_zo.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/view_rh_zo.c#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3dbb93641c527afc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_look`](../../docs/core_catalog/bindings/math.lm2#L28080)

  set up view matrix

  **Result:** result matrix

  **Call shape [`glms_look`](../../docs/core_catalog/bindings/math.lm2#L28080):**

  ```lm2
  math\linear\cglm\glms_look(input_eye input_dir input_up)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cam.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-387)

  Source: [cam.h:371](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L371) · [cam.h:387](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L387)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_07414bc65cd43974).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_look_anyup`](../../docs/core_catalog/bindings/math.lm2#L28033)

  set up view matrix

  **Result:** result matrix

  **Call shape [`glms_look_anyup`](../../docs/core_catalog/bindings/math.lm2#L28033):**

  ```lm2
  math\linear\cglm\glms_look_anyup(input_eye input_dir)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cam.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-411)

  Source: [cam.h:399](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L399) · [cam.h:411](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/cam.h#L411)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_496b58c06f33d745).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L28041)

  set up view matrix with a left-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L28041):**

  ```lm2
  math\linear\cglm\glms_look_anyup_lh_no(input_eye input_dir)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [view_lh_no.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_no.h&lang=en#line-83)

  Source: [view_lh_no.h:69](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_lh_no.h#L69) · [view_lh_no.h:83](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/clipspace/view_lh_no.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7f81fefb2b08de83).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

<a id="family-ortho"></a>
### Orthographic projection

| Arguments | Meaning and use |
| --- | --- |
| `left`, `right`, `bottom`, `top`, `nearZ`, `farZ` | Projection-volume bounds and distances to the near/far planes. |
| `aspect` | Vertical field of view in radians and width-to-height ratio. |
| `box`, `padding`, `size` | `box` contains the minimum and maximum AABB corners; `padding` expands its bounds. `size` sets volume size in `_default_s` forms. |
| `dest` | Result matrix or array; `glms_*` returns the corresponding structure by value. |

- [`math\linear\ortho`](../../docs/core_catalog/bindings/math.lm2#L14144)

  set up orthographic projection matrix

  **Call shape [`glm_ortho`](../../docs/core_catalog/bindings/math.lm2#L14144):**

  ```lm2
  math\linear\cglm\ortho(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cam.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-135)

  Source: [cam.h:122](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L122) · [cam.h:135](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b39551fd5d29e222).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_aabb`](../../docs/core_catalog/bindings/math.lm2#L21233)

  set up orthographic projection matrix using bounding box

  **Call shape [`glm_ortho_aabb`](../../docs/core_catalog/bindings/math.lm2#L21233):**

  ```lm2
  math\linear\cglm\ortho_aabb(input_box input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cam.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-160)

  Source: [cam.h:150](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L150) · [cam.h:160](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L160)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dd6c4c6d3981d09f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_aabb_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21241)

  set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_ortho_aabb_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21241):**

  ```lm2
  math\linear\cglm\ortho_aabb_lh_no(input_box input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ortho_lh_no.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=en#line-83)

  Source: [ortho_lh_no.h:71](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_no.h#L71) · [ortho_lh_no.h:83](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_no.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a5b660e4528b0ac3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21249)

  set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21249):**

  ```lm2
  math\linear\cglm\ortho_aabb_lh_zo(input_box input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ortho_lh_zo.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-81)

  Source: [ortho_lh_zo.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_zo.h#L70) · [ortho_lh_zo.h:81](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_zo.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4354c1ea6db8bec1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_aabb_p`](../../docs/core_catalog/bindings/math.lm2#L21111)

  set up orthographic projection matrix using bounding box

  **Call shape [`glm_ortho_aabb_p`](../../docs/core_catalog/bindings/math.lm2#L21111):**

  ```lm2
  math\linear\cglm\ortho_aabb_p(input_box input_padding input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cam.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-183)

  Source: [cam.h:172](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L172) · [cam.h:183](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L183)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_362a3f5cf47f9eaa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21120)

  set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21120):**

  ```lm2
  math\linear\cglm\ortho_aabb_p_lh_no(input_box input_padding input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ortho_lh_no.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=en#line-103)

  Source: [ortho_lh_no.h:90](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_no.h#L90) · [ortho_lh_no.h:103](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_no.h#L103)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e7abc0eb6f8d9fb2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21129)

  set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21129):**

  ```lm2
  math\linear\cglm\ortho_aabb_p_lh_zo(input_box input_padding input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ortho_lh_zo.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-100)

  Source: [ortho_lh_zo.h:88](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_zo.h#L88) · [ortho_lh_zo.h:100](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_zo.h#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2289b34170d58b99).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21138)

  set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21138):**

  ```lm2
  math\linear\cglm\ortho_aabb_p_rh_no(input_box input_padding input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ortho_rh_no.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=en#line-103)

  Source: [ortho_rh_no.h:90](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_no.h#L90) · [ortho_rh_no.h:103](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_no.h#L103)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d144793966157c1f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21147)

  set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space with depth values from zero to one.

  **Call shape [`glm_ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21147):**

  ```lm2
  math\linear\cglm\ortho_aabb_p_rh_zo(input_box input_padding input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ortho_rh_zo.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-102)

  Source: [ortho_rh_zo.h:89](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_zo.h#L89) · [ortho_rh_zo.h:102](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_zo.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9de26043316ed8d1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_aabb_pz`](../../docs/core_catalog/bindings/math.lm2#L21155)

  set up orthographic projection matrix using bounding box

  **Call shape [`glm_ortho_aabb_pz`](../../docs/core_catalog/bindings/math.lm2#L21155):**

  ```lm2
  math\linear\cglm\ortho_aabb_pz(input_box input_padding input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cam.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-206)

  Source: [cam.h:195](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L195) · [cam.h:206](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L206)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6455a65d31d421de).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21164)

  set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21164):**

  ```lm2
  math\linear\cglm\ortho_aabb_pz_lh_no(input_box input_padding input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ortho_lh_no.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=en#line-123)

  Source: [ortho_lh_no.h:110](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_no.h#L110) · [ortho_lh_no.h:123](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_no.h#L123)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0b91b78e35cc0f73).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21173)

  set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21173):**

  ```lm2
  math\linear\cglm\ortho_aabb_pz_lh_zo(input_box input_padding input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ortho_lh_zo.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-119)

  Source: [ortho_lh_zo.h:107](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_zo.h#L107) · [ortho_lh_zo.h:119](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_zo.h#L119)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_332e344bc3bd6db9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21182)

  set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21182):**

  ```lm2
  math\linear\cglm\ortho_aabb_pz_rh_no(input_box input_padding input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ortho_rh_no.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=en#line-123)

  Source: [ortho_rh_no.h:110](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_no.h#L110) · [ortho_rh_no.h:123](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_no.h#L123)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8c0591b5b1a14e2b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21191)

  set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space with depth values from zero to one.

  **Call shape [`glm_ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21191):**

  ```lm2
  math\linear\cglm\ortho_aabb_pz_rh_zo(input_box input_padding input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ortho_rh_zo.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-122)

  Source: [ortho_rh_zo.h:109](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_zo.h#L109) · [ortho_rh_zo.h:122](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_zo.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c2a12d64802b6907).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_aabb_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21257)

  set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_ortho_aabb_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21257):**

  ```lm2
  math\linear\cglm\ortho_aabb_rh_no(input_box input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ortho_rh_no.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=en#line-83)

  Source: [ortho_rh_no.h:71](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_no.h#L71) · [ortho_rh_no.h:83](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_no.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d6002f4ffd13a935).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21265)

  set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space with depth values from zero to one.

  **Call shape [`glm_ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21265):**

  ```lm2
  math\linear\cglm\ortho_aabb_rh_zo(input_box input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ortho_rh_zo.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-82)

  Source: [ortho_rh_zo.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_zo.h#L70) · [ortho_rh_zo.h:82](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_zo.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dfea6b562c78cb49).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_default`](../../docs/core_catalog/bindings/math.lm2#L14643)

  set up unit orthographic projection matrix

  **Call shape [`glm_ortho_default`](../../docs/core_catalog/bindings/math.lm2#L14643):**

  ```lm2
  math\linear\cglm\ortho_default(input_aspect input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cam.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-226)

  Source: [cam.h:218](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L218) · [cam.h:226](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L226)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_398c3c0a19c42acb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14650)

  set up unit orthographic projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_ortho_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14650):**

  ```lm2
  math\linear\cglm\ortho_default_lh_no(input_aspect input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ortho_lh_no.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=en#line-140)

  Source: [ortho_lh_no.h:130](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_no.h#L130) · [ortho_lh_no.h:140](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_no.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e0030ee2354a3908).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14657)

  set up unit orthographic projection matrix with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_ortho_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14657):**

  ```lm2
  math\linear\cglm\ortho_default_lh_zo(input_aspect input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ortho_lh_zo.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-135)

  Source: [ortho_lh_zo.h:126](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_zo.h#L126) · [ortho_lh_zo.h:135](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_zo.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6caf355f8b303a9a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14664)

  set up unit orthographic projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_ortho_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14664):**

  ```lm2
  math\linear\cglm\ortho_default_rh_no(input_aspect input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ortho_rh_no.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=en#line-140)

  Source: [ortho_rh_no.h:130](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_no.h#L130) · [ortho_rh_no.h:140](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_no.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bb38259a4baf81b2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14671)

  set up unit orthographic projection matrix with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_ortho_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14671):**

  ```lm2
  math\linear\cglm\ortho_default_rh_zo(input_aspect input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ortho_rh_zo.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-138)

  Source: [ortho_rh_zo.h:129](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_zo.h#L129) · [ortho_rh_zo.h:138](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_zo.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_18157cec2885afea).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_default_s`](../../docs/core_catalog/bindings/math.lm2#L14471)

  set up orthographic projection matrix with given CUBE size

  **Call shape [`glm_ortho_default_s`](../../docs/core_catalog/bindings/math.lm2#L14471):**

  ```lm2
  math\linear\cglm\ortho_default_s(input_aspect input_size input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cam.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-247)

  Source: [cam.h:238](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L238) · [cam.h:247](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L247)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fcf1c674d7643860).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_default_s_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14480)

  set up orthographic projection matrix with given CUBE size with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_ortho_default_s_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14480):**

  ```lm2
  math\linear\cglm\ortho_default_s_lh_no(input_aspect input_size input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ortho_lh_no.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=en#line-162)

  Source: [ortho_lh_no.h:151](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_no.h#L151) · [ortho_lh_no.h:162](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_no.h#L162)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ee0b53723ba8be75).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14489)

  set up orthographic projection matrix with given CUBE size with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14489):**

  ```lm2
  math\linear\cglm\ortho_default_s_lh_zo(input_aspect input_size input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ortho_lh_zo.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-156)

  Source: [ortho_lh_zo.h:146](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_zo.h#L146) · [ortho_lh_zo.h:156](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_zo.h#L156)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e36aa5ac0949e0f0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_default_s_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14498)

  set up orthographic projection matrix with given CUBE size with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_ortho_default_s_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14498):**

  ```lm2
  math\linear\cglm\ortho_default_s_rh_no(input_aspect input_size input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ortho_rh_no.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=en#line-162)

  Source: [ortho_rh_no.h:151](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_no.h#L151) · [ortho_rh_no.h:162](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_no.h#L162)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3942e680a2a82936).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14507)

  set up orthographic projection matrix with given CUBE size with a right-hand coordinate system and a clip-space with depth values from zero to one.

  **Call shape [`glm_ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14507):**

  ```lm2
  math\linear\cglm\ortho_default_s_rh_zo(input_aspect input_size input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ortho_rh_zo.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-160)

  Source: [ortho_rh_zo.h:149](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_zo.h#L149) · [ortho_rh_zo.h:160](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_zo.h#L160)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7865244db599d184).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14156)

  set up orthographic projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_ortho_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14156):**

  ```lm2
  math\linear\cglm\ortho_lh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ortho_lh_no.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=en#line-50)

  Source: [ortho_lh_no.h:35](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_no.h#L35) · [ortho_lh_no.h:50](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_no.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d1e64bdacfd85349).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14168)

  set up orthographic projection matrix with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_ortho_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14168):**

  ```lm2
  math\linear\cglm\ortho_lh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ortho_lh_zo.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-49)

  Source: [ortho_lh_zo.h:35](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_zo.h#L35) · [ortho_lh_zo.h:49](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_lh_zo.h#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d20aa1234c0e7c36).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14180)

  set up orthographic projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_ortho_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14180):**

  ```lm2
  math\linear\cglm\ortho_rh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ortho_rh_no.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=en#line-50)

  Source: [ortho_rh_no.h:35](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_no.h#L35) · [ortho_rh_no.h:50](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_no.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_63e8c639f9c78759).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14192)

  set up orthographic projection matrix with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_ortho_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14192):**

  ```lm2
  math\linear\cglm\ortho_rh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ortho_rh_zo.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-49)

  Source: [ortho_rh_zo.h:35](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_zo.h#L35) · [ortho_rh_zo.h:49](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/ortho_rh_zo.h#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1c1d03ef3b0252b2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho`](../../docs/core_catalog/bindings/math.lm2#L14088)

  **Call shape [`glmc_ortho`](../../docs/core_catalog/bindings/math.lm2#L14088):**

  ```lm2
  math\linear\cglm\glmc_ortho(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cam.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-22)

  Source: [cam.h:25](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L25) · [cam.c:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L22)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5661efce0a541f12).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_aabb`](../../docs/core_catalog/bindings/math.lm2#L21202)

  **Call shape [`glmc_ortho_aabb`](../../docs/core_catalog/bindings/math.lm2#L21202):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb(input_box input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cam.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-31)

  Source: [cam.h:32](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L32) · [cam.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_99fa5debef67fb7d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_aabb_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21208)

  **Call shape [`glmc_ortho_aabb_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21208):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_lh_no(input_box input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ortho_lh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=en#line-25)

  Source: [ortho_lh_no.h:25](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_lh_no.h#L25) · [ortho_lh_no.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_lh_no.c#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_10e0b028afc7c95f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21214)

  **Call shape [`glmc_ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21214):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_lh_zo(input_box input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ortho_lh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=en#line-25)

  Source: [ortho_lh_zo.h:25](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_lh_zo.h#L25) · [ortho_lh_zo.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_lh_zo.c#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0de83c181141776d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_aabb_p`](../../docs/core_catalog/bindings/math.lm2#L21040)

  **Call shape [`glmc_ortho_aabb_p`](../../docs/core_catalog/bindings/math.lm2#L21040):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_p(input_box input_padding input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cam.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-37)

  Source: [cam.h:36](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L36) · [cam.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0a4031173da9ebb4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21047)

  **Call shape [`glmc_ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21047):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_p_lh_no(input_box input_padding input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ortho_lh_no.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=en#line-31)

  Source: [ortho_lh_no.h:29](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_lh_no.h#L29) · [ortho_lh_no.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_lh_no.c#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_46f7dd0b8921425b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21054)

  **Call shape [`glmc_ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21054):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_p_lh_zo(input_box input_padding input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ortho_lh_zo.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=en#line-31)

  Source: [ortho_lh_zo.h:29](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_lh_zo.h#L29) · [ortho_lh_zo.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_lh_zo.c#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_76eca5cd1f2fc542).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21061)

  **Call shape [`glmc_ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21061):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_p_rh_no(input_box input_padding input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ortho_rh_no.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=en#line-31)

  Source: [ortho_rh_no.h:29](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_rh_no.h#L29) · [ortho_rh_no.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_rh_no.c#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_848377dbb7783d7d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21068)

  **Call shape [`glmc_ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21068):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_p_rh_zo(input_box input_padding input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ortho_rh_zo.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=en#line-31)

  Source: [ortho_rh_zo.h:29](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_rh_zo.h#L29) · [ortho_rh_zo.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_rh_zo.c#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e5d1c41b4bc51b16).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_aabb_pz`](../../docs/core_catalog/bindings/math.lm2#L21075)

  **Call shape [`glmc_ortho_aabb_pz`](../../docs/core_catalog/bindings/math.lm2#L21075):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_pz(input_box input_padding input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cam.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-43)

  Source: [cam.h:40](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L40) · [cam.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e9895cedc6e4a39b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21082)

  **Call shape [`glmc_ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21082):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_pz_lh_no(input_box input_padding input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ortho_lh_no.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=en#line-37)

  Source: [ortho_lh_no.h:33](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_lh_no.h#L33) · [ortho_lh_no.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_lh_no.c#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8859388d32f78d58).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21089)

  **Call shape [`glmc_ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21089):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_pz_lh_zo(input_box input_padding input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ortho_lh_zo.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=en#line-37)

  Source: [ortho_lh_zo.h:33](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_lh_zo.h#L33) · [ortho_lh_zo.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_lh_zo.c#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d871ae2ba476223c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21096)

  **Call shape [`glmc_ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21096):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_pz_rh_no(input_box input_padding input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ortho_rh_no.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=en#line-37)

  Source: [ortho_rh_no.h:33](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_rh_no.h#L33) · [ortho_rh_no.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_rh_no.c#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6fb27d5fd368371a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21103)

  **Call shape [`glmc_ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21103):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_pz_rh_zo(input_box input_padding input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ortho_rh_zo.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=en#line-37)

  Source: [ortho_rh_zo.h:33](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_rh_zo.h#L33) · [ortho_rh_zo.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_rh_zo.c#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d6effd72bdbdc149).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_aabb_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21220)

  **Call shape [`glmc_ortho_aabb_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21220):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_rh_no(input_box input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ortho_rh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=en#line-25)

  Source: [ortho_rh_no.h:25](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_rh_no.h#L25) · [ortho_rh_no.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_rh_no.c#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0aa1247ddbac458f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21226)

  **Call shape [`glmc_ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21226):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_rh_zo(input_box input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ortho_rh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=en#line-25)

  Source: [ortho_rh_zo.h:25](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_rh_zo.h#L25) · [ortho_rh_zo.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_rh_zo.c#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_155349e974cc0eb6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_default`](../../docs/core_catalog/bindings/math.lm2#L14600)

  **Call shape [`glmc_ortho_default`](../../docs/core_catalog/bindings/math.lm2#L14600):**

  ```lm2
  math\linear\cglm\glmc_ortho_default(input_aspect input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cam.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-49)

  Source: [cam.h:44](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L44) · [cam.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a0e21b9a85d921a6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14606)

  **Call shape [`glmc_ortho_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14606):**

  ```lm2
  math\linear\cglm\glmc_ortho_default_lh_no(input_aspect input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ortho_lh_no.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=en#line-43)

  Source: [ortho_lh_no.h:37](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_lh_no.h#L37) · [ortho_lh_no.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_lh_no.c#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fba5ab4663cc4efb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14612)

  **Call shape [`glmc_ortho_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14612):**

  ```lm2
  math\linear\cglm\glmc_ortho_default_lh_zo(input_aspect input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ortho_lh_zo.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=en#line-43)

  Source: [ortho_lh_zo.h:37](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_lh_zo.h#L37) · [ortho_lh_zo.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_lh_zo.c#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d031319db660fdfe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14618)

  **Call shape [`glmc_ortho_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14618):**

  ```lm2
  math\linear\cglm\glmc_ortho_default_rh_no(input_aspect input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ortho_rh_no.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=en#line-43)

  Source: [ortho_rh_no.h:37](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_rh_no.h#L37) · [ortho_rh_no.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_rh_no.c#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6a1a1ca4d0b3fef3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14624)

  **Call shape [`glmc_ortho_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14624):**

  ```lm2
  math\linear\cglm\glmc_ortho_default_rh_zo(input_aspect input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ortho_rh_zo.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=en#line-43)

  Source: [ortho_rh_zo.h:37](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_rh_zo.h#L37) · [ortho_rh_zo.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_rh_zo.c#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_58b9c77814fbbfd9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_default_s`](../../docs/core_catalog/bindings/math.lm2#L14435)

  **Call shape [`glmc_ortho_default_s`](../../docs/core_catalog/bindings/math.lm2#L14435):**

  ```lm2
  math\linear\cglm\glmc_ortho_default_s(input_aspect input_size input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cam.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-55)

  Source: [cam.h:48](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L48) · [cam.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5a3fc657ece46677).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_default_s_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14442)

  **Call shape [`glmc_ortho_default_s_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14442):**

  ```lm2
  math\linear\cglm\glmc_ortho_default_s_lh_no(input_aspect input_size input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ortho_lh_no.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=en#line-49)

  Source: [ortho_lh_no.h:41](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_lh_no.h#L41) · [ortho_lh_no.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_lh_no.c#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7ff6e62a7d268c0b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14449)

  **Call shape [`glmc_ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14449):**

  ```lm2
  math\linear\cglm\glmc_ortho_default_s_lh_zo(input_aspect input_size input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ortho_lh_zo.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=en#line-49)

  Source: [ortho_lh_zo.h:41](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_lh_zo.h#L41) · [ortho_lh_zo.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_lh_zo.c#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c45bc05c0b5f5ee8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_default_s_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14456)

  **Call shape [`glmc_ortho_default_s_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14456):**

  ```lm2
  math\linear\cglm\glmc_ortho_default_s_rh_no(input_aspect input_size input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ortho_rh_no.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=en#line-49)

  Source: [ortho_rh_no.h:41](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_rh_no.h#L41) · [ortho_rh_no.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_rh_no.c#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0b02f84a54d9389a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14463)

  **Call shape [`glmc_ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14463):**

  ```lm2
  math\linear\cglm\glmc_ortho_default_s_rh_zo(input_aspect input_size input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ortho_rh_zo.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=en#line-49)

  Source: [ortho_rh_zo.h:41](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_rh_zo.h#L41) · [ortho_rh_zo.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_rh_zo.c#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c1eec311aef6ee01).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14099)

  **Call shape [`glmc_ortho_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14099):**

  ```lm2
  math\linear\cglm\glmc_ortho_lh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ortho_lh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=en#line-13)

  Source: [ortho_lh_no.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_lh_no.h#L18) · [ortho_lh_no.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_lh_no.c#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5cadf38f3ab236f2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14110)

  **Call shape [`glmc_ortho_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14110):**

  ```lm2
  math\linear\cglm\glmc_ortho_lh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ortho_lh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=en#line-13)

  Source: [ortho_lh_zo.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_lh_zo.h#L18) · [ortho_lh_zo.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_lh_zo.c#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f829ca7f5194739d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14121)

  **Call shape [`glmc_ortho_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14121):**

  ```lm2
  math\linear\cglm\glmc_ortho_rh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ortho_rh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=en#line-13)

  Source: [ortho_rh_no.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_rh_no.h#L18) · [ortho_rh_no.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_rh_no.c#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4fc2c14391ee74ba).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14132)

  **Call shape [`glmc_ortho_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14132):**

  ```lm2
  math\linear\cglm\glmc_ortho_rh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ortho_rh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=en#line-13)

  Source: [ortho_rh_zo.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/ortho_rh_zo.h#L18) · [ortho_rh_zo.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/ortho_rh_zo.c#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9bf4fd96372c3436).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

<a id="family-decompose"></a>
### Parameters of an existing transform

| Arguments | Meaning and use |
| --- | --- |
| `proj` | Existing 4 × 4 projection matrix whose parameters are extracted. |
| `nearZ`, `farZ`, `top`, `bottom`, `left`, `right`, `dest` | Output locations for plane distances or the decomposed parameter array. |
| `fovy` | Vertical field of view in radians when computing plane sizes. |

- [`math\linear\persp_aspect`](../../docs/core_catalog/bindings/math.lm2#L13275)

  returns aspect ratio of perspective projection

  **Call shape [`glm_persp_aspect`](../../docs/core_catalog/bindings/math.lm2#L13275):**

  ```lm2
  math\linear\cglm\persp_aspect(input_proj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp.h&lang=en#line-44)

  Source: [persp.h:37](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp.h#L37) · [persp.h:44](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0369d40ebb0d315e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_aspect_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13281)

  returns aspect ratio of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_persp_aspect_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13281):**

  ```lm2
  math\linear\cglm\persp_aspect_lh_no(input_proj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_lh_no.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-438)

  Source: [persp_lh_no.h:430](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L430) · [persp_lh_no.h:438](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L438)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_485817b3aa1cd6b7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_aspect_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13287)

  returns aspect ratio of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_persp_aspect_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13287):**

  ```lm2
  math\linear\cglm\persp_aspect_lh_zo(input_proj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_lh_zo.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-431)

  Source: [persp_lh_zo.h:423](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L423) · [persp_lh_zo.h:431](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L431)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_210cfbe50f1085d0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_aspect_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13293)

  returns aspect ratio of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_persp_aspect_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13293):**

  ```lm2
  math\linear\cglm\persp_aspect_rh_no(input_proj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_rh_no.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-438)

  Source: [persp_rh_no.h:430](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L430) · [persp_rh_no.h:438](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L438)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4f48a03e3a691572).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_aspect_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13299)

  returns aspect ratio of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_persp_aspect_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13299):**

  ```lm2
  math\linear\cglm\persp_aspect_rh_zo(input_proj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_rh_zo.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-433)

  Source: [persp_rh_zo.h:425](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L425) · [persp_rh_zo.h:433](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L433)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_85224c115c413598).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp`](../../docs/core_catalog/bindings/math.lm2#L18361)

  decomposes frustum values of perspective projection.

  **Call shape [`glm_persp_decomp`](../../docs/core_catalog/bindings/math.lm2#L18361):**

  ```lm2
  math\linear\cglm\persp_decomp(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cam.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-463)

  Source: [cam.h:450](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L450) · [cam.h:463](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L463)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_375428a1a55411f3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_far`](../../docs/core_catalog/bindings/math.lm2#L17932)

  decomposes far value of perspective projection.

  **Call shape [`glm_persp_decomp_far`](../../docs/core_catalog/bindings/math.lm2#L17932):**

  ```lm2
  math\linear\cglm\persp_decomp_far(input_proj input_farZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cam.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-577)

  Source: [cam.h:569](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L569) · [cam.h:577](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L577)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fd28a26fb552c99c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17939)

  decomposes far value of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17939):**

  ```lm2
  math\linear\cglm\persp_decomp_far_lh_no(input_proj input_farZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_lh_no.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-372)

  Source: [persp_lh_no.h:362](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L362) · [persp_lh_no.h:372](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L372)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_809bb97a291834de).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17947)

  decomposes far value of perspective projection with angle values with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17947):**

  ```lm2
  math\linear\cglm\persp_decomp_far_lh_zo(input_proj input_farZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_lh_zo.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-365)

  Source: [persp_lh_zo.h:355](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L355) · [persp_lh_zo.h:365](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L365)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2ced23dc5159e2ec).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17954)

  decomposes far value of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17954):**

  ```lm2
  math\linear\cglm\persp_decomp_far_rh_no(input_proj input_farZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_rh_no.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-372)

  Source: [persp_rh_no.h:362](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L362) · [persp_rh_no.h:372](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L372)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_742becf391f2261a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17962)

  decomposes far value of perspective projection with angle values with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17962):**

  ```lm2
  math\linear\cglm\persp_decomp_far_rh_zo(input_proj input_farZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_rh_zo.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-367)

  Source: [persp_rh_zo.h:357](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L357) · [persp_rh_zo.h:367](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L367)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5b582a6b3686268c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18374)

  decomposes frustum values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_persp_decomp_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18374):**

  ```lm2
  math\linear\cglm\persp_decomp_lh_no(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_lh_no.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-242)

  Source: [persp_lh_no.h:227](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L227) · [persp_lh_no.h:242](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L242)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ac9cd5869eb054e3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18387)

  decomposes frustum values of perspective projection with angle values with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_persp_decomp_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18387):**

  ```lm2
  math\linear\cglm\persp_decomp_lh_zo(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_lh_zo.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-239)

  Source: [persp_lh_zo.h:224](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L224) · [persp_lh_zo.h:239](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L239)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9f44a5b57f8ee4c8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_near`](../../docs/core_catalog/bindings/math.lm2#L18003)

  decomposes near value of perspective projection.

  **Call shape [`glm_persp_decomp_near`](../../docs/core_catalog/bindings/math.lm2#L18003):**

  ```lm2
  math\linear\cglm\persp_decomp_near(input_proj input_nearZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cam.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-597)

  Source: [cam.h:589](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L589) · [cam.h:597](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L597)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8920397baa7eca7d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18010)

  decomposes near value of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18010):**

  ```lm2
  math\linear\cglm\persp_decomp_near_lh_no(input_proj input_nearZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_lh_no.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-386)

  Source: [persp_lh_no.h:376](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L376) · [persp_lh_no.h:386](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L386)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_76989286f05c7ca7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18018)

  decomposes near value of perspective projection with angle values with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18018):**

  ```lm2
  math\linear\cglm\persp_decomp_near_lh_zo(input_proj input_nearZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_lh_zo.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-379)

  Source: [persp_lh_zo.h:369](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L369) · [persp_lh_zo.h:379](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L379)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_922e119386ef4fad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18025)

  decomposes near value of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18025):**

  ```lm2
  math\linear\cglm\persp_decomp_near_rh_no(input_proj input_nearZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_rh_no.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-386)

  Source: [persp_rh_no.h:376](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L376) · [persp_rh_no.h:386](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L386)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bf8030afa76202cf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18033)

  decomposes near value of perspective projection with angle values with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18033):**

  ```lm2
  math\linear\cglm\persp_decomp_near_rh_zo(input_proj input_nearZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_rh_zo.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-381)

  Source: [persp_rh_zo.h:371](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L371) · [persp_rh_zo.h:381](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5187fb000d2bb2c4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18400)

  decomposes frustum values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_persp_decomp_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18400):**

  ```lm2
  math\linear\cglm\persp_decomp_rh_no(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_rh_no.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-242)

  Source: [persp_rh_no.h:227](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L227) · [persp_rh_no.h:242](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L242)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7ee70d3c6c1ac3e9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18413)

  decomposes frustum values of perspective projection with angle values with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_persp_decomp_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18413):**

  ```lm2
  math\linear\cglm\persp_decomp_rh_zo(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_rh_zo.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-239)

  Source: [persp_rh_zo.h:224](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L224) · [persp_rh_zo.h:239](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L239)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_62951facf50a1a72).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_x`](../../docs/core_catalog/bindings/math.lm2#L18082)

  decomposes left and right values of perspective projection. x stands for x axis (left / right axis)

  **Call shape [`glm_persp_decomp_x`](../../docs/core_catalog/bindings/math.lm2#L18082):**

  ```lm2
  math\linear\cglm\persp_decomp_x(input_proj input_left input_right)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cam.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-509)

  Source: [cam.h:499](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L499) · [cam.h:509](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L509)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f59c698f52d76d37).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18091)

  decomposes left and right values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. x stands for x axis (left / right axis)

  **Call shape [`glm_persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18091):**

  ```lm2
  math\linear\cglm\persp_decomp_x_lh_no(input_proj input_left input_right)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_lh_no.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-298)

  Source: [persp_lh_no.h:286](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L286) · [persp_lh_no.h:298](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L298)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d74dff2aca5b2223).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18099)

  decomposes left and right values of perspective projection (ZO). x stands for x axis (left / right axis)

  **Call shape [`glm_persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18099):**

  ```lm2
  math\linear\cglm\persp_decomp_x_lh_zo(input_proj input_left input_right)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_lh_zo.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-293)

  Source: [persp_lh_zo.h:283](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L283) · [persp_lh_zo.h:293](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L293)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8f9728b1acac1658).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18108)

  decomposes left and right values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. x stands for x axis (left / right axis)

  **Call shape [`glm_persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18108):**

  ```lm2
  math\linear\cglm\persp_decomp_x_rh_no(input_proj input_left input_right)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_rh_no.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-298)

  Source: [persp_rh_no.h:286](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L286) · [persp_rh_no.h:298](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L298)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b69424bfd742bcdb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18116)

  decomposes left and right values of perspective projection (ZO). x stands for x axis (left / right axis)

  **Call shape [`glm_persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18116):**

  ```lm2
  math\linear\cglm\persp_decomp_x_rh_zo(input_proj input_left input_right)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_rh_zo.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-293)

  Source: [persp_rh_zo.h:283](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L283) · [persp_rh_zo.h:293](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L293)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e40fa2e0a4374f6f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_y`](../../docs/core_catalog/bindings/math.lm2#L18248)

  decomposes top and bottom values of perspective projection. y stands for y axis (top / bottom axis)

  **Call shape [`glm_persp_decomp_y`](../../docs/core_catalog/bindings/math.lm2#L18248):**

  ```lm2
  math\linear\cglm\persp_decomp_y(input_proj input_top input_bottom)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cam.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-533)

  Source: [cam.h:523](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L523) · [cam.h:533](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L533)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1b053727468b81b9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18257)

  decomposes top and bottom values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. y stands for y axis (top / bottom axis)

  **Call shape [`glm_persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18257):**

  ```lm2
  math\linear\cglm\persp_decomp_y_lh_no(input_proj input_top input_bottom)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_lh_no.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-324)

  Source: [persp_lh_no.h:312](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L312) · [persp_lh_no.h:324](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L324)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5a26a4420a5d79d8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18266)

  decomposes top and bottom values of perspective projection with angle values with a left-hand coordinate system and a clip-space of [0, 1]. y stands for y axis (top / bottom axis)

  **Call shape [`glm_persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18266):**

  ```lm2
  math\linear\cglm\persp_decomp_y_lh_zo(input_proj input_top input_bottom)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_lh_zo.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-318)

  Source: [persp_lh_zo.h:306](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L306) · [persp_lh_zo.h:318](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L318)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2264562e13001527).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18275)

  decomposes top and bottom values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. y stands for y axis (top / bottom axis)

  **Call shape [`glm_persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18275):**

  ```lm2
  math\linear\cglm\persp_decomp_y_rh_no(input_proj input_top input_bottom)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_rh_no.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-324)

  Source: [persp_rh_no.h:312](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L312) · [persp_rh_no.h:324](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L324)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0b79daab582a304d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18284)

  decomposes top and bottom values of perspective projection with angle values with a right-hand coordinate system and a clip-space of [0, 1]. y stands for y axis (top / bottom axis)

  **Call shape [`glm_persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18284):**

  ```lm2
  math\linear\cglm\persp_decomp_y_rh_zo(input_proj input_top input_bottom)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_rh_zo.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-319)

  Source: [persp_rh_zo.h:307](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L307) · [persp_rh_zo.h:319](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L319)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2e6c05be71ac3a5c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_z`](../../docs/core_catalog/bindings/math.lm2#L18164)

  decomposes near and far values of perspective projection. z stands for z axis (near / far axis)

  **Call shape [`glm_persp_decomp_z`](../../docs/core_catalog/bindings/math.lm2#L18164):**

  ```lm2
  math\linear\cglm\persp_decomp_z(input_proj input_nearZ input_farZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cam.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-557)

  Source: [cam.h:547](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L547) · [cam.h:557](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L557)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_01f4877c4b967757).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18173)

  decomposes near and far values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. z stands for z axis (near / far axis)

  **Call shape [`glm_persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18173):**

  ```lm2
  math\linear\cglm\persp_decomp_z_lh_no(input_proj input_nearZ input_farZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_lh_no.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-350)

  Source: [persp_lh_no.h:338](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L338) · [persp_lh_no.h:350](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L350)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3ba10b23158103b9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18182)

  decomposes near and far values of perspective projection with angle values with a left-hand coordinate system and a clip-space of [0, 1]. z stands for z axis (near / far axis)

  **Call shape [`glm_persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18182):**

  ```lm2
  math\linear\cglm\persp_decomp_z_lh_zo(input_proj input_nearZ input_farZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_lh_zo.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-343)

  Source: [persp_lh_zo.h:331](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L331) · [persp_lh_zo.h:343](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L343)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7b964ce83fafe020).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18191)

  decomposes near and far values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. z stands for z axis (near / far axis)

  **Call shape [`glm_persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18191):**

  ```lm2
  math\linear\cglm\persp_decomp_z_rh_no(input_proj input_nearZ input_farZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_rh_no.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-350)

  Source: [persp_rh_no.h:338](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L338) · [persp_rh_no.h:350](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L350)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2bc57f4d11723206).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18200)

  decomposes near and far values of perspective projection with angle values with a right-hand coordinate system and a clip-space of [0, 1]. z stands for z axis (near / far axis)

  **Call shape [`glm_persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18200):**

  ```lm2
  math\linear\cglm\persp_decomp_z_rh_zo(input_proj input_nearZ input_farZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_rh_zo.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-345)

  Source: [persp_rh_zo.h:333](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L333) · [persp_rh_zo.h:345](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L345)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_073ccc7a9c527c90).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decompv`](../../docs/core_catalog/bindings/math.lm2#L17757)

  decomposes frustum values of perspective projection. this makes easy to get all values at once

  **Call shape [`glm_persp_decompv`](../../docs/core_catalog/bindings/math.lm2#L17757):**

  ```lm2
  math\linear\cglm\persp_decompv(input_proj input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cam.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-487)

  Source: [cam.h:478](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L478) · [cam.h:487](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L487)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5492bf7b5717afdd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decompv_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17765)

  decomposes frustum values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. this makes easy to get all values at once

  **Call shape [`glm_persp_decompv_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17765):**

  ```lm2
  math\linear\cglm\persp_decompv_lh_no(input_proj input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_lh_no.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-281)

  Source: [persp_lh_no.h:270](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L270) · [persp_lh_no.h:281](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L281)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2ae1dcc7e21b95ad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decompv_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17773)

  decomposes frustum values of perspective projection with angle values with a left-hand coordinate system and a clip-space of [0, 1]. this makes easy to get all values at once

  **Call shape [`glm_persp_decompv_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17773):**

  ```lm2
  math\linear\cglm\persp_decompv_lh_zo(input_proj input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_lh_zo.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-278)

  Source: [persp_lh_zo.h:267](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L267) · [persp_lh_zo.h:278](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L278)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_398ae00b3a4633a8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decompv_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17781)

  decomposes frustum values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. this makes easy to get all values at once

  **Call shape [`glm_persp_decompv_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17781):**

  ```lm2
  math\linear\cglm\persp_decompv_rh_no(input_proj input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_rh_no.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-281)

  Source: [persp_rh_no.h:270](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L270) · [persp_rh_no.h:281](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L281)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_eeabcc36ea8c5b8a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decompv_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17789)

  decomposes frustum values of perspective projection with angle values with a right-hand coordinate system and a clip-space of [0, 1]. this makes easy to get all values at once

  **Call shape [`glm_persp_decompv_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17789):**

  ```lm2
  math\linear\cglm\persp_decompv_rh_zo(input_proj input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_rh_zo.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-278)

  Source: [persp_rh_zo.h:267](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L267) · [persp_rh_zo.h:278](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L278)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_99f1ee088b44d589).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_fovy`](../../docs/core_catalog/bindings/math.lm2#L13305)

  returns field of view angle along the Y-axis (in radians)

  **Call shape [`glm_persp_fovy`](../../docs/core_catalog/bindings/math.lm2#L13305):**

  ```lm2
  math\linear\cglm\persp_fovy(input_proj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp.h&lang=en#line-33)

  Source: [persp.h:23](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp.h#L23) · [persp.h:33](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8f24841ef5aaf1b9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_fovy_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13312)

  returns field of view angle along the Y-axis (in radians) with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_persp_fovy_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13312):**

  ```lm2
  math\linear\cglm\persp_fovy_lh_no(input_proj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_lh_no.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-426)

  Source: [persp_lh_no.h:415](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L415) · [persp_lh_no.h:426](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L426)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_386d98dda3b42c53).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_fovy_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13319)

  returns field of view angle along the Y-axis (in radians) with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_persp_fovy_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13319):**

  ```lm2
  math\linear\cglm\persp_fovy_lh_zo(input_proj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_lh_zo.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-419)

  Source: [persp_lh_zo.h:408](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L408) · [persp_lh_zo.h:419](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L419)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f2d24c4abe3000bf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_fovy_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13326)

  returns field of view angle along the Y-axis (in radians) with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_persp_fovy_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13326):**

  ```lm2
  math\linear\cglm\persp_fovy_rh_no(input_proj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_rh_no.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-426)

  Source: [persp_rh_no.h:415](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L415) · [persp_rh_no.h:426](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L426)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b6c328f50e3318fa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_fovy_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13333)

  returns field of view angle along the Y-axis (in radians) with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_persp_fovy_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13333):**

  ```lm2
  math\linear\cglm\persp_fovy_rh_zo(input_proj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_rh_zo.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-421)

  Source: [persp_rh_zo.h:410](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L410) · [persp_rh_zo.h:421](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L421)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_74f34930d9aae3f3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_sizes`](../../docs/core_catalog/bindings/math.lm2#L18543)

  returns sizes of near and far planes of perspective projection

  **Call shape [`glm_persp_sizes`](../../docs/core_catalog/bindings/math.lm2#L18543):**

  ```lm2
  math\linear\cglm\persp_sizes(input_proj input_fovy input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cam.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-618)

  Source: [cam.h:609](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L609) · [cam.h:618](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/cam.h#L618)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c714d345ca6470db).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_sizes_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18552)

  returns sizes of near and far planes of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_persp_sizes_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18552):**

  ```lm2
  math\linear\cglm\persp_sizes_lh_no(input_proj input_fovy input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_lh_no.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-401)

  Source: [persp_lh_no.h:390](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L390) · [persp_lh_no.h:401](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_no.h#L401)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c6632b28d3138d4b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_sizes_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18561)

  returns sizes of near and far planes of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_persp_sizes_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18561):**

  ```lm2
  math\linear\cglm\persp_sizes_lh_zo(input_proj input_fovy input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_lh_zo.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-394)

  Source: [persp_lh_zo.h:383](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L383) · [persp_lh_zo.h:394](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_lh_zo.h#L394)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_85b979a5cdb27c17).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_sizes_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18570)

  returns sizes of near and far planes of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_persp_sizes_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18570):**

  ```lm2
  math\linear\cglm\persp_sizes_rh_no(input_proj input_fovy input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_rh_no.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-401)

  Source: [persp_rh_no.h:390](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L390) · [persp_rh_no.h:401](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_no.h#L401)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c19e6f1dfbff8ca7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_sizes_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18579)

  returns sizes of near and far planes of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_persp_sizes_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18579):**

  ```lm2
  math\linear\cglm\persp_sizes_rh_zo(input_proj input_fovy input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [persp_rh_zo.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-396)

  Source: [persp_rh_zo.h:385](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L385) · [persp_rh_zo.h:396](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/persp_rh_zo.h#L396)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e6c8e025850d8495).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_aspect`](../../docs/core_catalog/bindings/math.lm2#L13224)

  **Call shape [`glmc_persp_aspect`](../../docs/core_catalog/bindings/math.lm2#L13224):**

  ```lm2
  math\linear\cglm\glmc_persp_aspect(input_proj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cam.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-175)

  Source: [cam.h:132](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L132) · [cam.c:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_aa7ad9cee9b78bcc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_aspect_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13229)

  **Call shape [`glmc_persp_aspect_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13229):**

  ```lm2
  math\linear\cglm\glmc_persp_aspect_lh_no(input_proj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_lh_no.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-114)

  Source: [persp_lh_no.h:86](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_no.h#L86) · [persp_lh_no.c:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_no.c#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e5ca87aa9e75aca9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_aspect_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13234)

  **Call shape [`glmc_persp_aspect_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13234):**

  ```lm2
  math\linear\cglm\glmc_persp_aspect_lh_zo(input_proj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_lh_zo.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-114)

  Source: [persp_lh_zo.h:86](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_zo.h#L86) · [persp_lh_zo.c:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_zo.c#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ee80db376f5c22e6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_aspect_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13239)

  **Call shape [`glmc_persp_aspect_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13239):**

  ```lm2
  math\linear\cglm\glmc_persp_aspect_rh_no(input_proj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_rh_no.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-114)

  Source: [persp_rh_no.h:86](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_no.h#L86) · [persp_rh_no.c:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_no.c#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_62ddf01de14f30e5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_aspect_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13244)

  **Call shape [`glmc_persp_aspect_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13244):**

  ```lm2
  math\linear\cglm\glmc_persp_aspect_rh_zo(input_proj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_rh_zo.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-114)

  Source: [persp_rh_zo.h:86](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_zo.h#L86) · [persp_rh_zo.c:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_zo.c#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0f3d0dc8df28942f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp`](../../docs/core_catalog/bindings/math.lm2#L18305)

  **Call shape [`glmc_persp_decomp`](../../docs/core_catalog/bindings/math.lm2#L18305):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cam.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-115)

  Source: [cam.h:88](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L88) · [cam.c:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L115)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6cb8d53e5a06e3a6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_far`](../../docs/core_catalog/bindings/math.lm2#L17901)

  **Call shape [`glmc_persp_decomp_far`](../../docs/core_catalog/bindings/math.lm2#L17901):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_far(input_proj input_farZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cam.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-157)

  Source: [cam.h:120](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L120) · [cam.c:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L157)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b192a63460cdabe6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17907)

  **Call shape [`glmc_persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17907):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_far_lh_no(input_proj input_farZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_lh_no.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-90)

  Source: [persp_lh_no.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_no.h#L70) · [persp_lh_no.c:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_no.c#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2b2735501018fcfd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17913)

  **Call shape [`glmc_persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17913):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_far_lh_zo(input_proj input_farZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_lh_zo.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-90)

  Source: [persp_lh_zo.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_zo.h#L70) · [persp_lh_zo.c:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_zo.c#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_af08a9f8fddc6822).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17919)

  **Call shape [`glmc_persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17919):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_far_rh_no(input_proj input_farZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_rh_no.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-90)

  Source: [persp_rh_no.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_no.h#L70) · [persp_rh_no.c:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_no.c#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_87f2a9faa1c3b698).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17925)

  **Call shape [`glmc_persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17925):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_far_rh_zo(input_proj input_farZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_rh_zo.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-90)

  Source: [persp_rh_zo.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_zo.h#L70) · [persp_rh_zo.c:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_zo.c#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ee943502e2167a17).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18316)

  **Call shape [`glmc_persp_decomp_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18316):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_lh_no(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_lh_no.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-51)

  Source: [persp_lh_no.h:41](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_no.h#L41) · [persp_lh_no.c:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_no.c#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_58d785af761b6ee1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18327)

  **Call shape [`glmc_persp_decomp_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18327):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_lh_zo(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_lh_zo.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-51)

  Source: [persp_lh_zo.h:41](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_zo.h#L41) · [persp_lh_zo.c:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_zo.c#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_58263120bfdcdeb9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_near`](../../docs/core_catalog/bindings/math.lm2#L17972)

  **Call shape [`glmc_persp_decomp_near`](../../docs/core_catalog/bindings/math.lm2#L17972):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_near(input_proj input_nearZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cam.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-163)

  Source: [cam.h:124](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L124) · [cam.c:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L163)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_96f0ae5df0396c7e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17978)

  **Call shape [`glmc_persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17978):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_near_lh_no(input_proj input_nearZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_lh_no.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-96)

  Source: [persp_lh_no.h:74](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_no.h#L74) · [persp_lh_no.c:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_no.c#L96)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6417a1a299655a5d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17984)

  **Call shape [`glmc_persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17984):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_near_lh_zo(input_proj input_nearZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_lh_zo.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-96)

  Source: [persp_lh_zo.h:74](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_zo.h#L74) · [persp_lh_zo.c:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_zo.c#L96)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_797536470fae2a0e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17990)

  **Call shape [`glmc_persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17990):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_near_rh_no(input_proj input_nearZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_rh_no.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-96)

  Source: [persp_rh_no.h:74](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_no.h#L74) · [persp_rh_no.c:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_no.c#L96)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a07f1b5bb09b2f37).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17996)

  **Call shape [`glmc_persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17996):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_near_rh_zo(input_proj input_nearZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_rh_zo.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-96)

  Source: [persp_rh_zo.h:74](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_zo.h#L74) · [persp_rh_zo.c:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_zo.c#L96)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9a6caad036a6391f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18338)

  **Call shape [`glmc_persp_decomp_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18338):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_rh_no(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_rh_no.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-51)

  Source: [persp_rh_no.h:41](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_no.h#L41) · [persp_rh_no.c:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_no.c#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4d83be62c5e94f65).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18349)

  **Call shape [`glmc_persp_decomp_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18349):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_rh_zo(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_rh_zo.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-51)

  Source: [persp_rh_zo.h:41](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_zo.h#L41) · [persp_rh_zo.c:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_zo.c#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_33d8efaaba85e9a7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_x`](../../docs/core_catalog/bindings/math.lm2#L18046)

  **Call shape [`glmc_persp_decomp_x`](../../docs/core_catalog/bindings/math.lm2#L18046):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_x(input_proj input_left input_right)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cam.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-133)

  Source: [cam.h:102](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L102) · [cam.c:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L133)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d3d1aa3769bb286f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18053)

  **Call shape [`glmc_persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18053):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_x_lh_no(input_proj input_left input_right)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_lh_no.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-66)

  Source: [persp_lh_no.h:52](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_no.h#L52) · [persp_lh_no.c:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_no.c#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_268cf4ae4a00572d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18060)

  **Call shape [`glmc_persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18060):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_x_lh_zo(input_proj input_left input_right)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_lh_zo.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-66)

  Source: [persp_lh_zo.h:52](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_zo.h#L52) · [persp_lh_zo.c:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_zo.c#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e2c25b736358b783).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18067)

  **Call shape [`glmc_persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18067):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_x_rh_no(input_proj input_left input_right)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_rh_no.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-66)

  Source: [persp_rh_no.h:52](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_no.h#L52) · [persp_rh_no.c:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_no.c#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f4ea809623282189).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18074)

  **Call shape [`glmc_persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18074):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_x_rh_zo(input_proj input_left input_right)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_rh_zo.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-66)

  Source: [persp_rh_zo.h:52](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_zo.h#L52) · [persp_rh_zo.c:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_zo.c#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cba00fcb1c58fada).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_y`](../../docs/core_catalog/bindings/math.lm2#L18212)

  **Call shape [`glmc_persp_decomp_y`](../../docs/core_catalog/bindings/math.lm2#L18212):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_y(input_proj input_top input_bottom)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cam.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-141)

  Source: [cam.h:108](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L108) · [cam.c:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L141)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_06f06110195b8425).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18219)

  **Call shape [`glmc_persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18219):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_y_lh_no(input_proj input_top input_bottom)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_lh_no.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-74)

  Source: [persp_lh_no.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_no.h#L58) · [persp_lh_no.c:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_no.c#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9abdb0fa3b82985a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18226)

  **Call shape [`glmc_persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18226):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_y_lh_zo(input_proj input_top input_bottom)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_lh_zo.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-74)

  Source: [persp_lh_zo.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_zo.h#L58) · [persp_lh_zo.c:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_zo.c#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e8e05ab67a344204).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18233)

  **Call shape [`glmc_persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18233):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_y_rh_no(input_proj input_top input_bottom)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_rh_no.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-74)

  Source: [persp_rh_no.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_no.h#L58) · [persp_rh_no.c:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_no.c#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_28d50dabc324742c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18240)

  **Call shape [`glmc_persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18240):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_y_rh_zo(input_proj input_top input_bottom)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_rh_zo.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-74)

  Source: [persp_rh_zo.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_zo.h#L58) · [persp_rh_zo.c:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_zo.c#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_407a303446be4c44).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_z`](../../docs/core_catalog/bindings/math.lm2#L18128)

  **Call shape [`glmc_persp_decomp_z`](../../docs/core_catalog/bindings/math.lm2#L18128):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_z(input_proj input_nearZ input_farZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cam.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-149)

  Source: [cam.h:114](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L114) · [cam.c:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L149)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3f6597dfdec7c87b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18135)

  **Call shape [`glmc_persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18135):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_z_lh_no(input_proj input_nearZ input_farZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_lh_no.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-82)

  Source: [persp_lh_no.h:64](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_no.h#L64) · [persp_lh_no.c:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_no.c#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_106087bb9c42b7ee).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18142)

  **Call shape [`glmc_persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18142):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_z_lh_zo(input_proj input_nearZ input_farZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_lh_zo.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-82)

  Source: [persp_lh_zo.h:64](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_zo.h#L64) · [persp_lh_zo.c:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_zo.c#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5421415b49d247c5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18149)

  **Call shape [`glmc_persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18149):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_z_rh_no(input_proj input_nearZ input_farZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_rh_no.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-82)

  Source: [persp_rh_no.h:64](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_no.h#L64) · [persp_rh_no.c:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_no.c#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c9af5c2f93812d34).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18156)

  **Call shape [`glmc_persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18156):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_z_rh_zo(input_proj input_nearZ input_farZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_rh_zo.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-82)

  Source: [persp_rh_zo.h:64](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_zo.h#L64) · [persp_rh_zo.c:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_zo.c#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_605a0f13b7b9ee60).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decompv`](../../docs/core_catalog/bindings/math.lm2#L17726)

  **Call shape [`glmc_persp_decompv`](../../docs/core_catalog/bindings/math.lm2#L17726):**

  ```lm2
  math\linear\cglm\glmc_persp_decompv(input_proj input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cam.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-127)

  Source: [cam.h:98](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L98) · [cam.c:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_20e203d607945ee2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decompv_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17732)

  **Call shape [`glmc_persp_decompv_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17732):**

  ```lm2
  math\linear\cglm\glmc_persp_decompv_lh_no(input_proj input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_lh_no.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-60)

  Source: [persp_lh_no.h:48](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_no.h#L48) · [persp_lh_no.c:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_no.c#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_749e96f47b54a78a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decompv_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17738)

  **Call shape [`glmc_persp_decompv_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17738):**

  ```lm2
  math\linear\cglm\glmc_persp_decompv_lh_zo(input_proj input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_lh_zo.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-60)

  Source: [persp_lh_zo.h:48](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_zo.h#L48) · [persp_lh_zo.c:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_zo.c#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9c41b8b0210d4db6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decompv_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17744)

  **Call shape [`glmc_persp_decompv_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17744):**

  ```lm2
  math\linear\cglm\glmc_persp_decompv_rh_no(input_proj input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_rh_no.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-60)

  Source: [persp_rh_no.h:48](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_no.h#L48) · [persp_rh_no.c:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_no.c#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b440d91077eaee9f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decompv_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17750)

  **Call shape [`glmc_persp_decompv_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17750):**

  ```lm2
  math\linear\cglm\glmc_persp_decompv_rh_zo(input_proj input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_rh_zo.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-60)

  Source: [persp_rh_zo.h:48](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_zo.h#L48) · [persp_rh_zo.c:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_zo.c#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b314382b0a4938b7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_fovy`](../../docs/core_catalog/bindings/math.lm2#L13249)

  **Call shape [`glmc_persp_fovy`](../../docs/core_catalog/bindings/math.lm2#L13249):**

  ```lm2
  math\linear\cglm\glmc_persp_fovy(input_proj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cam.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-169)

  Source: [cam.h:128](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L128) · [cam.c:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L169)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_13d0411901241939).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_fovy_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13254)

  **Call shape [`glmc_persp_fovy_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13254):**

  ```lm2
  math\linear\cglm\glmc_persp_fovy_lh_no(input_proj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_lh_no.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-108)

  Source: [persp_lh_no.h:82](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_no.h#L82) · [persp_lh_no.c:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_no.c#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5c7c3e9b277062d6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_fovy_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13259)

  **Call shape [`glmc_persp_fovy_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13259):**

  ```lm2
  math\linear\cglm\glmc_persp_fovy_lh_zo(input_proj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_lh_zo.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-108)

  Source: [persp_lh_zo.h:82](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_zo.h#L82) · [persp_lh_zo.c:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_zo.c#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0e923376086f04ea).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_fovy_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13264)

  **Call shape [`glmc_persp_fovy_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13264):**

  ```lm2
  math\linear\cglm\glmc_persp_fovy_rh_no(input_proj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_rh_no.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-108)

  Source: [persp_rh_no.h:82](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_no.h#L82) · [persp_rh_no.c:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_no.c#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_75380f36c7e3cee9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_fovy_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13269)

  **Call shape [`glmc_persp_fovy_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13269):**

  ```lm2
  math\linear\cglm\glmc_persp_fovy_rh_zo(input_proj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_rh_zo.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-108)

  Source: [persp_rh_zo.h:82](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_zo.h#L82) · [persp_rh_zo.c:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_zo.c#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5a51c4eacd46db29).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_sizes`](../../docs/core_catalog/bindings/math.lm2#L18507)

  **Call shape [`glmc_persp_sizes`](../../docs/core_catalog/bindings/math.lm2#L18507):**

  ```lm2
  math\linear\cglm\glmc_persp_sizes(input_proj input_fovy input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cam.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-181)

  Source: [cam.h:136](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/cam.h#L136) · [cam.c:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/cam.c#L181)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e4cf1e9c6c56ba2d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_sizes_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18514)

  **Call shape [`glmc_persp_sizes_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18514):**

  ```lm2
  math\linear\cglm\glmc_persp_sizes_lh_no(input_proj input_fovy input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_lh_no.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-102)

  Source: [persp_lh_no.h:78](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_no.h#L78) · [persp_lh_no.c:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_no.c#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_df693b61582f5025).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_sizes_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18521)

  **Call shape [`glmc_persp_sizes_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18521):**

  ```lm2
  math\linear\cglm\glmc_persp_sizes_lh_zo(input_proj input_fovy input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_lh_zo.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-102)

  Source: [persp_lh_zo.h:78](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_lh_zo.h#L78) · [persp_lh_zo.c:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_lh_zo.c#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f05a1a27100ec86b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_sizes_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18528)

  **Call shape [`glmc_persp_sizes_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18528):**

  ```lm2
  math\linear\cglm\glmc_persp_sizes_rh_no(input_proj input_fovy input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_rh_no.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-102)

  Source: [persp_rh_no.h:78](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_no.h#L78) · [persp_rh_no.c:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_no.c#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4bf6ecc81d0e47f7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_sizes_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18535)

  **Call shape [`glmc_persp_sizes_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18535):**

  ```lm2
  math\linear\cglm\glmc_persp_sizes_rh_zo(input_proj input_fovy input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [persp_rh_zo.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-102)

  Source: [persp_rh_zo.h:78](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/persp_rh_zo.h#L78) · [persp_rh_zo.c:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/persp_rh_zo.c#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0b076ed879eb2320).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

<a id="family-project"></a>
### Coordinate conversion

| Arguments | Meaning and use |
| --- | --- |
| `pos`, `v` | Three-component point: object coordinates for `project`, window coordinates for `unproject`. |
| `m`, `invMat` | 4 × 4 transform; `invMat` is already inverted. |
| `vp` | Viewport `[x, y, width, height]`. |
| `dest` | Transformed coordinates; `glms_*` returns them by value. |

- [`math\linear\project`](../../docs/core_catalog/bindings/math.lm2#L21999)

  map object coordinates to window coordinates

  **Call shape [`glm_project`](../../docs/core_catalog/bindings/math.lm2#L21999):**

  ```lm2
  math\linear\cglm\project(input_pos input_m input_vp input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [project.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=en#line-109)

  Source: [project.h:95](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/project.h#L95) · [project.h:109](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/project.h#L109)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_183565c8c63aed11).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\project_no`](../../docs/core_catalog/bindings/math.lm2#L22008)

  map object coordinates to window coordinates

  **Call shape [`glm_project_no`](../../docs/core_catalog/bindings/math.lm2#L22008):**

  ```lm2
  math\linear\cglm\project_no(input_pos input_m input_vp input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [project_no.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_no.h&lang=en#line-71)

  Source: [project_no.h:57](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/project_no.h#L57) · [project_no.h:71](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/project_no.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_230a55218a272d8d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\project_z`](../../docs/core_catalog/bindings/math.lm2#L21878)

  map object's z coordinate to window coordinates

  **Result:** projected z coordinate

  **Call shape [`glm_project_z`](../../docs/core_catalog/bindings/math.lm2#L21878):**

  ```lm2
  math\linear\cglm\project_z(input_v input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [project.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=en#line-131)

  Source: [project.h:117](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/project.h#L117) · [project.h:131](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/project.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e7b934b3f2519d6d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\project_z_no`](../../docs/core_catalog/bindings/math.lm2#L21886)

  map object's z coordinate to window coordinates

  **Result:** projected z coordinate

  **Call shape [`glm_project_z_no`](../../docs/core_catalog/bindings/math.lm2#L21886):**

  ```lm2
  math\linear\cglm\project_z_no(input_v input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [project_no.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_no.h&lang=en#line-100)

  Source: [project_no.h:86](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/project_no.h#L86) · [project_no.h:100](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/project_no.h#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5a1cb0e02f1ff8b6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\project_z_zo`](../../docs/core_catalog/bindings/math.lm2#L21894)

  map object's z coordinate to window coordinates

  **Result:** projected z coordinate

  **Call shape [`glm_project_z_zo`](../../docs/core_catalog/bindings/math.lm2#L21894):**

  ```lm2
  math\linear\cglm\project_z_zo(input_v input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [project_zo.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_zo.h&lang=en#line-102)

  Source: [project_zo.h:88](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/project_zo.h#L88) · [project_zo.h:102](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/project_zo.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_66e1f3583cc16c29).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\project_zo`](../../docs/core_catalog/bindings/math.lm2#L22017)

  map object coordinates to window coordinates

  **Call shape [`glm_project_zo`](../../docs/core_catalog/bindings/math.lm2#L22017):**

  ```lm2
  math\linear\cglm\project_zo(input_pos input_m input_vp input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [project_zo.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_zo.h&lang=en#line-71)

  Source: [project_zo.h:57](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/project_zo.h#L57) · [project_zo.h:71](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/project_zo.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2aab7c6d9b0e6c78).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\unproject`](../../docs/core_catalog/bindings/math.lm2#L22026)

  maps the specified viewport coordinates into specified space [1] the matrix should contain projection matrix.

  **Call shape [`glm_unproject`](../../docs/core_catalog/bindings/math.lm2#L22026):**

  ```lm2
  math\linear\cglm\unproject(input_pos input_m input_vp input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [project.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=en#line-89)

  Source: [project.h:63](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/project.h#L63) · [project.h:89](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/project.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9f01cfecb13423a7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\unprojecti`](../../docs/core_catalog/bindings/math.lm2#L21934)

  maps the specified viewport coordinates into specified space [1] the matrix should contain projection matrix.

  **Call shape [`glm_unprojecti`](../../docs/core_catalog/bindings/math.lm2#L21934):**

  ```lm2
  math\linear\cglm\unprojecti(input_pos input_invMat input_vp input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [project.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=en#line-55)

  Source: [project.h:27](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/project.h#L27) · [project.h:55](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/project.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_160fee9353bf789c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\unprojecti_no`](../../docs/core_catalog/bindings/math.lm2#L21943)

  maps the specified viewport coordinates into specified space [1] the matrix should contain projection matrix.

  **Call shape [`glm_unprojecti_no`](../../docs/core_catalog/bindings/math.lm2#L21943):**

  ```lm2
  math\linear\cglm\unprojecti_no(input_pos input_invMat input_vp input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [project_no.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_no.h&lang=en#line-44)

  Source: [project_no.h:16](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/project_no.h#L16) · [project_no.h:44](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/project_no.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9338f4e61c9e9b47).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\unprojecti_zo`](../../docs/core_catalog/bindings/math.lm2#L21952)

  maps the specified viewport coordinates into specified space [1] the matrix should contain projection matrix.

  **Call shape [`glm_unprojecti_zo`](../../docs/core_catalog/bindings/math.lm2#L21952):**

  ```lm2
  math\linear\cglm\unprojecti_zo(input_pos input_invMat input_vp input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [project_zo.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_zo.h&lang=en#line-44)

  Source: [project_zo.h:16](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/project_zo.h#L16) · [project_zo.h:44](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/clipspace/project_zo.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c967b46159212d03).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_project`](../../docs/core_catalog/bindings/math.lm2#L21966)

  **Call shape [`glmc_project`](../../docs/core_catalog/bindings/math.lm2#L21966):**

  ```lm2
  math\linear\cglm\glmc_project(input_pos input_m input_vp input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [project.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fproject.c&lang=en#line-25)

  Source: [project.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/project.h#L26) · [project.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/project.c#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0e99ecb9f11f4c07).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_project_no`](../../docs/core_catalog/bindings/math.lm2#L21974)

  **Call shape [`glmc_project_no`](../../docs/core_catalog/bindings/math.lm2#L21974):**

  ```lm2
  math\linear\cglm\glmc_project_no(input_pos input_m input_vp input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [project_no.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_no.c&lang=en#line-19)

  Source: [project_no.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/project_no.h#L22) · [project_no.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/project_no.c#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_62b54576825777f7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_project_z`](../../docs/core_catalog/bindings/math.lm2#L21853)

  **Call shape [`glmc_project_z`](../../docs/core_catalog/bindings/math.lm2#L21853):**

  ```lm2
  math\linear\cglm\glmc_project_z(input_pos input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [project.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fproject.c&lang=en#line-31)

  Source: [project.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/project.h#L30) · [project.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/project.c#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e7a1c175459340c1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_project_z_no`](../../docs/core_catalog/bindings/math.lm2#L21859)

  **Call shape [`glmc_project_z_no`](../../docs/core_catalog/bindings/math.lm2#L21859):**

  ```lm2
  math\linear\cglm\glmc_project_z_no(input_pos input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [project_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_no.c&lang=en#line-25)

  Source: [project_no.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/project_no.h#L26) · [project_no.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/project_no.c#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4b7eb401ce302191).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_project_z_zo`](../../docs/core_catalog/bindings/math.lm2#L21865)

  **Call shape [`glmc_project_z_zo`](../../docs/core_catalog/bindings/math.lm2#L21865):**

  ```lm2
  math\linear\cglm\glmc_project_z_zo(input_pos input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [project_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_zo.c&lang=en#line-25)

  Source: [project_zo.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/project_zo.h#L26) · [project_zo.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/project_zo.c#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_97bef63ec98e47b0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_project_zo`](../../docs/core_catalog/bindings/math.lm2#L21982)

  **Call shape [`glmc_project_zo`](../../docs/core_catalog/bindings/math.lm2#L21982):**

  ```lm2
  math\linear\cglm\glmc_project_zo(input_pos input_m input_vp input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [project_zo.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_zo.c&lang=en#line-19)

  Source: [project_zo.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/project_zo.h#L22) · [project_zo.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/project_zo.c#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_688c8668beb3df89).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_unproject`](../../docs/core_catalog/bindings/math.lm2#L21990)

  **Call shape [`glmc_unproject`](../../docs/core_catalog/bindings/math.lm2#L21990):**

  ```lm2
  math\linear\cglm\glmc_unproject(input_pos input_m input_vp input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [project.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fproject.c&lang=en#line-19)

  Source: [project.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/project.h#L22) · [project.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/project.c#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_74480b0dd0f85e38).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_unprojecti`](../../docs/core_catalog/bindings/math.lm2#L21909)

  **Call shape [`glmc_unprojecti`](../../docs/core_catalog/bindings/math.lm2#L21909):**

  ```lm2
  math\linear\cglm\glmc_unprojecti(input_pos input_invMat input_vp input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [project.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fproject.c&lang=en#line-13)

  Source: [project.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/project.h#L18) · [project.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/project.c#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bc471cf25e5e9877).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_unprojecti_no`](../../docs/core_catalog/bindings/math.lm2#L21917)

  **Call shape [`glmc_unprojecti_no`](../../docs/core_catalog/bindings/math.lm2#L21917):**

  ```lm2
  math\linear\cglm\glmc_unprojecti_no(input_pos input_invMat input_vp input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [project_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_no.c&lang=en#line-13)

  Source: [project_no.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/project_no.h#L18) · [project_no.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/project_no.c#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_123af4bd2580fe54).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_unprojecti_zo`](../../docs/core_catalog/bindings/math.lm2#L21925)

  **Call shape [`glmc_unprojecti_zo`](../../docs/core_catalog/bindings/math.lm2#L21925):**

  ```lm2
  math\linear\cglm\glmc_unprojecti_zo(input_pos input_invMat input_vp input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [project_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_zo.c&lang=en#line-13)

  Source: [project_zo.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/clipspace/project_zo.h#L18) · [project_zo.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/clipspace/project_zo.c#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b73cd4f5f9408a63).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
