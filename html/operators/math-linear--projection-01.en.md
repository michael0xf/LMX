# Cameras and projections — 1

Cameras and projections — the cglm library.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\linear`.

A view matrix defines the camera placement; a projection matrix maps camera space to clip space. The `lh` and `rh` suffixes select left- and right-handed coordinates; `zo` and `no` select depth ranges `[0, 1]` and `[-1, 1]`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lm2) · [Example](../../docs/core_catalog/bindings/help/extras_cglm.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8999) | Vectors, matrices, quaternions and graphics transforms. |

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

- [`math\linear\aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L21222)

  check if AABB intersects with frustum planes

  **Call shape [`glm_aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L21222):**

  ```lm2
  math\linear\cglm\aabb_frustum(input_box input_planes)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this could be useful for frustum culling using AABB.

  OPTIMIZATION HINT:
  if planes order is similar to LEFT, RIGHT, BOTTOM, TOP, NEAR, FAR
  then this method should run even faster because it would only use two
  planes if object is not inside the two planes
  fortunately cglm extracts planes as this order! just pass what you got!

  </details>

  **Implementation in header:** [box.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-136) · [LMX adapter: math.lm2:21214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21214)

  Source: [box.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-120) · [LMX adapter: math.lm2:21214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21214) · [box.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-136) · [LMX adapter: math.lm2:21214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21214)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d8f3ad8110823e84).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\frustum`](../../docs/core_catalog/bindings/math.lm2#L13854)

  set up perspective projection matrix

  **Call shape [`glm_frustum`](../../docs/core_catalog/bindings/math.lm2#L13854):**

  ```lm2
  math\linear\cglm\frustum(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Implementation in header:** [cam.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-107) · [LMX adapter: math.lm2:13837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13837)

  Source: [cam.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-94) · [LMX adapter: math.lm2:13837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13837) · [cam.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-107) · [LMX adapter: math.lm2:13837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13837)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ac22bf1b147665fe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\frustum_box`](../../docs/core_catalog/bindings/math.lm2#L23415)

  finds bounding box of frustum relative to given matrix e.g. view mat

  **Call shape [`glm_frustum_box`](../../docs/core_catalog/bindings/math.lm2#L23415):**

  ```lm2
  math\linear\cglm\frustum_box(input_corners input_m input_box)
  ```

  **Implementation in header:** [frustum.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=en#line-185) · [LMX adapter: math.lm2:23406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23406)

  Source: [frustum.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=en#line-176) · [LMX adapter: math.lm2:23406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23406) · [frustum.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=en#line-185) · [LMX adapter: math.lm2:23406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23406)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d5f52dd163d0b847).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\frustum_center`](../../docs/core_catalog/bindings/math.lm2#L23434)

  finds center of view frustum

  **Call shape [`glm_frustum_center`](../../docs/core_catalog/bindings/math.lm2#L23434):**

  ```lm2
  math\linear\cglm\frustum_center(input_corners input_dest)
  ```

  **Implementation in header:** [frustum.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=en#line-160) · [LMX adapter: math.lm2:23427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23427)

  Source: [frustum.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=en#line-152) · [LMX adapter: math.lm2:23427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23427) · [frustum.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=en#line-160) · [LMX adapter: math.lm2:23427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23427)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b35fa9020eaebc03).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L18879)

  extracts view frustum corners using clip-space coordinates

  **Call shape [`glm_frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L18879):**

  ```lm2
  math\linear\cglm\frustum_corners(input_invMat input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  corners' space:
  1- if m = invViewProj: World Space
  2- if m = invMVP:      Object Space

  You probably want to extract corners in world space so use invViewProj
  Computing invViewProj:
  glm_mat4_mul(proj, view, viewProj);
  ...
  glm_mat4_inv(viewProj, invViewProj);

  if you have a near coord at i index, you can get it's far coord by i + 4

  Find center coordinates:
  for (j = 0; j < 4; j++) {
  glm_vec3_center(corners[i], corners[i + 4], centerCorners[i]);
  }

  </details>

  **Implementation in header:** [frustum.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=en#line-117) · [LMX adapter: math.lm2:18872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18872)

  Source: [frustum.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=en#line-92) · [LMX adapter: math.lm2:18872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18872) · [frustum.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=en#line-117) · [LMX adapter: math.lm2:18872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18872)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_040d92d452dccbe4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L23393)

  finds planes corners which is between near and far planes (parallel)

  **Call shape [`glm_frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L23393):**

  ```lm2
  math\linear\cglm\frustum_corners_at(input_corners input_splitDist input_farDist input_planeCorners)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this will be helpful if you want to split a frustum e.g. CSM/PSSM. This will
  find planes' corners but you will need to one more plane.
  Actually you have it, it is near, far or created previously with this func ;)

  </details>

  **Implementation in header:** [frustum.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=en#line-223) · [LMX adapter: math.lm2:23382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23382)

  Source: [frustum.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=en#line-209) · [LMX adapter: math.lm2:23382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23382) · [frustum.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=en#line-223) · [LMX adapter: math.lm2:23382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23382)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8bc8345847424a56).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13866)

  set up perspective peprojection matrix with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13866):**

  ```lm2
  math\linear\cglm\frustum_lh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Implementation in header:** [persp_lh_no.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-72) · [LMX adapter: math.lm2:13837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13837)

  Source: [persp_lh_no.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-57) · [LMX adapter: math.lm2:13837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13837) · [persp_lh_no.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-72) · [LMX adapter: math.lm2:13837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13837)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4d5e6e87827a2946).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13878)

  set up perspective peprojection matrix with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13878):**

  ```lm2
  math\linear\cglm\frustum_lh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Implementation in header:** [persp_lh_zo.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-71) · [LMX adapter: math.lm2:13837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13837)

  Source: [persp_lh_zo.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-57) · [LMX adapter: math.lm2:13837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13837) · [persp_lh_zo.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-71) · [LMX adapter: math.lm2:13837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13837)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_732973e5b9786f0b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L18861)

  extracts view frustum planes

  **Call shape [`glm_frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L18861):**

  ```lm2
  math\linear\cglm\frustum_planes(input_m input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  planes' space:
  1- if m = proj:     View Space
  2- if m = viewProj: World Space
  3- if m = MVP:      Object Space

  You probably want to extract planes in world space so use viewProj as m
  Computing viewProj:
  glm_mat4_mul(proj, view, viewProj);

  Exracted planes order: [left, right, bottom, top, near, far]

  </details>

  **Implementation in header:** [frustum.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=en#line-72) · [LMX adapter: math.lm2:18854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18854)

  Source: [frustum.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=en#line-53) · [LMX adapter: math.lm2:18854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18854) · [frustum.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=en#line-72) · [LMX adapter: math.lm2:18854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18854)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_843dd914354301dd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13890)

  set up perspective peprojection matrix with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13890):**

  ```lm2
  math\linear\cglm\frustum_rh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Implementation in header:** [persp_rh_no.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-72) · [LMX adapter: math.lm2:13837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13837)

  Source: [persp_rh_no.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-57) · [LMX adapter: math.lm2:13837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13837) · [persp_rh_no.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-72) · [LMX adapter: math.lm2:13837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13837)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6ea71e90f9c76050).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13902)

  set up perspective peprojection matrix with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13902):**

  ```lm2
  math\linear\cglm\frustum_rh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Implementation in header:** [persp_rh_zo.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-71) · [LMX adapter: math.lm2:13837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13837)

  Source: [persp_rh_zo.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-57) · [LMX adapter: math.lm2:13837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13837) · [persp_rh_zo.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-71) · [LMX adapter: math.lm2:13837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13837)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ccc8316aa183c9ff).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_move_far`](../../docs/core_catalog/bindings/math.lm2#L17563)

  extend perspective projection matrix's far distance

  **Call shape [`glm_persp_move_far`](../../docs/core_catalog/bindings/math.lm2#L17563):**

  ```lm2
  math\linear\cglm\persp_move_far(input_proj input_deltaFar)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this function does not guarantee far >= near, be aware of that!

  </details>

  **Implementation in header:** [cam.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-314) · [LMX adapter: math.lm2:17526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17526)

  Source: [cam.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-304) · [LMX adapter: math.lm2:17526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17526) · [cam.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-314) · [LMX adapter: math.lm2:17526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17526)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_341aa9f3bead5391).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_move_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17571)

  extend perspective projection matrix's far distance with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_persp_move_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17571):**

  ```lm2
  math\linear\cglm\persp_move_far_lh_no(input_proj input_deltaFar)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this function does not guarantee far >= near, be aware of that!

  </details>

  **Implementation in header:** [persp_lh_no.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-213) · [LMX adapter: math.lm2:17526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17526)

  Source: [persp_lh_no.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-201) · [LMX adapter: math.lm2:17526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17526) · [persp_lh_no.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-213) · [LMX adapter: math.lm2:17526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17526)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_82337247923c953a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_move_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17579)

  extend perspective projection matrix's far distance with a left-hand coordinate system and a clip-space with depth values from zero to one.

  **Call shape [`glm_persp_move_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17579):**

  ```lm2
  math\linear\cglm\persp_move_far_lh_zo(input_proj input_deltaFar)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this function does not guarantee far >= near, be aware of that!

  </details>

  **Implementation in header:** [persp_lh_zo.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-165) · [LMX adapter: math.lm2:17526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17526)

  Source: [persp_lh_zo.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-153) · [LMX adapter: math.lm2:17526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17526) · [persp_lh_zo.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-165) · [LMX adapter: math.lm2:17526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17526)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_786df3d8fe20b7d8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_move_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17587)

  extend perspective projection matrix's far distance with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_persp_move_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17587):**

  ```lm2
  math\linear\cglm\persp_move_far_rh_no(input_proj input_deltaFar)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this function does not guarantee far >= near, be aware of that!

  </details>

  **Implementation in header:** [persp_rh_no.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-213) · [LMX adapter: math.lm2:17526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17526)

  Source: [persp_rh_no.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-201) · [LMX adapter: math.lm2:17526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17526) · [persp_rh_no.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-213) · [LMX adapter: math.lm2:17526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17526)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_57858236b6d9a642).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_move_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17595)

  extend perspective projection matrix's far distance with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_persp_move_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17595):**

  ```lm2
  math\linear\cglm\persp_move_far_rh_zo(input_proj input_deltaFar)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this function does not guarantee far >= near, be aware of that!

  </details>

  **Implementation in header:** [persp_rh_zo.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-210) · [LMX adapter: math.lm2:17526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17526)

  Source: [persp_rh_zo.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-199) · [LMX adapter: math.lm2:17526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17526) · [persp_rh_zo.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-210) · [LMX adapter: math.lm2:17526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17526)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7523249a534f1ad7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective`](../../docs/core_catalog/bindings/math.lm2#L14202)

  set up perspective projection matrix

  **Call shape [`glm_perspective`](../../docs/core_catalog/bindings/math.lm2#L14202):**

  ```lm2
  math\linear\cglm\perspective(input_fovy input_aspect input_nearZ input_farZ input_dest)
  ```

  **Implementation in header:** [cam.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-270) · [LMX adapter: math.lm2:14180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14180)

  Source: [cam.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-259) · [LMX adapter: math.lm2:14180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14180) · [cam.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-270) · [LMX adapter: math.lm2:14180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14180)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6545221e52f076ab).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_default`](../../docs/core_catalog/bindings/math.lm2#L14558)

  set up perspective projection matrix with default near/far and angle values

  **Call shape [`glm_perspective_default`](../../docs/core_catalog/bindings/math.lm2#L14558):**

  ```lm2
  math\linear\cglm\perspective_default(input_aspect input_dest)
  ```

  **Implementation in header:** [cam.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-335) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474)

  Source: [cam.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-326) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474) · [cam.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-335) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_21958ac5cf7302d2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_default_infinite`](../../docs/core_catalog/bindings/math.lm2#L14565)

  set up infinite perspective projection matrix with default near and angle values

  **Call shape [`glm_perspective_default_infinite`](../../docs/core_catalog/bindings/math.lm2#L14565):**

  ```lm2
  math\linear\cglm\perspective_default_infinite(input_aspect input_dest)
  ```

  **Implementation in header:** [cam.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-356) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474)

  Source: [cam.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-347) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474) · [cam.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-356) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c2881cd2f356dcf3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_default_infinite_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14573)

  set up infinite perspective projection matrix with default near and angle values with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_perspective_default_infinite_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14573):**

  ```lm2
  math\linear\cglm\perspective_default_infinite_lh_no(input_aspect input_dest)
  ```

  **Implementation in header:** [persp_lh_no.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-179) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474)

  Source: [persp_lh_no.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-169) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474) · [persp_lh_no.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-179) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f3665eea07e42a83).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_default_infinite_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14581)

  set up infinite perspective projection matrix with default near and angle values with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_perspective_default_infinite_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14581):**

  ```lm2
  math\linear\cglm\perspective_default_infinite_lh_zo(input_aspect input_dest)
  ```

  **Implementation in header:** [persp_lh_zo.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-203) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474)

  Source: [persp_lh_zo.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-193) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474) · [persp_lh_zo.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-203) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0d9b45be416e5240).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_default_infinite_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14589)

  set up infinite perspective projection matrix with default near and angle values with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_perspective_default_infinite_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14589):**

  ```lm2
  math\linear\cglm\perspective_default_infinite_rh_no(input_aspect input_dest)
  ```

  **Implementation in header:** [persp_rh_no.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-179) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474)

  Source: [persp_rh_no.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-169) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474) · [persp_rh_no.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-179) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4417c4fae0e99283).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_default_infinite_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14597)

  set up infinite perspective projection matrix with default near and angle values with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_perspective_default_infinite_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14597):**

  ```lm2
  math\linear\cglm\perspective_default_infinite_rh_zo(input_aspect input_dest)
  ```

  **Implementation in header:** [persp_rh_zo.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-177) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474)

  Source: [persp_rh_zo.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-167) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474) · [persp_rh_zo.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-177) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3e58f8b0028d1679).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14605)

  set up perspective projection matrix with default near/far and angle values with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_perspective_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14605):**

  ```lm2
  math\linear\cglm\perspective_default_lh_no(input_aspect input_dest)
  ```

  **Implementation in header:** [persp_lh_no.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-165) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474)

  Source: [persp_lh_no.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-155) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474) · [persp_lh_no.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-165) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e9388c568f9f8abc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14613)

  set up perspective projection matrix with default near/far and angle values with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_perspective_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14613):**

  ```lm2
  math\linear\cglm\perspective_default_lh_zo(input_aspect input_dest)
  ```

  **Implementation in header:** [persp_lh_zo.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-189) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474)

  Source: [persp_lh_zo.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-179) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474) · [persp_lh_zo.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-189) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1d72d757134efc03).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14621)

  set up perspective projection matrix with default near/far and angle values with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_perspective_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14621):**

  ```lm2
  math\linear\cglm\perspective_default_rh_no(input_aspect input_dest)
  ```

  **Implementation in header:** [persp_rh_no.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-165) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474)

  Source: [persp_rh_no.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-155) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474) · [persp_rh_no.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-165) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1d204f949635a30b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14629)

  set up perspective projection matrix with default near/far and angle values with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_perspective_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14629):**

  ```lm2
  math\linear\cglm\perspective_default_rh_zo(input_aspect input_dest)
  ```

  **Implementation in header:** [persp_rh_zo.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-163) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474)

  Source: [persp_rh_zo.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-153) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474) · [persp_rh_zo.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-163) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_aecd997912fb65e2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_infinite`](../../docs/core_catalog/bindings/math.lm2#L14266)

  set up perspective projection matrix with infinite far plane

  **Call shape [`glm_perspective_infinite`](../../docs/core_catalog/bindings/math.lm2#L14266):**

  ```lm2
  math\linear\cglm\perspective_infinite(input_fovy input_aspect input_nearZ input_dest)
  ```

  **Implementation in header:** [cam.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-292) · [LMX adapter: math.lm2:14247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14247)

  Source: [cam.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-282) · [LMX adapter: math.lm2:14247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14247) · [cam.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-292) · [LMX adapter: math.lm2:14247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14247)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5405e15cb64c37c0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_infinite_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14275)

  set up infinite perspective projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_perspective_infinite_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14275):**

  ```lm2
  math\linear\cglm\perspective_infinite_lh_no(input_fovy input_aspect input_nearZ input_dest)
  ```

  **Implementation in header:** [persp_lh_no.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-138) · [LMX adapter: math.lm2:14247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14247)

  Source: [persp_lh_no.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-126) · [LMX adapter: math.lm2:14247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14247) · [persp_lh_no.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-138) · [LMX adapter: math.lm2:14247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14247)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_73e65ac9733866a5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_infinite_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14284)

  set up infinite perspective projection matrix with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_perspective_infinite_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14284):**

  ```lm2
  math\linear\cglm\perspective_infinite_lh_zo(input_fovy input_aspect input_nearZ input_dest)
  ```

  **Implementation in header:** [persp_lh_zo.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-136) · [LMX adapter: math.lm2:14247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14247)

  Source: [persp_lh_zo.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-124) · [LMX adapter: math.lm2:14247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14247) · [persp_lh_zo.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-136) · [LMX adapter: math.lm2:14247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14247)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5ed40277063ad9c7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_infinite_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14293)

  set up infinite perspective projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_perspective_infinite_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14293):**

  ```lm2
  math\linear\cglm\perspective_infinite_rh_no(input_fovy input_aspect input_nearZ input_dest)
  ```

  **Implementation in header:** [persp_rh_no.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-138) · [LMX adapter: math.lm2:14247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14247)

  Source: [persp_rh_no.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-126) · [LMX adapter: math.lm2:14247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14247) · [persp_rh_no.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-138) · [LMX adapter: math.lm2:14247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14247)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9d143fea10dad88c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_infinite_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14302)

  set up infinite perspective projection matrix with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_perspective_infinite_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14302):**

  ```lm2
  math\linear\cglm\perspective_infinite_rh_zo(input_fovy input_aspect input_nearZ input_dest)
  ```

  **Implementation in header:** [persp_rh_zo.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-136) · [LMX adapter: math.lm2:14247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14247)

  Source: [persp_rh_zo.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-124) · [LMX adapter: math.lm2:14247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14247) · [persp_rh_zo.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-136) · [LMX adapter: math.lm2:14247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14247)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_94365d9f6fb7a044).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14212)

  set up perspective projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_perspective_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14212):**

  ```lm2
  math\linear\cglm\perspective_lh_no(input_fovy input_aspect input_nearZ input_farZ input_dest)
  ```

  **Implementation in header:** [persp_lh_no.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-107) · [LMX adapter: math.lm2:14180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14180)

  Source: [persp_lh_no.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-94) · [LMX adapter: math.lm2:14180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14180) · [persp_lh_no.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-107) · [LMX adapter: math.lm2:14180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14180)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_49aa166c871b6e60).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14222)

  set up perspective projection matrix with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_perspective_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14222):**

  ```lm2
  math\linear\cglm\perspective_lh_zo(input_fovy input_aspect input_nearZ input_farZ input_dest)
  ```

  **Implementation in header:** [persp_lh_zo.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-105) · [LMX adapter: math.lm2:14180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14180)

  Source: [persp_lh_zo.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-93) · [LMX adapter: math.lm2:14180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14180) · [persp_lh_zo.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-105) · [LMX adapter: math.lm2:14180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14180)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_054e053bec04ce21).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_resize`](../../docs/core_catalog/bindings/math.lm2#L14671)

  resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized

  **Call shape [`glm_perspective_resize`](../../docs/core_catalog/bindings/math.lm2#L14671):**

  ```lm2
  math\linear\cglm\perspective_resize(input_aspect input_proj)
  ```

  <a id="worked-capi_6d0eec64aebcedf7"></a>
  **LMX example · `glm_perspective_resize`**

  Count calls to `perspective_resize` while processing the next item.

  ```lm2
  if: hasItem
      math\linear\cglm\perspective_resize(aspect proj)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **Implementation in header:** [cam.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-378) · [LMX adapter: math.lm2:14633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14633)

  Source: [cam.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-368) · [LMX adapter: math.lm2:14633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14633) · [cam.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-378) · [LMX adapter: math.lm2:14633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14633)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6d0eec64aebcedf7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_resize_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14679)

  resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport resized with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_perspective_resize_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14679):**

  ```lm2
  math\linear\cglm\perspective_resize_lh_no(input_aspect input_proj)
  ```

  **Implementation in header:** [persp_lh_no.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-194) · [LMX adapter: math.lm2:14633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14633)

  Source: [persp_lh_no.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-183) · [LMX adapter: math.lm2:14633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14633) · [persp_lh_no.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-194) · [LMX adapter: math.lm2:14633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14633)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_89609f84d9c19df9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_resize_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14687)

  resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized

  **Call shape [`glm_perspective_resize_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14687):**

  ```lm2
  math\linear\cglm\perspective_resize_lh_zo(input_aspect input_proj)
  ```

  **Implementation in header:** [persp_lh_zo.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-217) · [LMX adapter: math.lm2:14633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14633)

  Source: [persp_lh_zo.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-207) · [LMX adapter: math.lm2:14633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14633) · [persp_lh_zo.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-217) · [LMX adapter: math.lm2:14633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14633)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f1034e9245063997).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_resize_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14695)

  resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport resized with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_perspective_resize_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14695):**

  ```lm2
  math\linear\cglm\perspective_resize_rh_no(input_aspect input_proj)
  ```

  **Implementation in header:** [persp_rh_no.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-194) · [LMX adapter: math.lm2:14633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14633)

  Source: [persp_rh_no.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-183) · [LMX adapter: math.lm2:14633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14633) · [persp_rh_no.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-194) · [LMX adapter: math.lm2:14633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14633)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7da8acd62cad6f02).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_resize_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14703)

  resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport resized with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_perspective_resize_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14703):**

  ```lm2
  math\linear\cglm\perspective_resize_rh_zo(input_aspect input_proj)
  ```

  **Implementation in header:** [persp_rh_zo.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-192) · [LMX adapter: math.lm2:14633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14633)

  Source: [persp_rh_zo.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-181) · [LMX adapter: math.lm2:14633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14633) · [persp_rh_zo.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-192) · [LMX adapter: math.lm2:14633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14633)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_83613593b4780730).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14232)

  set up perspective projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_perspective_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14232):**

  ```lm2
  math\linear\cglm\perspective_rh_no(input_fovy input_aspect input_nearZ input_farZ input_dest)
  ```

  **Implementation in header:** [persp_rh_no.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-107) · [LMX adapter: math.lm2:14180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14180)

  Source: [persp_rh_no.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-94) · [LMX adapter: math.lm2:14180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14180) · [persp_rh_no.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-107) · [LMX adapter: math.lm2:14180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14180)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3ee546d476f0ac13).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\perspective_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14242)

  set up perspective projection matrix with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_perspective_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14242):**

  ```lm2
  math\linear\cglm\perspective_rh_zo(input_fovy input_aspect input_nearZ input_farZ input_dest)
  ```

  **Implementation in header:** [persp_rh_zo.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-105) · [LMX adapter: math.lm2:14180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14180)

  Source: [persp_rh_zo.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-93) · [LMX adapter: math.lm2:14180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14180) · [persp_rh_zo.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-105) · [LMX adapter: math.lm2:14180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14180)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ca180f438d646ab3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L21233)

  **Call shape [`glmc_aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L21233):**

  ```lm2
  math\linear\cglm\glmc_aabb_frustum(input_box input_planes)
  ```

  **C implementation:** [box.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-40)

  Source: [box.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=en#line-37) · [LMX adapter: math.lm2:21226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21226) · [box.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-40)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1d1434935fdf4747).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_frustum`](../../docs/core_catalog/bindings/math.lm2#L13913)

  **Call shape [`glmc_frustum`](../../docs/core_catalog/bindings/math.lm2#L13913):**

  ```lm2
  math\linear\cglm\glmc_frustum(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **C implementation:** [cam.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-13)

  Source: [cam.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-18) · [LMX adapter: math.lm2:13837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13837) · [cam.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_21e5d6fb9cc03775).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_frustum_box`](../../docs/core_catalog/bindings/math.lm2#L23422)

  **Call shape [`glmc_frustum_box`](../../docs/core_catalog/bindings/math.lm2#L23422):**

  ```lm2
  math\linear\cglm\glmc_frustum_box(input_corners input_m input_box)
  ```

  **C implementation:** [frustum.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Ffrustum.c&lang=en#line-31)

  Source: [frustum.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Ffrustum.h&lang=en#line-30) · [LMX adapter: math.lm2:23406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23406) · [frustum.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Ffrustum.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_eb193ae2c8ca590b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_frustum_center`](../../docs/core_catalog/bindings/math.lm2#L23440)

  **Call shape [`glmc_frustum_center`](../../docs/core_catalog/bindings/math.lm2#L23440):**

  ```lm2
  math\linear\cglm\glmc_frustum_center(input_corners input_dest)
  ```

  **C implementation:** [frustum.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Ffrustum.c&lang=en#line-25)

  Source: [frustum.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Ffrustum.h&lang=en#line-26) · [LMX adapter: math.lm2:23427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23427) · [frustum.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Ffrustum.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_20b00c93d452ec63).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L18885)

  **Call shape [`glmc_frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L18885):**

  ```lm2
  math\linear\cglm\glmc_frustum_corners(input_invMat input_dest)
  ```

  **C implementation:** [frustum.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Ffrustum.c&lang=en#line-19)

  Source: [frustum.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Ffrustum.h&lang=en#line-22) · [LMX adapter: math.lm2:18872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18872) · [frustum.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Ffrustum.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8d1eb8a94189b646).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L23401)

  **Call shape [`glmc_frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L23401):**

  ```lm2
  math\linear\cglm\glmc_frustum_corners_at(input_corners input_splitDist input_farDist input_planeCorners)
  ```

  **C implementation:** [frustum.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Ffrustum.c&lang=en#line-37)

  Source: [frustum.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Ffrustum.h&lang=en#line-34) · [LMX adapter: math.lm2:23382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23382) · [frustum.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Ffrustum.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3aedad845427f083).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13924)

  **Call shape [`glmc_frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13924):**

  ```lm2
  math\linear\cglm\glmc_frustum_lh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **C implementation:** [persp_lh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-13)

  Source: [persp_lh_no.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-18) · [LMX adapter: math.lm2:13837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13837) · [persp_lh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_565b94abe1ee9203).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13935)

  **Call shape [`glmc_frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13935):**

  ```lm2
  math\linear\cglm\glmc_frustum_lh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **C implementation:** [persp_lh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-13)

  Source: [persp_lh_zo.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-18) · [LMX adapter: math.lm2:13837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13837) · [persp_lh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7e0bfbd2524e42bd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L18867)

  **Call shape [`glmc_frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L18867):**

  ```lm2
  math\linear\cglm\glmc_frustum_planes(input_m input_dest)
  ```

  **C implementation:** [frustum.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Ffrustum.c&lang=en#line-13)

  Source: [frustum.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Ffrustum.h&lang=en#line-18) · [LMX adapter: math.lm2:18854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18854) · [frustum.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Ffrustum.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8b0fe8249d8d779f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13946)

  **Call shape [`glmc_frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13946):**

  ```lm2
  math\linear\cglm\glmc_frustum_rh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **C implementation:** [persp_rh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-13)

  Source: [persp_rh_no.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-18) · [LMX adapter: math.lm2:13837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13837) · [persp_rh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e9352ce7355b11ec).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13957)

  **Call shape [`glmc_frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13957):**

  ```lm2
  math\linear\cglm\glmc_frustum_rh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **C implementation:** [persp_rh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-13)

  Source: [persp_rh_zo.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-18) · [LMX adapter: math.lm2:13837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13837) · [persp_rh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_74a6f118eb73ad78).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_move_far`](../../docs/core_catalog/bindings/math.lm2#L17532)

  **Call shape [`glmc_persp_move_far`](../../docs/core_catalog/bindings/math.lm2#L17532):**

  ```lm2
  math\linear\cglm\glmc_persp_move_far(input_proj input_deltaFar)
  ```

  **C implementation:** [cam.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-73)

  Source: [cam.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-60) · [LMX adapter: math.lm2:17526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17526) · [cam.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-73)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4c7f3dc456ca6798).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_move_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17538)

  **Call shape [`glmc_persp_move_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17538):**

  ```lm2
  math\linear\cglm\glmc_persp_move_far_lh_no(input_proj input_deltaFar)
  ```

  **C implementation:** [persp_lh_no.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-45)

  Source: [persp_lh_no.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-37) · [LMX adapter: math.lm2:17526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17526) · [persp_lh_no.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_43bb165b36a58555).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_move_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17544)

  **Call shape [`glmc_persp_move_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17544):**

  ```lm2
  math\linear\cglm\glmc_persp_move_far_lh_zo(input_proj input_deltaFar)
  ```

  **C implementation:** [persp_lh_zo.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-45)

  Source: [persp_lh_zo.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-37) · [LMX adapter: math.lm2:17526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17526) · [persp_lh_zo.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_af974bfdf6ab58fb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_move_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17550)

  **Call shape [`glmc_persp_move_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17550):**

  ```lm2
  math\linear\cglm\glmc_persp_move_far_rh_no(input_proj input_deltaFar)
  ```

  **C implementation:** [persp_rh_no.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-45)

  Source: [persp_rh_no.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-37) · [LMX adapter: math.lm2:17526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17526) · [persp_rh_no.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c5e80dd7424d2beb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_move_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17556)

  **Call shape [`glmc_persp_move_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17556):**

  ```lm2
  math\linear\cglm\glmc_persp_move_far_rh_zo(input_proj input_deltaFar)
  ```

  **C implementation:** [persp_rh_zo.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-45)

  Source: [persp_rh_zo.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-37) · [LMX adapter: math.lm2:17526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17526) · [persp_rh_zo.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d5f3c11f75926e3c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_perspective`](../../docs/core_catalog/bindings/math.lm2#L14192)

  **Call shape [`glmc_perspective`](../../docs/core_catalog/bindings/math.lm2#L14192):**

  ```lm2
  math\linear\cglm\glmc_perspective(input_fovy input_aspect input_nearZ input_farZ input_dest)
  ```

  **C implementation:** [cam.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-61)

  Source: [cam.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-52) · [LMX adapter: math.lm2:14180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14180) · [cam.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-61)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d8d19838f95bdd8a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_perspective_default`](../../docs/core_catalog/bindings/math.lm2#L14510)

  **Call shape [`glmc_perspective_default`](../../docs/core_catalog/bindings/math.lm2#L14510):**

  ```lm2
  math\linear\cglm\glmc_perspective_default(input_aspect input_dest)
  ```

  **C implementation:** [cam.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-79)

  Source: [cam.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-64) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474) · [cam.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-79)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c075122a5ff90537).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_perspective_default_infinite`](../../docs/core_catalog/bindings/math.lm2#L14516)

  **Call shape [`glmc_perspective_default_infinite`](../../docs/core_catalog/bindings/math.lm2#L14516):**

  ```lm2
  math\linear\cglm\glmc_perspective_default_infinite(input_aspect input_dest)
  ```

  **C implementation:** [cam.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-85)

  Source: [cam.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-68) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474) · [cam.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-85)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a836ccf83eaf6ae7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_perspective_infinite`](../../docs/core_catalog/bindings/math.lm2#L14257)

  **Call shape [`glmc_perspective_infinite`](../../docs/core_catalog/bindings/math.lm2#L14257):**

  ```lm2
  math\linear\cglm\glmc_perspective_infinite(input_fovy input_aspect input_nearZ input_dest)
  ```

  **C implementation:** [cam.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-67)

  Source: [cam.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-56) · [LMX adapter: math.lm2:14247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14247) · [cam.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-67)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_23a5f3376205c037).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_perspective_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14149)

  **Call shape [`glmc_perspective_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14149):**

  ```lm2
  math\linear\cglm\glmc_perspective_lh_no(input_fovy input_aspect input_nearVal input_farVal input_dest)
  ```

  **C implementation:** [persp_lh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-25)

  Source: [persp_lh_no.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-25) · [LMX adapter: math.lm2:14137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14137) · [persp_lh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c939b1fffdb1da6c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_perspective_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14158)

  **Call shape [`glmc_perspective_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14158):**

  ```lm2
  math\linear\cglm\glmc_perspective_lh_zo(input_fovy input_aspect input_nearVal input_farVal input_dest)
  ```

  **C implementation:** [persp_lh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-25)

  Source: [persp_lh_zo.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-25) · [LMX adapter: math.lm2:14137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14137) · [persp_lh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8d9a3cf530912be4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_perspective_resize`](../../docs/core_catalog/bindings/math.lm2#L14639)

  **Call shape [`glmc_perspective_resize`](../../docs/core_catalog/bindings/math.lm2#L14639):**

  ```lm2
  math\linear\cglm\glmc_perspective_resize(input_aspect input_proj)
  ```

  **C implementation:** [cam.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-91)

  Source: [cam.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-72) · [LMX adapter: math.lm2:14633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14633) · [cam.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-91)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6551063848a7864a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_perspective_resize_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14645)

  **Call shape [`glmc_perspective_resize_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14645):**

  ```lm2
  math\linear\cglm\glmc_perspective_resize_lh_no(input_aspect input_proj)
  ```

  **C implementation:** [persp_lh_no.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-39)

  Source: [persp_lh_no.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-33) · [LMX adapter: math.lm2:14633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14633) · [persp_lh_no.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-39)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_23dc688da3bf2d85).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_perspective_resize_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14651)

  **Call shape [`glmc_perspective_resize_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14651):**

  ```lm2
  math\linear\cglm\glmc_perspective_resize_lh_zo(input_aspect input_proj)
  ```

  **C implementation:** [persp_lh_zo.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-39)

  Source: [persp_lh_zo.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-33) · [LMX adapter: math.lm2:14633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14633) · [persp_lh_zo.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-39)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f2b8ae8269146b1f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_perspective_resize_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14657)

  **Call shape [`glmc_perspective_resize_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14657):**

  ```lm2
  math\linear\cglm\glmc_perspective_resize_rh_no(input_aspect input_proj)
  ```

  **C implementation:** [persp_rh_no.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-39)

  Source: [persp_rh_no.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-33) · [LMX adapter: math.lm2:14633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14633) · [persp_rh_no.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-39)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4091aee1139b1845).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_perspective_resize_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14663)

  **Call shape [`glmc_perspective_resize_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14663):**

  ```lm2
  math\linear\cglm\glmc_perspective_resize_rh_zo(input_aspect input_proj)
  ```

  **C implementation:** [persp_rh_zo.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-39)

  Source: [persp_rh_zo.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-33) · [LMX adapter: math.lm2:14633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14633) · [persp_rh_zo.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-39)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_da1fdcdfca82ffd8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_perspective_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14167)

  **Call shape [`glmc_perspective_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14167):**

  ```lm2
  math\linear\cglm\glmc_perspective_rh_no(input_fovy input_aspect input_nearVal input_farVal input_dest)
  ```

  **C implementation:** [persp_rh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-25)

  Source: [persp_rh_no.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-25) · [LMX adapter: math.lm2:14137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14137) · [persp_rh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_586cc202f9483802).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_perspective_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14176)

  **Call shape [`glmc_perspective_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14176):**

  ```lm2
  math\linear\cglm\glmc_perspective_rh_zo(input_fovy input_aspect input_nearVal input_farVal input_dest)
  ```

  **C implementation:** [persp_rh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-25)

  Source: [persp_rh_zo.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-25) · [LMX adapter: math.lm2:14137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14137) · [persp_rh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d5907e27f721f8ca).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L22889)

  **Call shape [`glms_aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L22889):**

  ```lm2
  math\linear\cglm\glms_aabb_frustum(input_box input_planes)
  ```

  **Implementation in header:** [box.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-124) · [LMX adapter: math.lm2:22882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22882)

  Source: [box.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-124) · [LMX adapter: math.lm2:22882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22882) · [box.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-119) · [LMX adapter: math.lm2:22882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22882)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e9b1b178308c52be).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_frustum`](../../docs/core_catalog/bindings/math.lm2#L9584)

  set up perspective peprojection matrix

  **Result:** result matrix

  **Call shape [`glms_frustum`](../../docs/core_catalog/bindings/math.lm2#L9584):**

  ```lm2
  math\linear\cglm\glms_frustum(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  **Implementation in header:** [cam.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-100) · [LMX adapter: math.lm2:9567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9567)

  Source: [cam.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-87) · [LMX adapter: math.lm2:9567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9567) · [cam.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-100) · [LMX adapter: math.lm2:9567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9567)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_70ef43710c4afb94).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_frustum_box`](../../docs/core_catalog/bindings/math.lm2#L24008)

  finds bounding box of frustum relative to given matrix e.g. view mat

  **Call shape [`glms_frustum_box`](../../docs/core_catalog/bindings/math.lm2#L24008):**

  ```lm2
  math\linear\cglm\glms_frustum_box(input_corners input_m input_box)
  ```

  **Implementation in header:** [frustum.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=en#line-120) · [LMX adapter: math.lm2:23999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23999)

  Source: [frustum.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=en#line-111) · [LMX adapter: math.lm2:23999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23999) · [frustum.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=en#line-120) · [LMX adapter: math.lm2:23999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23999)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b5e8369de12f5563).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_frustum_center`](../../docs/core_catalog/bindings/math.lm2#L29612)

  finds center of view frustum

  **Result:** view frustum center

  **Call shape [`glms_frustum_center`](../../docs/core_catalog/bindings/math.lm2#L29612):**

  ```lm2
  math\linear\cglm\glms_frustum_center(input_corners)
  ```

  **Implementation in header:** [frustum.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=en#line-102) · [LMX adapter: math.lm2:29605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29605)

  Source: [frustum.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=en#line-94) · [LMX adapter: math.lm2:29605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29605) · [frustum.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=en#line-102) · [LMX adapter: math.lm2:29605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-29605)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c13fd489f70fa7ef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L19886)

  extracts view frustum corners using clip-space coordinates

  **Call shape [`glms_frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L19886):**

  ```lm2
  math\linear\cglm\glms_frustum_corners(input_invMat input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  corners' space:
  1- if m = invViewProj: World Space
  2- if m = invMVP:      Object Space

  You probably want to extract corners in world space so use invViewProj
  Computing invViewProj:
  glm_mat4_mul(proj, view, viewProj);
  ...
  glm_mat4_inv(viewProj, invViewProj);

  if you have a near coord at i index, you can get it's far coord by i + 4

  Find center coordinates:
  for (j = 0; j < 4; j++) {
  glm_vec3_center(corners[i], corners[i + 4], centerCorners[i]);
  }

  </details>

  **Implementation in header:** [frustum.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=en#line-88) · [LMX adapter: math.lm2:19879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19879)

  Source: [frustum.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=en#line-63) · [LMX adapter: math.lm2:19879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19879) · [frustum.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=en#line-88) · [LMX adapter: math.lm2:19879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19879)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1a883246a5ceed9e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L23994)

  finds planes corners which is between near and far planes (parallel)

  **Call shape [`glms_frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L23994):**

  ```lm2
  math\linear\cglm\glms_frustum_corners_at(input_corners input_splitDist input_farDist input_planeCorners)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this will be helpful if you want to split a frustum e.g. CSM/PSSM. This will
  find planes' corners but you will need to one more plane.
  Actually you have it, it is near, far or created previously with this func ;)

  </details>

  **Implementation in header:** [frustum.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=en#line-143) · [LMX adapter: math.lm2:23983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23983)

  Source: [frustum.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=en#line-129) · [LMX adapter: math.lm2:23983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23983) · [frustum.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=en#line-143) · [LMX adapter: math.lm2:23983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23983)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c5fb8b52c6b80ec4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9596)

  set up perspective peprojection matrix with a left-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9596):**

  ```lm2
  math\linear\cglm\glms_frustum_lh_no(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  **Implementation in header:** [persp_lh_no.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-59) · [LMX adapter: math.lm2:9567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9567)

  Source: [persp_lh_no.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-44) · [LMX adapter: math.lm2:9567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9567) · [persp_lh_no.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-59) · [LMX adapter: math.lm2:9567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9567)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0703fb1afd4bef5d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9608)

  set up perspective peprojection matrix with a left-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9608):**

  ```lm2
  math\linear\cglm\glms_frustum_lh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  **Implementation in header:** [persp_lh_zo.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-59) · [LMX adapter: math.lm2:9567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9567)

  Source: [persp_lh_zo.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-44) · [LMX adapter: math.lm2:9567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9567) · [persp_lh_zo.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-59) · [LMX adapter: math.lm2:9567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9567)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cb19ab6edb74ad22).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L19874)

  extracts view frustum planes

  **Call shape [`glms_frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L19874):**

  ```lm2
  math\linear\cglm\glms_frustum_planes(input_m input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  planes' space:
  1- if m = proj:     View Space
  2- if m = viewProj: World Space
  3- if m = MVP:      Object Space

  You probably want to extract planes in world space so use viewProj as m
  Computing viewProj:
  glm_mat4_mul(proj, view, viewProj);

  Exracted planes order: [left, right, bottom, top, near, far]

  </details>

  **Implementation in header:** [frustum.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=en#line-57) · [LMX adapter: math.lm2:19867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19867)

  Source: [frustum.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=en#line-38) · [LMX adapter: math.lm2:19867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19867) · [frustum.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=en#line-57) · [LMX adapter: math.lm2:19867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19867)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c7718980b9df1594).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9620)

  set up perspective peprojection matrix with a right-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9620):**

  ```lm2
  math\linear\cglm\glms_frustum_rh_no(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  **Implementation in header:** [persp_rh_no.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-59) · [LMX adapter: math.lm2:9567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9567)

  Source: [persp_rh_no.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-44) · [LMX adapter: math.lm2:9567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9567) · [persp_rh_no.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-59) · [LMX adapter: math.lm2:9567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9567)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a3d00913285be91b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9632)

  set up perspective peprojection matrix with a right-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9632):**

  ```lm2
  math\linear\cglm\glms_frustum_rh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  **Implementation in header:** [persp_rh_zo.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-59) · [LMX adapter: math.lm2:9567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9567)

  Source: [persp_rh_zo.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-44) · [LMX adapter: math.lm2:9567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9567) · [persp_rh_zo.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-59) · [LMX adapter: math.lm2:9567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9567)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9d48281b6565743f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

<a id="family-view"></a>
### Camera placement and view matrix

| Arguments | Meaning and use |
| --- | --- |
| `eye`, `center` | Camera position and target point: two three-component vectors. |
| `dir`, `up` | Viewing direction instead of a target point, and the up direction. |
| `dest` | 4 × 4 view matrix; `glms_*` returns it by value. |

- [`math\linear\look`](../../docs/core_catalog/bindings/math.lm2#L22334)

  set up view matrix

  **Call shape [`glm_look`](../../docs/core_catalog/bindings/math.lm2#L22334):**

  ```lm2
  math\linear\cglm\look(input_eye input_dir input_up input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convenient wrapper for lookat: if you only have direction not target self
  then this might be useful. Because you need to get target from direction.

  NOTE: The UP vector must not be parallel to the line of sight from
  the eye point to the reference point

  </details>

  **Implementation in header:** [cam.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-422) · [LMX adapter: math.lm2:22283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22283)

  Source: [cam.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-406) · [LMX adapter: math.lm2:22283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22283) · [cam.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-422) · [LMX adapter: math.lm2:22283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22283)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_143b6e3b871d6874).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\look_anyup`](../../docs/core_catalog/bindings/math.lm2#L22121)

  set up view matrix

  **Call shape [`glm_look_anyup`](../../docs/core_catalog/bindings/math.lm2#L22121):**

  ```lm2
  math\linear\cglm\look_anyup(input_eye input_dir input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convenient wrapper for look: if you only have direction and if you don't
  care what UP vector is then this might be useful to create view matrix

  </details>

  **Implementation in header:** [cam.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-442) · [LMX adapter: math.lm2:22077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22077)

  Source: [cam.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-430) · [LMX adapter: math.lm2:22077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22077) · [cam.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-442) · [LMX adapter: math.lm2:22077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22077)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c24f6d3f84eb2e76).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\look_anyup_lh`](../../docs/core_catalog/bindings/math.lm2#L22129)

  set up view matrix with left handed coordinate system

  **Call shape [`glm_look_anyup_lh`](../../docs/core_catalog/bindings/math.lm2#L22129):**

  ```lm2
  math\linear\cglm\look_anyup_lh(input_eye input_dir input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convenient wrapper for look: if you only have direction and if you don't
  care what UP vector is then this might be useful to create view matrix

  </details>

  **Implementation in header:** [view_lh.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh.h&lang=en#line-93) · [LMX adapter: math.lm2:22077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22077)

  Source: [view_lh.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh.h&lang=en#line-81) · [LMX adapter: math.lm2:22077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22077) · [view_lh.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh.h&lang=en#line-93) · [LMX adapter: math.lm2:22077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22077)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9f0bfdf25e20b6b9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22137)

  set up view matrix with left handed coordinate system.

  **Call shape [`glm_look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22137):**

  ```lm2
  math\linear\cglm\look_anyup_lh_no(input_eye input_dir input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convenient wrapper for look: if you only have direction and if you don't
  care what UP vector is then this might be useful to create view matrix

  </details>

  **Implementation in header:** [view_lh_no.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_no.h&lang=en#line-70) · [LMX adapter: math.lm2:22077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22077)

  Source: [view_lh_no.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_no.h&lang=en#line-58) · [LMX adapter: math.lm2:22077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22077) · [view_lh_no.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_no.h&lang=en#line-70) · [LMX adapter: math.lm2:22077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22077)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_09a766f66a79c2e0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\look_anyup_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22145)

  set up view matrix with left handed coordinate system.

  **Call shape [`glm_look_anyup_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22145):**

  ```lm2
  math\linear\cglm\look_anyup_lh_zo(input_eye input_dir input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convenient wrapper for look: if you only have direction and if you don't
  care what UP vector is then this might be useful to create view matrix

  </details>

  **Implementation in header:** [view_lh_zo.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_zo.h&lang=en#line-70) · [LMX adapter: math.lm2:22077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22077)

  Source: [view_lh_zo.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_zo.h&lang=en#line-58) · [LMX adapter: math.lm2:22077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22077) · [view_lh_zo.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_zo.h&lang=en#line-70) · [LMX adapter: math.lm2:22077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22077)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1db759747636a7f8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\look_anyup_rh`](../../docs/core_catalog/bindings/math.lm2#L22153)

  set up view matrix with right handed coordinate system.

  **Call shape [`glm_look_anyup_rh`](../../docs/core_catalog/bindings/math.lm2#L22153):**

  ```lm2
  math\linear\cglm\look_anyup_rh(input_eye input_dir input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convenient wrapper for look: if you only have direction and if you don't
  care what UP vector is then this might be useful to create view matrix

  </details>

  **Implementation in header:** [view_rh.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh.h&lang=en#line-93) · [LMX adapter: math.lm2:22077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22077)

  Source: [view_rh.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh.h&lang=en#line-81) · [LMX adapter: math.lm2:22077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22077) · [view_rh.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh.h&lang=en#line-93) · [LMX adapter: math.lm2:22077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22077)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ea568fd1da798fc4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\look_anyup_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22161)

  set up view matrix with right handed coordinate system.

  **Call shape [`glm_look_anyup_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22161):**

  ```lm2
  math\linear\cglm\look_anyup_rh_no(input_eye input_dir input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convenient wrapper for look: if you only have direction and if you don't
  care what UP vector is then this might be useful to create view matrix

  </details>

  **Implementation in header:** [view_rh_no.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_no.h&lang=en#line-70) · [LMX adapter: math.lm2:22077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22077)

  Source: [view_rh_no.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_no.h&lang=en#line-58) · [LMX adapter: math.lm2:22077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22077) · [view_rh_no.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_no.h&lang=en#line-70) · [LMX adapter: math.lm2:22077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22077)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9e578a5e77699de8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\look_anyup_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22169)

  set up view matrix with right handed coordinate system.

  **Call shape [`glm_look_anyup_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22169):**

  ```lm2
  math\linear\cglm\look_anyup_rh_zo(input_eye input_dir input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convenient wrapper for look: if you only have direction and if you don't
  care what UP vector is then this might be useful to create view matrix

  </details>

  **Implementation in header:** [view_rh_zo.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_zo.h&lang=en#line-70) · [LMX adapter: math.lm2:22077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22077)

  Source: [view_rh_zo.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_zo.h&lang=en#line-58) · [LMX adapter: math.lm2:22077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22077) · [view_rh_zo.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_zo.h&lang=en#line-70) · [LMX adapter: math.lm2:22077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22077)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c68e72dab62c27f5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\look_lh`](../../docs/core_catalog/bindings/math.lm2#L22343)

  set up view matrix with left handed coordinate system

  **Call shape [`glm_look_lh`](../../docs/core_catalog/bindings/math.lm2#L22343):**

  ```lm2
  math\linear\cglm\look_lh(input_eye input_dir input_up input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convenient wrapper for lookat: if you only have direction not target self
  then this might be useful. Because you need to get target from direction.

  NOTE: The UP vector must not be parallel to the line of sight from
  the eye point to the reference point

  </details>

  **Implementation in header:** [view_lh.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh.h&lang=en#line-75) · [LMX adapter: math.lm2:22283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22283)

  Source: [view_lh.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh.h&lang=en#line-59) · [LMX adapter: math.lm2:22283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22283) · [view_lh.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh.h&lang=en#line-75) · [LMX adapter: math.lm2:22283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22283)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e5c63caa89b960aa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\look_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22352)

  set up view matrix with left handed coordinate system.

  **Call shape [`glm_look_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22352):**

  ```lm2
  math\linear\cglm\look_lh_no(input_eye input_dir input_up input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convenient wrapper for lookat: if you only have direction not target self
  then this might be useful. Because you need to get target from direction.

  NOTE: The UP vector must not be parallel to the line of sight from
  the eye point to the reference point

  </details>

  **Implementation in header:** [view_lh_no.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_no.h&lang=en#line-54) · [LMX adapter: math.lm2:22283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22283)

  Source: [view_lh_no.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_no.h&lang=en#line-38) · [LMX adapter: math.lm2:22283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22283) · [view_lh_no.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_no.h&lang=en#line-54) · [LMX adapter: math.lm2:22283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22283)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_781bfdfa89f2c657).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\look_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22361)

  set up view matrix with left handed coordinate system.

  **Call shape [`glm_look_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22361):**

  ```lm2
  math\linear\cglm\look_lh_zo(input_eye input_dir input_up input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convenient wrapper for lookat: if you only have direction not target self
  then this might be useful. Because you need to get target from direction.

  NOTE: The UP vector must not be parallel to the line of sight from
  the eye point to the reference point

  </details>

  **Implementation in header:** [view_lh_zo.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_zo.h&lang=en#line-54) · [LMX adapter: math.lm2:22283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22283)

  Source: [view_lh_zo.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_zo.h&lang=en#line-38) · [LMX adapter: math.lm2:22283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22283) · [view_lh_zo.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_zo.h&lang=en#line-54) · [LMX adapter: math.lm2:22283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22283)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_802a759ec5efc149).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\look_rh`](../../docs/core_catalog/bindings/math.lm2#L22370)

  set up view matrix with right handed coordinate system.

  **Call shape [`glm_look_rh`](../../docs/core_catalog/bindings/math.lm2#L22370):**

  ```lm2
  math\linear\cglm\look_rh(input_eye input_dir input_up input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convenient wrapper for lookat: if you only have direction not target self
  then this might be useful. Because you need to get target from direction.

  NOTE: The UP vector must not be parallel to the line of sight from
  the eye point to the reference point

  </details>

  **Implementation in header:** [view_rh.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh.h&lang=en#line-75) · [LMX adapter: math.lm2:22283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22283)

  Source: [view_rh.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh.h&lang=en#line-59) · [LMX adapter: math.lm2:22283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22283) · [view_rh.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh.h&lang=en#line-75) · [LMX adapter: math.lm2:22283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22283)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_837a7a3aec28d131).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\look_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22379)

  set up view matrix with right handed coordinate system.

  **Call shape [`glm_look_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22379):**

  ```lm2
  math\linear\cglm\look_rh_no(input_eye input_dir input_up input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convenient wrapper for lookat: if you only have direction not target self
  then this might be useful. Because you need to get target from direction.

  NOTE: The UP vector must not be parallel to the line of sight from
  the eye point to the reference point

  </details>

  **Implementation in header:** [view_rh_no.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_no.h&lang=en#line-54) · [LMX adapter: math.lm2:22283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22283)

  Source: [view_rh_no.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_no.h&lang=en#line-38) · [LMX adapter: math.lm2:22283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22283) · [view_rh_no.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_no.h&lang=en#line-54) · [LMX adapter: math.lm2:22283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22283)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f2408e30269957c3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\look_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22388)

  set up view matrix with right handed coordinate system.

  **Call shape [`glm_look_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22388):**

  ```lm2
  math\linear\cglm\look_rh_zo(input_eye input_dir input_up input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convenient wrapper for lookat: if you only have direction not target self
  then this might be useful. Because you need to get target from direction.

  NOTE: The UP vector must not be parallel to the line of sight from
  the eye point to the reference point

  </details>

  **Implementation in header:** [view_rh_zo.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_zo.h&lang=en#line-54) · [LMX adapter: math.lm2:22283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22283)

  Source: [view_rh_zo.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_zo.h&lang=en#line-38) · [LMX adapter: math.lm2:22283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22283) · [view_rh_zo.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_zo.h&lang=en#line-54) · [LMX adapter: math.lm2:22283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22283)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_653f8af12894127f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\lookat`](../../docs/core_catalog/bindings/math.lm2#L22225)

  set up view matrix

  **Call shape [`glm_lookat`](../../docs/core_catalog/bindings/math.lm2#L22225):**

  ```lm2
  math\linear\cglm\lookat(input_eye input_center input_up input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: The UP vector must not be parallel to the line of sight from
  the eye point to the reference point

  </details>

  **Implementation in header:** [cam.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-398) · [LMX adapter: math.lm2:22174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22174)

  Source: [cam.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-385) · [LMX adapter: math.lm2:22174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22174) · [cam.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-398) · [LMX adapter: math.lm2:22174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22174)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_73e353c65a8ffad8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\lookat_lh`](../../docs/core_catalog/bindings/math.lm2#L22234)

  set up view matrix (LH)

  **Call shape [`glm_lookat_lh`](../../docs/core_catalog/bindings/math.lm2#L22234):**

  ```lm2
  math\linear\cglm\lookat_lh(input_eye input_center input_up input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: The UP vector must not be parallel to the line of sight from
  the eye point to the reference point

  </details>

  **Implementation in header:** [view_lh.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh.h&lang=en#line-34) · [LMX adapter: math.lm2:22174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22174)

  Source: [view_lh.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh.h&lang=en#line-21) · [LMX adapter: math.lm2:22174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22174) · [view_lh.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh.h&lang=en#line-34) · [LMX adapter: math.lm2:22174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22174)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_588a485cda61ad51).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\lookat_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22243)

  set up view matrix with left handed coordinate system.

  **Call shape [`glm_lookat_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22243):**

  ```lm2
  math\linear\cglm\lookat_lh_no(input_eye input_center input_up input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: The UP vector must not be parallel to the line of sight from
  the eye point to the reference point

  </details>

  **Implementation in header:** [view_lh_no.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_no.h&lang=en#line-34) · [LMX adapter: math.lm2:22174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22174)

  Source: [view_lh_no.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_no.h&lang=en#line-21) · [LMX adapter: math.lm2:22174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22174) · [view_lh_no.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_no.h&lang=en#line-34) · [LMX adapter: math.lm2:22174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22174)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7d121436b3fddbc2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\lookat_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22252)

  set up view matrix with left handed coordinate system.

  **Call shape [`glm_lookat_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22252):**

  ```lm2
  math\linear\cglm\lookat_lh_zo(input_eye input_center input_up input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: The UP vector must not be parallel to the line of sight from
  the eye point to the reference point

  </details>

  **Implementation in header:** [view_lh_zo.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_zo.h&lang=en#line-34) · [LMX adapter: math.lm2:22174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22174)

  Source: [view_lh_zo.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_zo.h&lang=en#line-21) · [LMX adapter: math.lm2:22174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22174) · [view_lh_zo.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_zo.h&lang=en#line-34) · [LMX adapter: math.lm2:22174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22174)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cb4e7fa9a291053e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\lookat_rh`](../../docs/core_catalog/bindings/math.lm2#L22261)

  set up view matrix with right handed coordinate system.

  **Call shape [`glm_lookat_rh`](../../docs/core_catalog/bindings/math.lm2#L22261):**

  ```lm2
  math\linear\cglm\lookat_rh(input_eye input_center input_up input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: The UP vector must not be parallel to the line of sight from
  the eye point to the reference point

  </details>

  **Implementation in header:** [view_rh.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh.h&lang=en#line-34) · [LMX adapter: math.lm2:22174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22174)

  Source: [view_rh.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh.h&lang=en#line-21) · [LMX adapter: math.lm2:22174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22174) · [view_rh.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh.h&lang=en#line-34) · [LMX adapter: math.lm2:22174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22174)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_18d43807e6bf64ab).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\lookat_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22270)

  set up view matrix with right handed coordinate system.

  **Call shape [`glm_lookat_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22270):**

  ```lm2
  math\linear\cglm\lookat_rh_no(input_eye input_center input_up input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: The UP vector must not be parallel to the line of sight from
  the eye point to the reference point

  </details>

  **Implementation in header:** [view_rh_no.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_no.h&lang=en#line-34) · [LMX adapter: math.lm2:22174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22174)

  Source: [view_rh_no.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_no.h&lang=en#line-21) · [LMX adapter: math.lm2:22174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22174) · [view_rh_no.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_no.h&lang=en#line-34) · [LMX adapter: math.lm2:22174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22174)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ba07661e487cf470).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\lookat_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22279)

  set up view matrix with right handed coordinate system.

  **Call shape [`glm_lookat_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22279):**

  ```lm2
  math\linear\cglm\lookat_rh_zo(input_eye input_center input_up input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: The UP vector must not be parallel to the line of sight from
  the eye point to the reference point

  </details>

  **Implementation in header:** [view_rh_zo.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_zo.h&lang=en#line-34) · [LMX adapter: math.lm2:22174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22174)

  Source: [view_rh_zo.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_zo.h&lang=en#line-21) · [LMX adapter: math.lm2:22174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22174) · [view_rh_zo.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_zo.h&lang=en#line-34) · [LMX adapter: math.lm2:22174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22174)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b204c305db6f0a0a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_look`](../../docs/core_catalog/bindings/math.lm2#L22293)

  **Call shape [`glmc_look`](../../docs/core_catalog/bindings/math.lm2#L22293):**

  ```lm2
  math\linear\cglm\glmc_look(input_eye input_dir input_up input_dest)
  ```

  **C implementation:** [cam.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-103)

  Source: [cam.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-80) · [LMX adapter: math.lm2:22283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22283) · [cam.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-103)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6968ac60d5b0b277).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_look_anyup`](../../docs/core_catalog/bindings/math.lm2#L22085)

  **Call shape [`glmc_look_anyup`](../../docs/core_catalog/bindings/math.lm2#L22085):**

  ```lm2
  math\linear\cglm\glmc_look_anyup(input_eye input_dir input_dest)
  ```

  **C implementation:** [cam.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-109)

  Source: [cam.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-84) · [LMX adapter: math.lm2:22077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22077) · [cam.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-109)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_600e6c49981e119b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22092)

  **Call shape [`glmc_look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22092):**

  ```lm2
  math\linear\cglm\glmc_look_anyup_lh_no(input_eye input_dir input_dest)
  ```

  **C implementation:** [view_lh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_no.c&lang=en#line-25)

  Source: [view_lh_no.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_lh_no.h&lang=en#line-26) · [LMX adapter: math.lm2:22077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22077) · [view_lh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_no.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cca73733ddac50e9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_look_anyup_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22099)

  **Call shape [`glmc_look_anyup_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22099):**

  ```lm2
  math\linear\cglm\glmc_look_anyup_lh_zo(input_eye input_dir input_dest)
  ```

  **C implementation:** [view_lh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_zo.c&lang=en#line-25)

  Source: [view_lh_zo.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_lh_zo.h&lang=en#line-26) · [LMX adapter: math.lm2:22077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22077) · [view_lh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_zo.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_367446c17ecc476b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_look_anyup_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22106)

  **Call shape [`glmc_look_anyup_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22106):**

  ```lm2
  math\linear\cglm\glmc_look_anyup_rh_no(input_eye input_dir input_dest)
  ```

  **C implementation:** [view_rh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_no.c&lang=en#line-25)

  Source: [view_rh_no.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_rh_no.h&lang=en#line-26) · [LMX adapter: math.lm2:22077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22077) · [view_rh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_no.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6f6bd05e51de4292).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_look_anyup_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22113)

  **Call shape [`glmc_look_anyup_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22113):**

  ```lm2
  math\linear\cglm\glmc_look_anyup_rh_zo(input_eye input_dir input_dest)
  ```

  **C implementation:** [view_rh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_zo.c&lang=en#line-25)

  Source: [view_rh_zo.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_rh_zo.h&lang=en#line-26) · [LMX adapter: math.lm2:22077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22077) · [view_rh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_zo.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f78ab03131db3966).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_look_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22301)

  **Call shape [`glmc_look_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22301):**

  ```lm2
  math\linear\cglm\glmc_look_lh_no(input_eye input_dir input_up input_dest)
  ```

  **C implementation:** [view_lh_no.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_no.c&lang=en#line-19)

  Source: [view_lh_no.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_lh_no.h&lang=en#line-22) · [LMX adapter: math.lm2:22283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22283) · [view_lh_no.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_no.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_da0f9b97139da85c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_look_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22309)

  **Call shape [`glmc_look_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22309):**

  ```lm2
  math\linear\cglm\glmc_look_lh_zo(input_eye input_dir input_up input_dest)
  ```

  **C implementation:** [view_lh_zo.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_zo.c&lang=en#line-19)

  Source: [view_lh_zo.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_lh_zo.h&lang=en#line-22) · [LMX adapter: math.lm2:22283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22283) · [view_lh_zo.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_zo.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_72722057c5b7d249).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_look_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22317)

  **Call shape [`glmc_look_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22317):**

  ```lm2
  math\linear\cglm\glmc_look_rh_no(input_eye input_dir input_up input_dest)
  ```

  **C implementation:** [view_rh_no.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_no.c&lang=en#line-19)

  Source: [view_rh_no.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_rh_no.h&lang=en#line-22) · [LMX adapter: math.lm2:22283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22283) · [view_rh_no.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_no.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bd36f3e349ed7d1d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_look_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22325)

  **Call shape [`glmc_look_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22325):**

  ```lm2
  math\linear\cglm\glmc_look_rh_zo(input_eye input_dir input_up input_dest)
  ```

  **C implementation:** [view_rh_zo.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_zo.c&lang=en#line-19)

  Source: [view_rh_zo.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_rh_zo.h&lang=en#line-22) · [LMX adapter: math.lm2:22283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22283) · [view_rh_zo.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_zo.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_634c47414b38d259).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_lookat`](../../docs/core_catalog/bindings/math.lm2#L22184)

  **Call shape [`glmc_lookat`](../../docs/core_catalog/bindings/math.lm2#L22184):**

  ```lm2
  math\linear\cglm\glmc_lookat(input_eye input_center input_up input_dest)
  ```

  **C implementation:** [cam.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-97)

  Source: [cam.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-76) · [LMX adapter: math.lm2:22174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22174) · [cam.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-97)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_44c30dcec7fa4334).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_lookat_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22192)

  **Call shape [`glmc_lookat_lh_no`](../../docs/core_catalog/bindings/math.lm2#L22192):**

  ```lm2
  math\linear\cglm\glmc_lookat_lh_no(input_eye input_center input_up input_dest)
  ```

  **C implementation:** [view_lh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_no.c&lang=en#line-13)

  Source: [view_lh_no.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_lh_no.h&lang=en#line-18) · [LMX adapter: math.lm2:22174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22174) · [view_lh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_no.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0f49562e06c2c4fe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_lookat_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22200)

  **Call shape [`glmc_lookat_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L22200):**

  ```lm2
  math\linear\cglm\glmc_lookat_lh_zo(input_eye input_center input_up input_dest)
  ```

  **C implementation:** [view_lh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_zo.c&lang=en#line-13)

  Source: [view_lh_zo.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_lh_zo.h&lang=en#line-18) · [LMX adapter: math.lm2:22174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22174) · [view_lh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_zo.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5289f6191f985b67).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_lookat_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22208)

  **Call shape [`glmc_lookat_rh_no`](../../docs/core_catalog/bindings/math.lm2#L22208):**

  ```lm2
  math\linear\cglm\glmc_lookat_rh_no(input_eye input_center input_up input_dest)
  ```

  **C implementation:** [view_rh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_no.c&lang=en#line-13)

  Source: [view_rh_no.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_rh_no.h&lang=en#line-18) · [LMX adapter: math.lm2:22174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22174) · [view_rh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_no.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_db91dabb6efacddc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_lookat_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22216)

  **Call shape [`glmc_lookat_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L22216):**

  ```lm2
  math\linear\cglm\glmc_lookat_rh_zo(input_eye input_center input_up input_dest)
  ```

  **C implementation:** [view_rh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_zo.c&lang=en#line-13)

  Source: [view_rh_zo.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_rh_zo.h&lang=en#line-18) · [LMX adapter: math.lm2:22174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22174) · [view_rh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_zo.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3dbb93641c527afc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_look`](../../docs/core_catalog/bindings/math.lm2#L27935)

  set up view matrix

  **Result:** result matrix

  **Call shape [`glms_look`](../../docs/core_catalog/bindings/math.lm2#L27935):**

  ```lm2
  math\linear\cglm\glms_look(input_eye input_dir input_up)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convenient wrapper for lookat: if you only have direction not target self
  then this might be useful. Because you need to get target from direction.

  NOTE: The UP vector must not be parallel to the line of sight from
  the eye point to the reference point

  </details>

  **Implementation in header:** [cam.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-387) · [LMX adapter: math.lm2:27924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27924)

  Source: [cam.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-371) · [LMX adapter: math.lm2:27924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27924) · [cam.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-387) · [LMX adapter: math.lm2:27924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27924)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_07414bc65cd43974).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_look_anyup`](../../docs/core_catalog/bindings/math.lm2#L27888)

  set up view matrix

  **Result:** result matrix

  **Call shape [`glms_look_anyup`](../../docs/core_catalog/bindings/math.lm2#L27888):**

  ```lm2
  math\linear\cglm\glms_look_anyup(input_eye input_dir)
  ```

  <a id="worked-capi_496b58c06f33d745"></a>
  **LMX example · `glms_look_anyup`**

  Collect the inputs of `glms_look_anyup` in one method description.

  ```lm2
  ReadGlmsLookAnyup:
      math\linear\cglm\vec3s: eye
      math\linear\cglm\vec3s: dir
      return: math\linear\cglm\mat4s
      run:
          return: math\linear\cglm\glms_look_anyup(eye dir)
  ```

  Calling `run` yields a `mat4s` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  convenient wrapper for look: if you only have direction and if you don't
  care what UP vector is then this might be useful to create view matrix

  </details>

  **Implementation in header:** [cam.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-411) · [LMX adapter: math.lm2:27879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27879)

  Source: [cam.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-399) · [LMX adapter: math.lm2:27879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27879) · [cam.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-411) · [LMX adapter: math.lm2:27879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27879)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_496b58c06f33d745).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L27896)

  set up view matrix with a left-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L27896):**

  ```lm2
  math\linear\cglm\glms_look_anyup_lh_no(input_eye input_dir)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convenient wrapper for look: if you only have direction and if you don't
  care what UP vector is then this might be useful to create view matrix

  </details>

  **Implementation in header:** [view_lh_no.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_no.h&lang=en#line-83) · [LMX adapter: math.lm2:27879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27879)

  Source: [view_lh_no.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_no.h&lang=en#line-69) · [LMX adapter: math.lm2:27879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27879) · [view_lh_no.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_no.h&lang=en#line-83) · [LMX adapter: math.lm2:27879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-27879)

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

- [`math\linear\ortho`](../../docs/core_catalog/bindings/math.lm2#L14024)

  set up orthographic projection matrix

  **Call shape [`glm_ortho`](../../docs/core_catalog/bindings/math.lm2#L14024):**

  ```lm2
  math\linear\cglm\ortho(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Implementation in header:** [cam.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-135) · [LMX adapter: math.lm2:13837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13837)

  Source: [cam.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-122) · [LMX adapter: math.lm2:13837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13837) · [cam.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-135) · [LMX adapter: math.lm2:13837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13837)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b39551fd5d29e222).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_aabb`](../../docs/core_catalog/bindings/math.lm2#L21115)

  set up orthographic projection matrix using bounding box

  **Call shape [`glm_ortho_aabb`](../../docs/core_catalog/bindings/math.lm2#L21115):**

  ```lm2
  math\linear\cglm\ortho_aabb(input_box input_dest)
  ```

  <a id="worked-capi_dd6c4c6d3981d09f"></a>
  **LMX example · `glm_ortho_aabb`**

  Count calls to `ortho_aabb` while processing the next item.

  ```lm2
  if: hasItem
      math\linear\cglm\ortho_aabb(box dest)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [cam.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-160) · [LMX adapter: math.lm2:21078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21078)

  Source: [cam.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-150) · [LMX adapter: math.lm2:21078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21078) · [cam.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-160) · [LMX adapter: math.lm2:21078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21078)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dd6c4c6d3981d09f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_aabb_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21123)

  set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_ortho_aabb_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21123):**

  ```lm2
  math\linear\cglm\ortho_aabb_lh_no(input_box input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_lh_no.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=en#line-83) · [LMX adapter: math.lm2:21078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21078)

  Source: [ortho_lh_no.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=en#line-71) · [LMX adapter: math.lm2:21078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21078) · [ortho_lh_no.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=en#line-83) · [LMX adapter: math.lm2:21078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21078)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a5b660e4528b0ac3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21131)

  set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21131):**

  ```lm2
  math\linear\cglm\ortho_aabb_lh_zo(input_box input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_lh_zo.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-81) · [LMX adapter: math.lm2:21078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21078)

  Source: [ortho_lh_zo.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-70) · [LMX adapter: math.lm2:21078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21078) · [ortho_lh_zo.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-81) · [LMX adapter: math.lm2:21078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21078)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4354c1ea6db8bec1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_aabb_p`](../../docs/core_catalog/bindings/math.lm2#L20993)

  set up orthographic projection matrix using bounding box

  **Call shape [`glm_ortho_aabb_p`](../../docs/core_catalog/bindings/math.lm2#L20993):**

  ```lm2
  math\linear\cglm\ortho_aabb_p(input_box input_padding input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [cam.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-183) · [LMX adapter: math.lm2:20914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20914)

  Source: [cam.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-172) · [LMX adapter: math.lm2:20914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20914) · [cam.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-183) · [LMX adapter: math.lm2:20914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20914)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_362a3f5cf47f9eaa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21002)

  set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21002):**

  ```lm2
  math\linear\cglm\ortho_aabb_p_lh_no(input_box input_padding input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_lh_no.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=en#line-103) · [LMX adapter: math.lm2:20914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20914)

  Source: [ortho_lh_no.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=en#line-90) · [LMX adapter: math.lm2:20914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20914) · [ortho_lh_no.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=en#line-103) · [LMX adapter: math.lm2:20914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20914)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e7abc0eb6f8d9fb2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21011)

  set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21011):**

  ```lm2
  math\linear\cglm\ortho_aabb_p_lh_zo(input_box input_padding input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_lh_zo.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-100) · [LMX adapter: math.lm2:20914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20914)

  Source: [ortho_lh_zo.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-88) · [LMX adapter: math.lm2:20914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20914) · [ortho_lh_zo.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-100) · [LMX adapter: math.lm2:20914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20914)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2289b34170d58b99).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21020)

  set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21020):**

  ```lm2
  math\linear\cglm\ortho_aabb_p_rh_no(input_box input_padding input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_rh_no.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=en#line-103) · [LMX adapter: math.lm2:20914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20914)

  Source: [ortho_rh_no.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=en#line-90) · [LMX adapter: math.lm2:20914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20914) · [ortho_rh_no.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=en#line-103) · [LMX adapter: math.lm2:20914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20914)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d144793966157c1f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21029)

  set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space with depth values from zero to one.

  **Call shape [`glm_ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21029):**

  ```lm2
  math\linear\cglm\ortho_aabb_p_rh_zo(input_box input_padding input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_rh_zo.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-102) · [LMX adapter: math.lm2:20914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20914)

  Source: [ortho_rh_zo.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-89) · [LMX adapter: math.lm2:20914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20914) · [ortho_rh_zo.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-102) · [LMX adapter: math.lm2:20914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20914)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9de26043316ed8d1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_aabb_pz`](../../docs/core_catalog/bindings/math.lm2#L21037)

  set up orthographic projection matrix using bounding box

  **Call shape [`glm_ortho_aabb_pz`](../../docs/core_catalog/bindings/math.lm2#L21037):**

  ```lm2
  math\linear\cglm\ortho_aabb_pz(input_box input_padding input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [cam.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-206) · [LMX adapter: math.lm2:20914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20914)

  Source: [cam.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-195) · [LMX adapter: math.lm2:20914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20914) · [cam.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-206) · [LMX adapter: math.lm2:20914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20914)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6455a65d31d421de).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21046)

  set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21046):**

  ```lm2
  math\linear\cglm\ortho_aabb_pz_lh_no(input_box input_padding input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_lh_no.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=en#line-123) · [LMX adapter: math.lm2:20914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20914)

  Source: [ortho_lh_no.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=en#line-110) · [LMX adapter: math.lm2:20914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20914) · [ortho_lh_no.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=en#line-123) · [LMX adapter: math.lm2:20914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20914)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0b91b78e35cc0f73).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21055)

  set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21055):**

  ```lm2
  math\linear\cglm\ortho_aabb_pz_lh_zo(input_box input_padding input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_lh_zo.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-119) · [LMX adapter: math.lm2:20914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20914)

  Source: [ortho_lh_zo.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-107) · [LMX adapter: math.lm2:20914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20914) · [ortho_lh_zo.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-119) · [LMX adapter: math.lm2:20914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20914)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_332e344bc3bd6db9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21064)

  set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21064):**

  ```lm2
  math\linear\cglm\ortho_aabb_pz_rh_no(input_box input_padding input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_rh_no.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=en#line-123) · [LMX adapter: math.lm2:20914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20914)

  Source: [ortho_rh_no.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=en#line-110) · [LMX adapter: math.lm2:20914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20914) · [ortho_rh_no.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=en#line-123) · [LMX adapter: math.lm2:20914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20914)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8c0591b5b1a14e2b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21073)

  set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space with depth values from zero to one.

  **Call shape [`glm_ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21073):**

  ```lm2
  math\linear\cglm\ortho_aabb_pz_rh_zo(input_box input_padding input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_rh_zo.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-122) · [LMX adapter: math.lm2:20914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20914)

  Source: [ortho_rh_zo.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-109) · [LMX adapter: math.lm2:20914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20914) · [ortho_rh_zo.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-122) · [LMX adapter: math.lm2:20914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20914)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c2a12d64802b6907).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_aabb_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21139)

  set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_ortho_aabb_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21139):**

  ```lm2
  math\linear\cglm\ortho_aabb_rh_no(input_box input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_rh_no.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=en#line-83) · [LMX adapter: math.lm2:21078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21078)

  Source: [ortho_rh_no.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=en#line-71) · [LMX adapter: math.lm2:21078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21078) · [ortho_rh_no.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=en#line-83) · [LMX adapter: math.lm2:21078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21078)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d6002f4ffd13a935).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21147)

  set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space with depth values from zero to one.

  **Call shape [`glm_ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21147):**

  ```lm2
  math\linear\cglm\ortho_aabb_rh_zo(input_box input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_rh_zo.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-82) · [LMX adapter: math.lm2:21078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21078)

  Source: [ortho_rh_zo.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-70) · [LMX adapter: math.lm2:21078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21078) · [ortho_rh_zo.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-82) · [LMX adapter: math.lm2:21078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21078)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dfea6b562c78cb49).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_default`](../../docs/core_catalog/bindings/math.lm2#L14523)

  set up unit orthographic projection matrix

  **Call shape [`glm_ortho_default`](../../docs/core_catalog/bindings/math.lm2#L14523):**

  ```lm2
  math\linear\cglm\ortho_default(input_aspect input_dest)
  ```

  **Implementation in header:** [cam.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-226) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474)

  Source: [cam.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-218) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474) · [cam.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-226) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_398c3c0a19c42acb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14530)

  set up unit orthographic projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_ortho_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14530):**

  ```lm2
  math\linear\cglm\ortho_default_lh_no(input_aspect input_dest)
  ```

  **Implementation in header:** [ortho_lh_no.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=en#line-140) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474)

  Source: [ortho_lh_no.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=en#line-130) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474) · [ortho_lh_no.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=en#line-140) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e0030ee2354a3908).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14537)

  set up unit orthographic projection matrix with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_ortho_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14537):**

  ```lm2
  math\linear\cglm\ortho_default_lh_zo(input_aspect input_dest)
  ```

  **Implementation in header:** [ortho_lh_zo.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-135) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474)

  Source: [ortho_lh_zo.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-126) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474) · [ortho_lh_zo.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-135) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6caf355f8b303a9a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14544)

  set up unit orthographic projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_ortho_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14544):**

  ```lm2
  math\linear\cglm\ortho_default_rh_no(input_aspect input_dest)
  ```

  **Implementation in header:** [ortho_rh_no.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=en#line-140) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474)

  Source: [ortho_rh_no.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=en#line-130) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474) · [ortho_rh_no.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=en#line-140) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bb38259a4baf81b2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14551)

  set up unit orthographic projection matrix with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_ortho_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14551):**

  ```lm2
  math\linear\cglm\ortho_default_rh_zo(input_aspect input_dest)
  ```

  **Implementation in header:** [ortho_rh_zo.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-138) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474)

  Source: [ortho_rh_zo.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-129) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474) · [ortho_rh_zo.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-138) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_18157cec2885afea).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_default_s`](../../docs/core_catalog/bindings/math.lm2#L14351)

  set up orthographic projection matrix with given CUBE size

  **Call shape [`glm_ortho_default_s`](../../docs/core_catalog/bindings/math.lm2#L14351):**

  ```lm2
  math\linear\cglm\ortho_default_s(input_aspect input_size input_dest)
  ```

  **Implementation in header:** [cam.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-247) · [LMX adapter: math.lm2:14307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14307)

  Source: [cam.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-238) · [LMX adapter: math.lm2:14307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14307) · [cam.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-247) · [LMX adapter: math.lm2:14307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14307)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fcf1c674d7643860).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_default_s_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14360)

  set up orthographic projection matrix with given CUBE size with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_ortho_default_s_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14360):**

  ```lm2
  math\linear\cglm\ortho_default_s_lh_no(input_aspect input_size input_dest)
  ```

  **Implementation in header:** [ortho_lh_no.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=en#line-162) · [LMX adapter: math.lm2:14307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14307)

  Source: [ortho_lh_no.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=en#line-151) · [LMX adapter: math.lm2:14307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14307) · [ortho_lh_no.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=en#line-162) · [LMX adapter: math.lm2:14307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14307)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ee0b53723ba8be75).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14369)

  set up orthographic projection matrix with given CUBE size with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14369):**

  ```lm2
  math\linear\cglm\ortho_default_s_lh_zo(input_aspect input_size input_dest)
  ```

  **Implementation in header:** [ortho_lh_zo.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-156) · [LMX adapter: math.lm2:14307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14307)

  Source: [ortho_lh_zo.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-146) · [LMX adapter: math.lm2:14307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14307) · [ortho_lh_zo.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-156) · [LMX adapter: math.lm2:14307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14307)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e36aa5ac0949e0f0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_default_s_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14378)

  set up orthographic projection matrix with given CUBE size with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_ortho_default_s_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14378):**

  ```lm2
  math\linear\cglm\ortho_default_s_rh_no(input_aspect input_size input_dest)
  ```

  **Implementation in header:** [ortho_rh_no.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=en#line-162) · [LMX adapter: math.lm2:14307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14307)

  Source: [ortho_rh_no.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=en#line-151) · [LMX adapter: math.lm2:14307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14307) · [ortho_rh_no.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=en#line-162) · [LMX adapter: math.lm2:14307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14307)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3942e680a2a82936).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14387)

  set up orthographic projection matrix with given CUBE size with a right-hand coordinate system and a clip-space with depth values from zero to one.

  **Call shape [`glm_ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14387):**

  ```lm2
  math\linear\cglm\ortho_default_s_rh_zo(input_aspect input_size input_dest)
  ```

  **Implementation in header:** [ortho_rh_zo.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-160) · [LMX adapter: math.lm2:14307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14307)

  Source: [ortho_rh_zo.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-149) · [LMX adapter: math.lm2:14307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14307) · [ortho_rh_zo.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-160) · [LMX adapter: math.lm2:14307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14307)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7865244db599d184).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14036)

  set up orthographic projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_ortho_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14036):**

  ```lm2
  math\linear\cglm\ortho_lh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Implementation in header:** [ortho_lh_no.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=en#line-50) · [LMX adapter: math.lm2:13837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13837)

  Source: [ortho_lh_no.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=en#line-35) · [LMX adapter: math.lm2:13837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13837) · [ortho_lh_no.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=en#line-50) · [LMX adapter: math.lm2:13837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13837)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d1e64bdacfd85349).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14048)

  set up orthographic projection matrix with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_ortho_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14048):**

  ```lm2
  math\linear\cglm\ortho_lh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Implementation in header:** [ortho_lh_zo.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-49) · [LMX adapter: math.lm2:13837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13837)

  Source: [ortho_lh_zo.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-35) · [LMX adapter: math.lm2:13837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13837) · [ortho_lh_zo.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-49) · [LMX adapter: math.lm2:13837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13837)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d20aa1234c0e7c36).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14060)

  set up orthographic projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_ortho_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14060):**

  ```lm2
  math\linear\cglm\ortho_rh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Implementation in header:** [ortho_rh_no.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=en#line-50) · [LMX adapter: math.lm2:13837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13837)

  Source: [ortho_rh_no.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=en#line-35) · [LMX adapter: math.lm2:13837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13837) · [ortho_rh_no.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=en#line-50) · [LMX adapter: math.lm2:13837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13837)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_63e8c639f9c78759).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\ortho_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14072)

  set up orthographic projection matrix with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_ortho_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14072):**

  ```lm2
  math\linear\cglm\ortho_rh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Implementation in header:** [ortho_rh_zo.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-49) · [LMX adapter: math.lm2:13837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13837)

  Source: [ortho_rh_zo.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-35) · [LMX adapter: math.lm2:13837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13837) · [ortho_rh_zo.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-49) · [LMX adapter: math.lm2:13837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13837)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1c1d03ef3b0252b2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho`](../../docs/core_catalog/bindings/math.lm2#L13968)

  **Call shape [`glmc_ortho`](../../docs/core_catalog/bindings/math.lm2#L13968):**

  ```lm2
  math\linear\cglm\glmc_ortho(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **C implementation:** [cam.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-22)

  Source: [cam.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-25) · [LMX adapter: math.lm2:13837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13837) · [cam.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-22)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5661efce0a541f12).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_aabb`](../../docs/core_catalog/bindings/math.lm2#L21084)

  **Call shape [`glmc_ortho_aabb`](../../docs/core_catalog/bindings/math.lm2#L21084):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb(input_box input_dest)
  ```

  **C implementation:** [cam.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-31)

  Source: [cam.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-32) · [LMX adapter: math.lm2:21078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21078) · [cam.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_99fa5debef67fb7d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_aabb_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21090)

  **Call shape [`glmc_ortho_aabb_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21090):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_lh_no(input_box input_dest)
  ```

  **C implementation:** [ortho_lh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=en#line-25)

  Source: [ortho_lh_no.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_no.h&lang=en#line-25) · [LMX adapter: math.lm2:21078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21078) · [ortho_lh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_10e0b028afc7c95f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21096)

  **Call shape [`glmc_ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21096):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_lh_zo(input_box input_dest)
  ```

  **C implementation:** [ortho_lh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=en#line-25)

  Source: [ortho_lh_zo.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-25) · [LMX adapter: math.lm2:21078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21078) · [ortho_lh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0de83c181141776d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_aabb_p`](../../docs/core_catalog/bindings/math.lm2#L20922)

  **Call shape [`glmc_ortho_aabb_p`](../../docs/core_catalog/bindings/math.lm2#L20922):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_p(input_box input_padding input_dest)
  ```

  **C implementation:** [cam.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-37)

  Source: [cam.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-36) · [LMX adapter: math.lm2:20914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20914) · [cam.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0a4031173da9ebb4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20929)

  **Call shape [`glmc_ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20929):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_p_lh_no(input_box input_padding input_dest)
  ```

  **C implementation:** [ortho_lh_no.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=en#line-31)

  Source: [ortho_lh_no.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_no.h&lang=en#line-29) · [LMX adapter: math.lm2:20914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20914) · [ortho_lh_no.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_46f7dd0b8921425b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20936)

  **Call shape [`glmc_ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20936):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_p_lh_zo(input_box input_padding input_dest)
  ```

  **C implementation:** [ortho_lh_zo.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=en#line-31)

  Source: [ortho_lh_zo.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-29) · [LMX adapter: math.lm2:20914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20914) · [ortho_lh_zo.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_76eca5cd1f2fc542).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20943)

  **Call shape [`glmc_ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20943):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_p_rh_no(input_box input_padding input_dest)
  ```

  **C implementation:** [ortho_rh_no.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=en#line-31)

  Source: [ortho_rh_no.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_no.h&lang=en#line-29) · [LMX adapter: math.lm2:20914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20914) · [ortho_rh_no.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_848377dbb7783d7d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20950)

  **Call shape [`glmc_ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20950):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_p_rh_zo(input_box input_padding input_dest)
  ```

  **C implementation:** [ortho_rh_zo.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=en#line-31)

  Source: [ortho_rh_zo.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-29) · [LMX adapter: math.lm2:20914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20914) · [ortho_rh_zo.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e5d1c41b4bc51b16).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_aabb_pz`](../../docs/core_catalog/bindings/math.lm2#L20957)

  **Call shape [`glmc_ortho_aabb_pz`](../../docs/core_catalog/bindings/math.lm2#L20957):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_pz(input_box input_padding input_dest)
  ```

  **C implementation:** [cam.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-43)

  Source: [cam.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-40) · [LMX adapter: math.lm2:20914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20914) · [cam.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e9895cedc6e4a39b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20964)

  **Call shape [`glmc_ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20964):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_pz_lh_no(input_box input_padding input_dest)
  ```

  **C implementation:** [ortho_lh_no.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=en#line-37)

  Source: [ortho_lh_no.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_no.h&lang=en#line-33) · [LMX adapter: math.lm2:20914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20914) · [ortho_lh_no.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8859388d32f78d58).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20971)

  **Call shape [`glmc_ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20971):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_pz_lh_zo(input_box input_padding input_dest)
  ```

  **C implementation:** [ortho_lh_zo.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=en#line-37)

  Source: [ortho_lh_zo.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-33) · [LMX adapter: math.lm2:20914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20914) · [ortho_lh_zo.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d871ae2ba476223c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20978)

  **Call shape [`glmc_ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20978):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_pz_rh_no(input_box input_padding input_dest)
  ```

  **C implementation:** [ortho_rh_no.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=en#line-37)

  Source: [ortho_rh_no.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_no.h&lang=en#line-33) · [LMX adapter: math.lm2:20914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20914) · [ortho_rh_no.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6fb27d5fd368371a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20985)

  **Call shape [`glmc_ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20985):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_pz_rh_zo(input_box input_padding input_dest)
  ```

  **C implementation:** [ortho_rh_zo.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=en#line-37)

  Source: [ortho_rh_zo.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-33) · [LMX adapter: math.lm2:20914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20914) · [ortho_rh_zo.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d6effd72bdbdc149).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_aabb_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21102)

  **Call shape [`glmc_ortho_aabb_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21102):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_rh_no(input_box input_dest)
  ```

  **C implementation:** [ortho_rh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=en#line-25)

  Source: [ortho_rh_no.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_no.h&lang=en#line-25) · [LMX adapter: math.lm2:21078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21078) · [ortho_rh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0aa1247ddbac458f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21108)

  **Call shape [`glmc_ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21108):**

  ```lm2
  math\linear\cglm\glmc_ortho_aabb_rh_zo(input_box input_dest)
  ```

  **C implementation:** [ortho_rh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=en#line-25)

  Source: [ortho_rh_zo.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-25) · [LMX adapter: math.lm2:21078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21078) · [ortho_rh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_155349e974cc0eb6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_default`](../../docs/core_catalog/bindings/math.lm2#L14480)

  **Call shape [`glmc_ortho_default`](../../docs/core_catalog/bindings/math.lm2#L14480):**

  ```lm2
  math\linear\cglm\glmc_ortho_default(input_aspect input_dest)
  ```

  **C implementation:** [cam.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-49)

  Source: [cam.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-44) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474) · [cam.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a0e21b9a85d921a6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14486)

  **Call shape [`glmc_ortho_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14486):**

  ```lm2
  math\linear\cglm\glmc_ortho_default_lh_no(input_aspect input_dest)
  ```

  **C implementation:** [ortho_lh_no.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=en#line-43)

  Source: [ortho_lh_no.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_no.h&lang=en#line-37) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474) · [ortho_lh_no.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fba5ab4663cc4efb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14492)

  **Call shape [`glmc_ortho_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14492):**

  ```lm2
  math\linear\cglm\glmc_ortho_default_lh_zo(input_aspect input_dest)
  ```

  **C implementation:** [ortho_lh_zo.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=en#line-43)

  Source: [ortho_lh_zo.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-37) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474) · [ortho_lh_zo.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d031319db660fdfe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14498)

  **Call shape [`glmc_ortho_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14498):**

  ```lm2
  math\linear\cglm\glmc_ortho_default_rh_no(input_aspect input_dest)
  ```

  **C implementation:** [ortho_rh_no.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=en#line-43)

  Source: [ortho_rh_no.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_no.h&lang=en#line-37) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474) · [ortho_rh_no.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6a1a1ca4d0b3fef3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14504)

  **Call shape [`glmc_ortho_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14504):**

  ```lm2
  math\linear\cglm\glmc_ortho_default_rh_zo(input_aspect input_dest)
  ```

  **C implementation:** [ortho_rh_zo.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=en#line-43)

  Source: [ortho_rh_zo.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-37) · [LMX adapter: math.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14474) · [ortho_rh_zo.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_58b9c77814fbbfd9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_default_s`](../../docs/core_catalog/bindings/math.lm2#L14315)

  **Call shape [`glmc_ortho_default_s`](../../docs/core_catalog/bindings/math.lm2#L14315):**

  ```lm2
  math\linear\cglm\glmc_ortho_default_s(input_aspect input_size input_dest)
  ```

  **C implementation:** [cam.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-55)

  Source: [cam.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-48) · [LMX adapter: math.lm2:14307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14307) · [cam.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-55)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5a3fc657ece46677).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_default_s_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14322)

  **Call shape [`glmc_ortho_default_s_lh_no`](../../docs/core_catalog/bindings/math.lm2#L14322):**

  ```lm2
  math\linear\cglm\glmc_ortho_default_s_lh_no(input_aspect input_size input_dest)
  ```

  **C implementation:** [ortho_lh_no.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=en#line-49)

  Source: [ortho_lh_no.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_no.h&lang=en#line-41) · [LMX adapter: math.lm2:14307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14307) · [ortho_lh_no.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7ff6e62a7d268c0b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14329)

  **Call shape [`glmc_ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L14329):**

  ```lm2
  math\linear\cglm\glmc_ortho_default_s_lh_zo(input_aspect input_size input_dest)
  ```

  **C implementation:** [ortho_lh_zo.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=en#line-49)

  Source: [ortho_lh_zo.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-41) · [LMX adapter: math.lm2:14307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14307) · [ortho_lh_zo.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c45bc05c0b5f5ee8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_default_s_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14336)

  **Call shape [`glmc_ortho_default_s_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14336):**

  ```lm2
  math\linear\cglm\glmc_ortho_default_s_rh_no(input_aspect input_size input_dest)
  ```

  **C implementation:** [ortho_rh_no.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=en#line-49)

  Source: [ortho_rh_no.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_no.h&lang=en#line-41) · [LMX adapter: math.lm2:14307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14307) · [ortho_rh_no.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0b02f84a54d9389a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14343)

  **Call shape [`glmc_ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14343):**

  ```lm2
  math\linear\cglm\glmc_ortho_default_s_rh_zo(input_aspect input_size input_dest)
  ```

  **C implementation:** [ortho_rh_zo.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=en#line-49)

  Source: [ortho_rh_zo.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-41) · [LMX adapter: math.lm2:14307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-14307) · [ortho_rh_zo.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c1eec311aef6ee01).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13979)

  **Call shape [`glmc_ortho_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13979):**

  ```lm2
  math\linear\cglm\glmc_ortho_lh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **C implementation:** [ortho_lh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=en#line-13)

  Source: [ortho_lh_no.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_no.h&lang=en#line-18) · [LMX adapter: math.lm2:13837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13837) · [ortho_lh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5cadf38f3ab236f2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13990)

  **Call shape [`glmc_ortho_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13990):**

  ```lm2
  math\linear\cglm\glmc_ortho_lh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **C implementation:** [ortho_lh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=en#line-13)

  Source: [ortho_lh_zo.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-18) · [LMX adapter: math.lm2:13837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13837) · [ortho_lh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f829ca7f5194739d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14001)

  **Call shape [`glmc_ortho_rh_no`](../../docs/core_catalog/bindings/math.lm2#L14001):**

  ```lm2
  math\linear\cglm\glmc_ortho_rh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **C implementation:** [ortho_rh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=en#line-13)

  Source: [ortho_rh_no.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_no.h&lang=en#line-18) · [LMX adapter: math.lm2:13837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13837) · [ortho_rh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4fc2c14391ee74ba).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ortho_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14012)

  **Call shape [`glmc_ortho_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L14012):**

  ```lm2
  math\linear\cglm\glmc_ortho_rh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **C implementation:** [ortho_rh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=en#line-13)

  Source: [ortho_rh_zo.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-18) · [LMX adapter: math.lm2:13837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13837) · [ortho_rh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9bf4fd96372c3436).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

<a id="family-decompose"></a>
### Parameters of an existing transform

| Arguments | Meaning and use |
| --- | --- |
| `proj` | Existing 4 × 4 projection matrix whose parameters are extracted. |
| `nearZ`, `farZ`, `top`, `bottom`, `left`, `right`, `dest` | Output locations for plane distances or the decomposed parameter array. |
| `fovy` | Vertical field of view in radians when computing plane sizes. |

- [`math\linear\persp_aspect`](../../docs/core_catalog/bindings/math.lm2#L13195)

  returns aspect ratio of perspective projection

  **Call shape [`glm_persp_aspect`](../../docs/core_catalog/bindings/math.lm2#L13195):**

  ```lm2
  math\linear\cglm\persp_aspect(input_proj)
  ```

  **Implementation in header:** [persp.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp.h&lang=en#line-44) · [LMX adapter: math.lm2:13139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13139)

  Source: [persp.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp.h&lang=en#line-37) · [LMX adapter: math.lm2:13139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13139) · [persp.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp.h&lang=en#line-44) · [LMX adapter: math.lm2:13139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13139)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0369d40ebb0d315e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_aspect_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13201)

  returns aspect ratio of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_persp_aspect_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13201):**

  ```lm2
  math\linear\cglm\persp_aspect_lh_no(input_proj)
  ```

  **Implementation in header:** [persp_lh_no.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-438) · [LMX adapter: math.lm2:13139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13139)

  Source: [persp_lh_no.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-430) · [LMX adapter: math.lm2:13139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13139) · [persp_lh_no.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-438) · [LMX adapter: math.lm2:13139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13139)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_485817b3aa1cd6b7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_aspect_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13207)

  returns aspect ratio of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_persp_aspect_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13207):**

  ```lm2
  math\linear\cglm\persp_aspect_lh_zo(input_proj)
  ```

  **Implementation in header:** [persp_lh_zo.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-431) · [LMX adapter: math.lm2:13139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13139)

  Source: [persp_lh_zo.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-423) · [LMX adapter: math.lm2:13139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13139) · [persp_lh_zo.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-431) · [LMX adapter: math.lm2:13139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13139)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_210cfbe50f1085d0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_aspect_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13213)

  returns aspect ratio of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_persp_aspect_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13213):**

  ```lm2
  math\linear\cglm\persp_aspect_rh_no(input_proj)
  ```

  **Implementation in header:** [persp_rh_no.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-438) · [LMX adapter: math.lm2:13139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13139)

  Source: [persp_rh_no.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-430) · [LMX adapter: math.lm2:13139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13139) · [persp_rh_no.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-438) · [LMX adapter: math.lm2:13139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13139)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4f48a03e3a691572).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_aspect_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13219)

  returns aspect ratio of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_persp_aspect_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13219):**

  ```lm2
  math\linear\cglm\persp_aspect_rh_zo(input_proj)
  ```

  **Implementation in header:** [persp_rh_zo.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-433) · [LMX adapter: math.lm2:13139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13139)

  Source: [persp_rh_zo.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-425) · [LMX adapter: math.lm2:13139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13139) · [persp_rh_zo.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-433) · [LMX adapter: math.lm2:13139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13139)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_85224c115c413598).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp`](../../docs/core_catalog/bindings/math.lm2#L18241)

  decomposes frustum values of perspective projection.

  **Call shape [`glm_persp_decomp`](../../docs/core_catalog/bindings/math.lm2#L18241):**

  ```lm2
  math\linear\cglm\persp_decomp(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Implementation in header:** [cam.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-463) · [LMX adapter: math.lm2:18169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18169)

  Source: [cam.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-450) · [LMX adapter: math.lm2:18169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18169) · [cam.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-463) · [LMX adapter: math.lm2:18169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18169)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_375428a1a55411f3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_far`](../../docs/core_catalog/bindings/math.lm2#L17812)

  decomposes far value of perspective projection.

  **Call shape [`glm_persp_decomp_far`](../../docs/core_catalog/bindings/math.lm2#L17812):**

  ```lm2
  math\linear\cglm\persp_decomp_far(input_proj input_farZ)
  ```

  **Implementation in header:** [cam.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-577) · [LMX adapter: math.lm2:17775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17775)

  Source: [cam.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-569) · [LMX adapter: math.lm2:17775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17775) · [cam.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-577) · [LMX adapter: math.lm2:17775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17775)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fd28a26fb552c99c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17819)

  decomposes far value of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17819):**

  ```lm2
  math\linear\cglm\persp_decomp_far_lh_no(input_proj input_farZ)
  ```

  **Implementation in header:** [persp_lh_no.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-372) · [LMX adapter: math.lm2:17775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17775)

  Source: [persp_lh_no.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-362) · [LMX adapter: math.lm2:17775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17775) · [persp_lh_no.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-372) · [LMX adapter: math.lm2:17775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17775)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_809bb97a291834de).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17827)

  decomposes far value of perspective projection with angle values with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17827):**

  ```lm2
  math\linear\cglm\persp_decomp_far_lh_zo(input_proj input_farZ)
  ```

  **Implementation in header:** [persp_lh_zo.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-365) · [LMX adapter: math.lm2:17775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17775)

  Source: [persp_lh_zo.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-355) · [LMX adapter: math.lm2:17775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17775) · [persp_lh_zo.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-365) · [LMX adapter: math.lm2:17775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17775)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2ced23dc5159e2ec).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17834)

  decomposes far value of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17834):**

  ```lm2
  math\linear\cglm\persp_decomp_far_rh_no(input_proj input_farZ)
  ```

  **Implementation in header:** [persp_rh_no.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-372) · [LMX adapter: math.lm2:17775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17775)

  Source: [persp_rh_no.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-362) · [LMX adapter: math.lm2:17775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17775) · [persp_rh_no.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-372) · [LMX adapter: math.lm2:17775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17775)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_742becf391f2261a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17842)

  decomposes far value of perspective projection with angle values with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17842):**

  ```lm2
  math\linear\cglm\persp_decomp_far_rh_zo(input_proj input_farZ)
  ```

  **Implementation in header:** [persp_rh_zo.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-367) · [LMX adapter: math.lm2:17775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17775)

  Source: [persp_rh_zo.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-357) · [LMX adapter: math.lm2:17775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17775) · [persp_rh_zo.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-367) · [LMX adapter: math.lm2:17775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17775)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5b582a6b3686268c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18254)

  decomposes frustum values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_persp_decomp_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18254):**

  ```lm2
  math\linear\cglm\persp_decomp_lh_no(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Implementation in header:** [persp_lh_no.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-242) · [LMX adapter: math.lm2:18169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18169)

  Source: [persp_lh_no.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-227) · [LMX adapter: math.lm2:18169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18169) · [persp_lh_no.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-242) · [LMX adapter: math.lm2:18169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18169)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ac9cd5869eb054e3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18267)

  decomposes frustum values of perspective projection with angle values with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_persp_decomp_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18267):**

  ```lm2
  math\linear\cglm\persp_decomp_lh_zo(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Implementation in header:** [persp_lh_zo.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-239) · [LMX adapter: math.lm2:18169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18169)

  Source: [persp_lh_zo.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-224) · [LMX adapter: math.lm2:18169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18169) · [persp_lh_zo.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-239) · [LMX adapter: math.lm2:18169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18169)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9f44a5b57f8ee4c8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_near`](../../docs/core_catalog/bindings/math.lm2#L17883)

  decomposes near value of perspective projection.

  **Call shape [`glm_persp_decomp_near`](../../docs/core_catalog/bindings/math.lm2#L17883):**

  ```lm2
  math\linear\cglm\persp_decomp_near(input_proj input_nearZ)
  ```

  **Implementation in header:** [cam.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-597) · [LMX adapter: math.lm2:17846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17846)

  Source: [cam.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-589) · [LMX adapter: math.lm2:17846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17846) · [cam.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-597) · [LMX adapter: math.lm2:17846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17846)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8920397baa7eca7d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17890)

  decomposes near value of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17890):**

  ```lm2
  math\linear\cglm\persp_decomp_near_lh_no(input_proj input_nearZ)
  ```

  **Implementation in header:** [persp_lh_no.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-386) · [LMX adapter: math.lm2:17846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17846)

  Source: [persp_lh_no.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-376) · [LMX adapter: math.lm2:17846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17846) · [persp_lh_no.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-386) · [LMX adapter: math.lm2:17846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17846)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_76989286f05c7ca7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17898)

  decomposes near value of perspective projection with angle values with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17898):**

  ```lm2
  math\linear\cglm\persp_decomp_near_lh_zo(input_proj input_nearZ)
  ```

  **Implementation in header:** [persp_lh_zo.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-379) · [LMX adapter: math.lm2:17846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17846)

  Source: [persp_lh_zo.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-369) · [LMX adapter: math.lm2:17846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17846) · [persp_lh_zo.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-379) · [LMX adapter: math.lm2:17846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17846)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_922e119386ef4fad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17905)

  decomposes near value of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17905):**

  ```lm2
  math\linear\cglm\persp_decomp_near_rh_no(input_proj input_nearZ)
  ```

  **Implementation in header:** [persp_rh_no.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-386) · [LMX adapter: math.lm2:17846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17846)

  Source: [persp_rh_no.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-376) · [LMX adapter: math.lm2:17846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17846) · [persp_rh_no.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-386) · [LMX adapter: math.lm2:17846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17846)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bf8030afa76202cf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17913)

  decomposes near value of perspective projection with angle values with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17913):**

  ```lm2
  math\linear\cglm\persp_decomp_near_rh_zo(input_proj input_nearZ)
  ```

  **Implementation in header:** [persp_rh_zo.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-381) · [LMX adapter: math.lm2:17846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17846)

  Source: [persp_rh_zo.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-371) · [LMX adapter: math.lm2:17846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17846) · [persp_rh_zo.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-381) · [LMX adapter: math.lm2:17846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17846)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5187fb000d2bb2c4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18280)

  decomposes frustum values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_persp_decomp_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18280):**

  ```lm2
  math\linear\cglm\persp_decomp_rh_no(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Implementation in header:** [persp_rh_no.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-242) · [LMX adapter: math.lm2:18169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18169)

  Source: [persp_rh_no.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-227) · [LMX adapter: math.lm2:18169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18169) · [persp_rh_no.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-242) · [LMX adapter: math.lm2:18169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18169)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7ee70d3c6c1ac3e9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18293)

  decomposes frustum values of perspective projection with angle values with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_persp_decomp_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18293):**

  ```lm2
  math\linear\cglm\persp_decomp_rh_zo(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Implementation in header:** [persp_rh_zo.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-239) · [LMX adapter: math.lm2:18169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18169)

  Source: [persp_rh_zo.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-224) · [LMX adapter: math.lm2:18169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18169) · [persp_rh_zo.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-239) · [LMX adapter: math.lm2:18169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18169)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_62951facf50a1a72).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_x`](../../docs/core_catalog/bindings/math.lm2#L17962)

  decomposes left and right values of perspective projection. x stands for x axis (left / right axis)

  **Call shape [`glm_persp_decomp_x`](../../docs/core_catalog/bindings/math.lm2#L17962):**

  ```lm2
  math\linear\cglm\persp_decomp_x(input_proj input_left input_right)
  ```

  **Implementation in header:** [cam.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-509) · [LMX adapter: math.lm2:17918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17918)

  Source: [cam.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-499) · [LMX adapter: math.lm2:17918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17918) · [cam.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-509) · [LMX adapter: math.lm2:17918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17918)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f59c698f52d76d37).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17971)

  decomposes left and right values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. x stands for x axis (left / right axis)

  **Call shape [`glm_persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17971):**

  ```lm2
  math\linear\cglm\persp_decomp_x_lh_no(input_proj input_left input_right)
  ```

  **Implementation in header:** [persp_lh_no.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-298) · [LMX adapter: math.lm2:17918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17918)

  Source: [persp_lh_no.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-286) · [LMX adapter: math.lm2:17918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17918) · [persp_lh_no.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-298) · [LMX adapter: math.lm2:17918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17918)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d74dff2aca5b2223).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17979)

  decomposes left and right values of perspective projection (ZO). x stands for x axis (left / right axis)

  **Call shape [`glm_persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17979):**

  ```lm2
  math\linear\cglm\persp_decomp_x_lh_zo(input_proj input_left input_right)
  ```

  **Implementation in header:** [persp_lh_zo.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-293) · [LMX adapter: math.lm2:17918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17918)

  Source: [persp_lh_zo.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-283) · [LMX adapter: math.lm2:17918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17918) · [persp_lh_zo.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-293) · [LMX adapter: math.lm2:17918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17918)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8f9728b1acac1658).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17988)

  decomposes left and right values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. x stands for x axis (left / right axis)

  **Call shape [`glm_persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17988):**

  ```lm2
  math\linear\cglm\persp_decomp_x_rh_no(input_proj input_left input_right)
  ```

  **Implementation in header:** [persp_rh_no.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-298) · [LMX adapter: math.lm2:17918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17918)

  Source: [persp_rh_no.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-286) · [LMX adapter: math.lm2:17918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17918) · [persp_rh_no.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-298) · [LMX adapter: math.lm2:17918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17918)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b69424bfd742bcdb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17996)

  decomposes left and right values of perspective projection (ZO). x stands for x axis (left / right axis)

  **Call shape [`glm_persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17996):**

  ```lm2
  math\linear\cglm\persp_decomp_x_rh_zo(input_proj input_left input_right)
  ```

  **Implementation in header:** [persp_rh_zo.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-293) · [LMX adapter: math.lm2:17918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17918)

  Source: [persp_rh_zo.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-283) · [LMX adapter: math.lm2:17918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17918) · [persp_rh_zo.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-293) · [LMX adapter: math.lm2:17918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17918)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e40fa2e0a4374f6f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_y`](../../docs/core_catalog/bindings/math.lm2#L18128)

  decomposes top and bottom values of perspective projection. y stands for y axis (top / bottom axis)

  **Call shape [`glm_persp_decomp_y`](../../docs/core_catalog/bindings/math.lm2#L18128):**

  ```lm2
  math\linear\cglm\persp_decomp_y(input_proj input_top input_bottom)
  ```

  **Implementation in header:** [cam.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-533) · [LMX adapter: math.lm2:18084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18084)

  Source: [cam.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-523) · [LMX adapter: math.lm2:18084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18084) · [cam.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-533) · [LMX adapter: math.lm2:18084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18084)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1b053727468b81b9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18137)

  decomposes top and bottom values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. y stands for y axis (top / bottom axis)

  **Call shape [`glm_persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18137):**

  ```lm2
  math\linear\cglm\persp_decomp_y_lh_no(input_proj input_top input_bottom)
  ```

  **Implementation in header:** [persp_lh_no.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-324) · [LMX adapter: math.lm2:18084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18084)

  Source: [persp_lh_no.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-312) · [LMX adapter: math.lm2:18084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18084) · [persp_lh_no.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-324) · [LMX adapter: math.lm2:18084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18084)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5a26a4420a5d79d8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18146)

  decomposes top and bottom values of perspective projection with angle values with a left-hand coordinate system and a clip-space of [0, 1]. y stands for y axis (top / bottom axis)

  **Call shape [`glm_persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18146):**

  ```lm2
  math\linear\cglm\persp_decomp_y_lh_zo(input_proj input_top input_bottom)
  ```

  **Implementation in header:** [persp_lh_zo.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-318) · [LMX adapter: math.lm2:18084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18084)

  Source: [persp_lh_zo.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-306) · [LMX adapter: math.lm2:18084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18084) · [persp_lh_zo.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-318) · [LMX adapter: math.lm2:18084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18084)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2264562e13001527).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18155)

  decomposes top and bottom values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. y stands for y axis (top / bottom axis)

  **Call shape [`glm_persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18155):**

  ```lm2
  math\linear\cglm\persp_decomp_y_rh_no(input_proj input_top input_bottom)
  ```

  **Implementation in header:** [persp_rh_no.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-324) · [LMX adapter: math.lm2:18084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18084)

  Source: [persp_rh_no.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-312) · [LMX adapter: math.lm2:18084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18084) · [persp_rh_no.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-324) · [LMX adapter: math.lm2:18084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18084)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0b79daab582a304d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18164)

  decomposes top and bottom values of perspective projection with angle values with a right-hand coordinate system and a clip-space of [0, 1]. y stands for y axis (top / bottom axis)

  **Call shape [`glm_persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18164):**

  ```lm2
  math\linear\cglm\persp_decomp_y_rh_zo(input_proj input_top input_bottom)
  ```

  **Implementation in header:** [persp_rh_zo.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-319) · [LMX adapter: math.lm2:18084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18084)

  Source: [persp_rh_zo.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-307) · [LMX adapter: math.lm2:18084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18084) · [persp_rh_zo.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-319) · [LMX adapter: math.lm2:18084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18084)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2e6c05be71ac3a5c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_z`](../../docs/core_catalog/bindings/math.lm2#L18044)

  decomposes near and far values of perspective projection. z stands for z axis (near / far axis)

  **Call shape [`glm_persp_decomp_z`](../../docs/core_catalog/bindings/math.lm2#L18044):**

  ```lm2
  math\linear\cglm\persp_decomp_z(input_proj input_nearZ input_farZ)
  ```

  **Implementation in header:** [cam.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-557) · [LMX adapter: math.lm2:18000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18000)

  Source: [cam.h:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-547) · [LMX adapter: math.lm2:18000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18000) · [cam.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-557) · [LMX adapter: math.lm2:18000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18000)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_01f4877c4b967757).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18053)

  decomposes near and far values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. z stands for z axis (near / far axis)

  **Call shape [`glm_persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18053):**

  ```lm2
  math\linear\cglm\persp_decomp_z_lh_no(input_proj input_nearZ input_farZ)
  ```

  **Implementation in header:** [persp_lh_no.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-350) · [LMX adapter: math.lm2:18000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18000)

  Source: [persp_lh_no.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-338) · [LMX adapter: math.lm2:18000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18000) · [persp_lh_no.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-350) · [LMX adapter: math.lm2:18000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18000)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3ba10b23158103b9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18062)

  decomposes near and far values of perspective projection with angle values with a left-hand coordinate system and a clip-space of [0, 1]. z stands for z axis (near / far axis)

  **Call shape [`glm_persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18062):**

  ```lm2
  math\linear\cglm\persp_decomp_z_lh_zo(input_proj input_nearZ input_farZ)
  ```

  **Implementation in header:** [persp_lh_zo.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-343) · [LMX adapter: math.lm2:18000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18000)

  Source: [persp_lh_zo.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-331) · [LMX adapter: math.lm2:18000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18000) · [persp_lh_zo.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-343) · [LMX adapter: math.lm2:18000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18000)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7b964ce83fafe020).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18071)

  decomposes near and far values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. z stands for z axis (near / far axis)

  **Call shape [`glm_persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18071):**

  ```lm2
  math\linear\cglm\persp_decomp_z_rh_no(input_proj input_nearZ input_farZ)
  ```

  **Implementation in header:** [persp_rh_no.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-350) · [LMX adapter: math.lm2:18000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18000)

  Source: [persp_rh_no.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-338) · [LMX adapter: math.lm2:18000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18000) · [persp_rh_no.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-350) · [LMX adapter: math.lm2:18000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18000)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2bc57f4d11723206).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18080)

  decomposes near and far values of perspective projection with angle values with a right-hand coordinate system and a clip-space of [0, 1]. z stands for z axis (near / far axis)

  **Call shape [`glm_persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18080):**

  ```lm2
  math\linear\cglm\persp_decomp_z_rh_zo(input_proj input_nearZ input_farZ)
  ```

  **Implementation in header:** [persp_rh_zo.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-345) · [LMX adapter: math.lm2:18000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18000)

  Source: [persp_rh_zo.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-333) · [LMX adapter: math.lm2:18000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18000) · [persp_rh_zo.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-345) · [LMX adapter: math.lm2:18000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18000)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_073ccc7a9c527c90).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decompv`](../../docs/core_catalog/bindings/math.lm2#L17637)

  decomposes frustum values of perspective projection. this makes easy to get all values at once

  **Call shape [`glm_persp_decompv`](../../docs/core_catalog/bindings/math.lm2#L17637):**

  ```lm2
  math\linear\cglm\persp_decompv(input_proj input_dest)
  ```

  **Implementation in header:** [cam.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-487) · [LMX adapter: math.lm2:17600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17600)

  Source: [cam.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-478) · [LMX adapter: math.lm2:17600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17600) · [cam.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-487) · [LMX adapter: math.lm2:17600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17600)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5492bf7b5717afdd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decompv_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17645)

  decomposes frustum values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. this makes easy to get all values at once

  **Call shape [`glm_persp_decompv_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17645):**

  ```lm2
  math\linear\cglm\persp_decompv_lh_no(input_proj input_dest)
  ```

  **Implementation in header:** [persp_lh_no.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-281) · [LMX adapter: math.lm2:17600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17600)

  Source: [persp_lh_no.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-270) · [LMX adapter: math.lm2:17600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17600) · [persp_lh_no.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-281) · [LMX adapter: math.lm2:17600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17600)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2ae1dcc7e21b95ad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decompv_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17653)

  decomposes frustum values of perspective projection with angle values with a left-hand coordinate system and a clip-space of [0, 1]. this makes easy to get all values at once

  **Call shape [`glm_persp_decompv_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17653):**

  ```lm2
  math\linear\cglm\persp_decompv_lh_zo(input_proj input_dest)
  ```

  **Implementation in header:** [persp_lh_zo.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-278) · [LMX adapter: math.lm2:17600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17600)

  Source: [persp_lh_zo.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-267) · [LMX adapter: math.lm2:17600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17600) · [persp_lh_zo.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-278) · [LMX adapter: math.lm2:17600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17600)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_398ae00b3a4633a8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decompv_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17661)

  decomposes frustum values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. this makes easy to get all values at once

  **Call shape [`glm_persp_decompv_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17661):**

  ```lm2
  math\linear\cglm\persp_decompv_rh_no(input_proj input_dest)
  ```

  **Implementation in header:** [persp_rh_no.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-281) · [LMX adapter: math.lm2:17600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17600)

  Source: [persp_rh_no.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-270) · [LMX adapter: math.lm2:17600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17600) · [persp_rh_no.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-281) · [LMX adapter: math.lm2:17600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17600)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_eeabcc36ea8c5b8a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_decompv_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17669)

  decomposes frustum values of perspective projection with angle values with a right-hand coordinate system and a clip-space of [0, 1]. this makes easy to get all values at once

  **Call shape [`glm_persp_decompv_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17669):**

  ```lm2
  math\linear\cglm\persp_decompv_rh_zo(input_proj input_dest)
  ```

  **Implementation in header:** [persp_rh_zo.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-278) · [LMX adapter: math.lm2:17600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17600)

  Source: [persp_rh_zo.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-267) · [LMX adapter: math.lm2:17600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17600) · [persp_rh_zo.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-278) · [LMX adapter: math.lm2:17600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17600)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_99f1ee088b44d589).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_fovy`](../../docs/core_catalog/bindings/math.lm2#L13225)

  returns field of view angle along the Y-axis (in radians)

  **Call shape [`glm_persp_fovy`](../../docs/core_catalog/bindings/math.lm2#L13225):**

  ```lm2
  math\linear\cglm\persp_fovy(input_proj)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  if you need to degrees, use glm_deg to convert it or use this:
  fovy_deg = glm_deg(glm_persp_fovy(projMatrix))

  </details>

  **Implementation in header:** [persp.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp.h&lang=en#line-33) · [LMX adapter: math.lm2:13139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13139)

  Source: [persp.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp.h&lang=en#line-23) · [LMX adapter: math.lm2:13139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13139) · [persp.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp.h&lang=en#line-33) · [LMX adapter: math.lm2:13139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13139)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8f24841ef5aaf1b9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_fovy_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13232)

  returns field of view angle along the Y-axis (in radians) with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_persp_fovy_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13232):**

  ```lm2
  math\linear\cglm\persp_fovy_lh_no(input_proj)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  if you need to degrees, use glm_deg to convert it or use this:
  fovy_deg = glm_deg(glm_persp_fovy(projMatrix))

  </details>

  **Implementation in header:** [persp_lh_no.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-426) · [LMX adapter: math.lm2:13139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13139)

  Source: [persp_lh_no.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-415) · [LMX adapter: math.lm2:13139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13139) · [persp_lh_no.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-426) · [LMX adapter: math.lm2:13139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13139)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_386d98dda3b42c53).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_fovy_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13239)

  returns field of view angle along the Y-axis (in radians) with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_persp_fovy_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13239):**

  ```lm2
  math\linear\cglm\persp_fovy_lh_zo(input_proj)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  if you need to degrees, use glm_deg to convert it or use this:
  fovy_deg = glm_deg(glm_persp_fovy(projMatrix))

  </details>

  **Implementation in header:** [persp_lh_zo.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-419) · [LMX adapter: math.lm2:13139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13139)

  Source: [persp_lh_zo.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-408) · [LMX adapter: math.lm2:13139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13139) · [persp_lh_zo.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-419) · [LMX adapter: math.lm2:13139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13139)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f2d24c4abe3000bf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_fovy_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13246)

  returns field of view angle along the Y-axis (in radians) with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_persp_fovy_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13246):**

  ```lm2
  math\linear\cglm\persp_fovy_rh_no(input_proj)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  if you need to degrees, use glm_deg to convert it or use this:
  fovy_deg = glm_deg(glm_persp_fovy(projMatrix))

  </details>

  **Implementation in header:** [persp_rh_no.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-426) · [LMX adapter: math.lm2:13139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13139)

  Source: [persp_rh_no.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-415) · [LMX adapter: math.lm2:13139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13139) · [persp_rh_no.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-426) · [LMX adapter: math.lm2:13139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13139)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b6c328f50e3318fa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_fovy_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13253)

  returns field of view angle along the Y-axis (in radians) with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_persp_fovy_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13253):**

  ```lm2
  math\linear\cglm\persp_fovy_rh_zo(input_proj)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  if you need to degrees, use glm_deg to convert it or use this:
  fovy_deg = glm_deg(glm_persp_fovy(projMatrix))

  </details>

  **Implementation in header:** [persp_rh_zo.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-421) · [LMX adapter: math.lm2:13139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13139)

  Source: [persp_rh_zo.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-410) · [LMX adapter: math.lm2:13139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13139) · [persp_rh_zo.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-421) · [LMX adapter: math.lm2:13139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13139)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_74f34930d9aae3f3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_sizes`](../../docs/core_catalog/bindings/math.lm2#L18423)

  returns sizes of near and far planes of perspective projection

  **Call shape [`glm_persp_sizes`](../../docs/core_catalog/bindings/math.lm2#L18423):**

  ```lm2
  math\linear\cglm\persp_sizes(input_proj input_fovy input_dest)
  ```

  <a id="worked-capi_c714d345ca6470db"></a>
  **LMX example · `glm_persp_sizes`**

  Count calls to `persp_sizes` while processing the next item.

  ```lm2
  if: hasItem
      math\linear\cglm\persp_sizes(proj fovy dest)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **Implementation in header:** [cam.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-618) · [LMX adapter: math.lm2:18379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18379)

  Source: [cam.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-609) · [LMX adapter: math.lm2:18379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18379) · [cam.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-618) · [LMX adapter: math.lm2:18379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18379)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c714d345ca6470db).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_sizes_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18432)

  returns sizes of near and far planes of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_persp_sizes_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18432):**

  ```lm2
  math\linear\cglm\persp_sizes_lh_no(input_proj input_fovy input_dest)
  ```

  **Implementation in header:** [persp_lh_no.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-401) · [LMX adapter: math.lm2:18379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18379)

  Source: [persp_lh_no.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-390) · [LMX adapter: math.lm2:18379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18379) · [persp_lh_no.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-401) · [LMX adapter: math.lm2:18379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18379)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c6632b28d3138d4b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_sizes_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18441)

  returns sizes of near and far planes of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_persp_sizes_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18441):**

  ```lm2
  math\linear\cglm\persp_sizes_lh_zo(input_proj input_fovy input_dest)
  ```

  **Implementation in header:** [persp_lh_zo.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-394) · [LMX adapter: math.lm2:18379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18379)

  Source: [persp_lh_zo.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-383) · [LMX adapter: math.lm2:18379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18379) · [persp_lh_zo.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-394) · [LMX adapter: math.lm2:18379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18379)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_85b979a5cdb27c17).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_sizes_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18450)

  returns sizes of near and far planes of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_persp_sizes_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18450):**

  ```lm2
  math\linear\cglm\persp_sizes_rh_no(input_proj input_fovy input_dest)
  ```

  **Implementation in header:** [persp_rh_no.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-401) · [LMX adapter: math.lm2:18379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18379)

  Source: [persp_rh_no.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-390) · [LMX adapter: math.lm2:18379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18379) · [persp_rh_no.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-401) · [LMX adapter: math.lm2:18379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18379)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c19e6f1dfbff8ca7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\persp_sizes_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18459)

  returns sizes of near and far planes of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_persp_sizes_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18459):**

  ```lm2
  math\linear\cglm\persp_sizes_rh_zo(input_proj input_fovy input_dest)
  ```

  **Implementation in header:** [persp_rh_zo.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-396) · [LMX adapter: math.lm2:18379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18379)

  Source: [persp_rh_zo.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-385) · [LMX adapter: math.lm2:18379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18379) · [persp_rh_zo.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-396) · [LMX adapter: math.lm2:18379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18379)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e6c8e025850d8495).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_aspect`](../../docs/core_catalog/bindings/math.lm2#L13144)

  **Call shape [`glmc_persp_aspect`](../../docs/core_catalog/bindings/math.lm2#L13144):**

  ```lm2
  math\linear\cglm\glmc_persp_aspect(input_proj)
  ```

  **C implementation:** [cam.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-175)

  Source: [cam.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-132) · [LMX adapter: math.lm2:13139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13139) · [cam.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-175)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_aa7ad9cee9b78bcc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_aspect_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13149)

  **Call shape [`glmc_persp_aspect_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13149):**

  ```lm2
  math\linear\cglm\glmc_persp_aspect_lh_no(input_proj)
  ```

  **C implementation:** [persp_lh_no.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-114)

  Source: [persp_lh_no.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-86) · [LMX adapter: math.lm2:13139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13139) · [persp_lh_no.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-114)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e5ca87aa9e75aca9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_aspect_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13154)

  **Call shape [`glmc_persp_aspect_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13154):**

  ```lm2
  math\linear\cglm\glmc_persp_aspect_lh_zo(input_proj)
  ```

  **C implementation:** [persp_lh_zo.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-114)

  Source: [persp_lh_zo.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-86) · [LMX adapter: math.lm2:13139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13139) · [persp_lh_zo.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-114)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ee80db376f5c22e6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_aspect_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13159)

  **Call shape [`glmc_persp_aspect_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13159):**

  ```lm2
  math\linear\cglm\glmc_persp_aspect_rh_no(input_proj)
  ```

  **C implementation:** [persp_rh_no.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-114)

  Source: [persp_rh_no.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-86) · [LMX adapter: math.lm2:13139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13139) · [persp_rh_no.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-114)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_62ddf01de14f30e5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_aspect_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13164)

  **Call shape [`glmc_persp_aspect_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13164):**

  ```lm2
  math\linear\cglm\glmc_persp_aspect_rh_zo(input_proj)
  ```

  **C implementation:** [persp_rh_zo.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-114)

  Source: [persp_rh_zo.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-86) · [LMX adapter: math.lm2:13139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13139) · [persp_rh_zo.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-114)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0f3d0dc8df28942f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp`](../../docs/core_catalog/bindings/math.lm2#L18185)

  **Call shape [`glmc_persp_decomp`](../../docs/core_catalog/bindings/math.lm2#L18185):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **C implementation:** [cam.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-115)

  Source: [cam.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-88) · [LMX adapter: math.lm2:18169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18169) · [cam.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-115)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6cb8d53e5a06e3a6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_far`](../../docs/core_catalog/bindings/math.lm2#L17781)

  **Call shape [`glmc_persp_decomp_far`](../../docs/core_catalog/bindings/math.lm2#L17781):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_far(input_proj input_farZ)
  ```

  **C implementation:** [cam.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-157)

  Source: [cam.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-120) · [LMX adapter: math.lm2:17775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17775) · [cam.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-157)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b192a63460cdabe6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17787)

  **Call shape [`glmc_persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17787):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_far_lh_no(input_proj input_farZ)
  ```

  **C implementation:** [persp_lh_no.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-90)

  Source: [persp_lh_no.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-70) · [LMX adapter: math.lm2:17775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17775) · [persp_lh_no.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-90)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2b2735501018fcfd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17793)

  **Call shape [`glmc_persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17793):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_far_lh_zo(input_proj input_farZ)
  ```

  **C implementation:** [persp_lh_zo.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-90)

  Source: [persp_lh_zo.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-70) · [LMX adapter: math.lm2:17775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17775) · [persp_lh_zo.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-90)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_af08a9f8fddc6822).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17799)

  **Call shape [`glmc_persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17799):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_far_rh_no(input_proj input_farZ)
  ```

  **C implementation:** [persp_rh_no.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-90)

  Source: [persp_rh_no.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-70) · [LMX adapter: math.lm2:17775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17775) · [persp_rh_no.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-90)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_87f2a9faa1c3b698).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17805)

  **Call shape [`glmc_persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17805):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_far_rh_zo(input_proj input_farZ)
  ```

  **C implementation:** [persp_rh_zo.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-90)

  Source: [persp_rh_zo.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-70) · [LMX adapter: math.lm2:17775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17775) · [persp_rh_zo.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-90)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ee943502e2167a17).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18196)

  **Call shape [`glmc_persp_decomp_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18196):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_lh_no(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **C implementation:** [persp_lh_no.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-51)

  Source: [persp_lh_no.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-41) · [LMX adapter: math.lm2:18169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18169) · [persp_lh_no.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-51)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_58d785af761b6ee1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18207)

  **Call shape [`glmc_persp_decomp_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18207):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_lh_zo(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **C implementation:** [persp_lh_zo.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-51)

  Source: [persp_lh_zo.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-41) · [LMX adapter: math.lm2:18169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18169) · [persp_lh_zo.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-51)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_58263120bfdcdeb9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_near`](../../docs/core_catalog/bindings/math.lm2#L17852)

  **Call shape [`glmc_persp_decomp_near`](../../docs/core_catalog/bindings/math.lm2#L17852):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_near(input_proj input_nearZ)
  ```

  **C implementation:** [cam.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-163)

  Source: [cam.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-124) · [LMX adapter: math.lm2:17846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17846) · [cam.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-163)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_96f0ae5df0396c7e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17858)

  **Call shape [`glmc_persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17858):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_near_lh_no(input_proj input_nearZ)
  ```

  **C implementation:** [persp_lh_no.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-96)

  Source: [persp_lh_no.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-74) · [LMX adapter: math.lm2:17846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17846) · [persp_lh_no.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-96)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6417a1a299655a5d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17864)

  **Call shape [`glmc_persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17864):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_near_lh_zo(input_proj input_nearZ)
  ```

  **C implementation:** [persp_lh_zo.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-96)

  Source: [persp_lh_zo.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-74) · [LMX adapter: math.lm2:17846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17846) · [persp_lh_zo.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-96)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_797536470fae2a0e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17870)

  **Call shape [`glmc_persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17870):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_near_rh_no(input_proj input_nearZ)
  ```

  **C implementation:** [persp_rh_no.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-96)

  Source: [persp_rh_no.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-74) · [LMX adapter: math.lm2:17846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17846) · [persp_rh_no.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-96)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a07f1b5bb09b2f37).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17876)

  **Call shape [`glmc_persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17876):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_near_rh_zo(input_proj input_nearZ)
  ```

  **C implementation:** [persp_rh_zo.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-96)

  Source: [persp_rh_zo.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-74) · [LMX adapter: math.lm2:17846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17846) · [persp_rh_zo.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-96)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9a6caad036a6391f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18218)

  **Call shape [`glmc_persp_decomp_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18218):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_rh_no(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **C implementation:** [persp_rh_no.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-51)

  Source: [persp_rh_no.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-41) · [LMX adapter: math.lm2:18169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18169) · [persp_rh_no.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-51)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4d83be62c5e94f65).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18229)

  **Call shape [`glmc_persp_decomp_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18229):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_rh_zo(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **C implementation:** [persp_rh_zo.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-51)

  Source: [persp_rh_zo.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-41) · [LMX adapter: math.lm2:18169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18169) · [persp_rh_zo.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-51)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_33d8efaaba85e9a7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_x`](../../docs/core_catalog/bindings/math.lm2#L17926)

  **Call shape [`glmc_persp_decomp_x`](../../docs/core_catalog/bindings/math.lm2#L17926):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_x(input_proj input_left input_right)
  ```

  **C implementation:** [cam.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-133)

  Source: [cam.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-102) · [LMX adapter: math.lm2:17918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17918) · [cam.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-133)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d3d1aa3769bb286f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17933)

  **Call shape [`glmc_persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17933):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_x_lh_no(input_proj input_left input_right)
  ```

  **C implementation:** [persp_lh_no.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-66)

  Source: [persp_lh_no.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-52) · [LMX adapter: math.lm2:17918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17918) · [persp_lh_no.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-66)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_268cf4ae4a00572d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17940)

  **Call shape [`glmc_persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17940):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_x_lh_zo(input_proj input_left input_right)
  ```

  **C implementation:** [persp_lh_zo.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-66)

  Source: [persp_lh_zo.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-52) · [LMX adapter: math.lm2:17918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17918) · [persp_lh_zo.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-66)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e2c25b736358b783).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17947)

  **Call shape [`glmc_persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17947):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_x_rh_no(input_proj input_left input_right)
  ```

  **C implementation:** [persp_rh_no.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-66)

  Source: [persp_rh_no.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-52) · [LMX adapter: math.lm2:17918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17918) · [persp_rh_no.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-66)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f4ea809623282189).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17954)

  **Call shape [`glmc_persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17954):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_x_rh_zo(input_proj input_left input_right)
  ```

  **C implementation:** [persp_rh_zo.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-66)

  Source: [persp_rh_zo.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-52) · [LMX adapter: math.lm2:17918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17918) · [persp_rh_zo.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-66)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cba00fcb1c58fada).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_y`](../../docs/core_catalog/bindings/math.lm2#L18092)

  **Call shape [`glmc_persp_decomp_y`](../../docs/core_catalog/bindings/math.lm2#L18092):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_y(input_proj input_top input_bottom)
  ```

  **C implementation:** [cam.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-141)

  Source: [cam.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-108) · [LMX adapter: math.lm2:18084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18084) · [cam.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-141)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_06f06110195b8425).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18099)

  **Call shape [`glmc_persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18099):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_y_lh_no(input_proj input_top input_bottom)
  ```

  **C implementation:** [persp_lh_no.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-74)

  Source: [persp_lh_no.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-58) · [LMX adapter: math.lm2:18084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18084) · [persp_lh_no.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-74)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9abdb0fa3b82985a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18106)

  **Call shape [`glmc_persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18106):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_y_lh_zo(input_proj input_top input_bottom)
  ```

  **C implementation:** [persp_lh_zo.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-74)

  Source: [persp_lh_zo.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-58) · [LMX adapter: math.lm2:18084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18084) · [persp_lh_zo.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-74)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e8e05ab67a344204).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18113)

  **Call shape [`glmc_persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18113):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_y_rh_no(input_proj input_top input_bottom)
  ```

  **C implementation:** [persp_rh_no.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-74)

  Source: [persp_rh_no.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-58) · [LMX adapter: math.lm2:18084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18084) · [persp_rh_no.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-74)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_28d50dabc324742c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18120)

  **Call shape [`glmc_persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18120):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_y_rh_zo(input_proj input_top input_bottom)
  ```

  **C implementation:** [persp_rh_zo.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-74)

  Source: [persp_rh_zo.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-58) · [LMX adapter: math.lm2:18084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18084) · [persp_rh_zo.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-74)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_407a303446be4c44).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_z`](../../docs/core_catalog/bindings/math.lm2#L18008)

  **Call shape [`glmc_persp_decomp_z`](../../docs/core_catalog/bindings/math.lm2#L18008):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_z(input_proj input_nearZ input_farZ)
  ```

  **C implementation:** [cam.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-149)

  Source: [cam.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-114) · [LMX adapter: math.lm2:18000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18000) · [cam.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-149)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3f6597dfdec7c87b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18015)

  **Call shape [`glmc_persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18015):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_z_lh_no(input_proj input_nearZ input_farZ)
  ```

  **C implementation:** [persp_lh_no.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-82)

  Source: [persp_lh_no.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-64) · [LMX adapter: math.lm2:18000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18000) · [persp_lh_no.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-82)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_106087bb9c42b7ee).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18022)

  **Call shape [`glmc_persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18022):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_z_lh_zo(input_proj input_nearZ input_farZ)
  ```

  **C implementation:** [persp_lh_zo.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-82)

  Source: [persp_lh_zo.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-64) · [LMX adapter: math.lm2:18000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18000) · [persp_lh_zo.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-82)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5421415b49d247c5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18029)

  **Call shape [`glmc_persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18029):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_z_rh_no(input_proj input_nearZ input_farZ)
  ```

  **C implementation:** [persp_rh_no.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-82)

  Source: [persp_rh_no.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-64) · [LMX adapter: math.lm2:18000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18000) · [persp_rh_no.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-82)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c9af5c2f93812d34).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18036)

  **Call shape [`glmc_persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18036):**

  ```lm2
  math\linear\cglm\glmc_persp_decomp_z_rh_zo(input_proj input_nearZ input_farZ)
  ```

  **C implementation:** [persp_rh_zo.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-82)

  Source: [persp_rh_zo.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-64) · [LMX adapter: math.lm2:18000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18000) · [persp_rh_zo.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-82)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_605a0f13b7b9ee60).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decompv`](../../docs/core_catalog/bindings/math.lm2#L17606)

  **Call shape [`glmc_persp_decompv`](../../docs/core_catalog/bindings/math.lm2#L17606):**

  ```lm2
  math\linear\cglm\glmc_persp_decompv(input_proj input_dest)
  ```

  **C implementation:** [cam.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-127)

  Source: [cam.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-98) · [LMX adapter: math.lm2:17600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17600) · [cam.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-127)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_20e203d607945ee2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decompv_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17612)

  **Call shape [`glmc_persp_decompv_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17612):**

  ```lm2
  math\linear\cglm\glmc_persp_decompv_lh_no(input_proj input_dest)
  ```

  **C implementation:** [persp_lh_no.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-60)

  Source: [persp_lh_no.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-48) · [LMX adapter: math.lm2:17600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17600) · [persp_lh_no.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-60)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_749e96f47b54a78a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decompv_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17618)

  **Call shape [`glmc_persp_decompv_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17618):**

  ```lm2
  math\linear\cglm\glmc_persp_decompv_lh_zo(input_proj input_dest)
  ```

  **C implementation:** [persp_lh_zo.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-60)

  Source: [persp_lh_zo.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-48) · [LMX adapter: math.lm2:17600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17600) · [persp_lh_zo.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-60)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9c41b8b0210d4db6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decompv_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17624)

  **Call shape [`glmc_persp_decompv_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17624):**

  ```lm2
  math\linear\cglm\glmc_persp_decompv_rh_no(input_proj input_dest)
  ```

  **C implementation:** [persp_rh_no.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-60)

  Source: [persp_rh_no.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-48) · [LMX adapter: math.lm2:17600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17600) · [persp_rh_no.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-60)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b440d91077eaee9f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_decompv_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17630)

  **Call shape [`glmc_persp_decompv_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17630):**

  ```lm2
  math\linear\cglm\glmc_persp_decompv_rh_zo(input_proj input_dest)
  ```

  **C implementation:** [persp_rh_zo.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-60)

  Source: [persp_rh_zo.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-48) · [LMX adapter: math.lm2:17600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17600) · [persp_rh_zo.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-60)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b314382b0a4938b7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_fovy`](../../docs/core_catalog/bindings/math.lm2#L13169)

  **Call shape [`glmc_persp_fovy`](../../docs/core_catalog/bindings/math.lm2#L13169):**

  ```lm2
  math\linear\cglm\glmc_persp_fovy(input_proj)
  ```

  **C implementation:** [cam.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-169)

  Source: [cam.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-128) · [LMX adapter: math.lm2:13139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13139) · [cam.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-169)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_13d0411901241939).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_fovy_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13174)

  **Call shape [`glmc_persp_fovy_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13174):**

  ```lm2
  math\linear\cglm\glmc_persp_fovy_lh_no(input_proj)
  ```

  **C implementation:** [persp_lh_no.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-108)

  Source: [persp_lh_no.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-82) · [LMX adapter: math.lm2:13139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13139) · [persp_lh_no.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-108)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5c7c3e9b277062d6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_fovy_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13179)

  **Call shape [`glmc_persp_fovy_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13179):**

  ```lm2
  math\linear\cglm\glmc_persp_fovy_lh_zo(input_proj)
  ```

  **C implementation:** [persp_lh_zo.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-108)

  Source: [persp_lh_zo.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-82) · [LMX adapter: math.lm2:13139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13139) · [persp_lh_zo.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-108)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0e923376086f04ea).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_fovy_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13184)

  **Call shape [`glmc_persp_fovy_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13184):**

  ```lm2
  math\linear\cglm\glmc_persp_fovy_rh_no(input_proj)
  ```

  **C implementation:** [persp_rh_no.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-108)

  Source: [persp_rh_no.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-82) · [LMX adapter: math.lm2:13139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13139) · [persp_rh_no.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-108)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_75380f36c7e3cee9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_fovy_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13189)

  **Call shape [`glmc_persp_fovy_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13189):**

  ```lm2
  math\linear\cglm\glmc_persp_fovy_rh_zo(input_proj)
  ```

  **C implementation:** [persp_rh_zo.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-108)

  Source: [persp_rh_zo.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-82) · [LMX adapter: math.lm2:13139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13139) · [persp_rh_zo.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-108)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5a51c4eacd46db29).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_sizes`](../../docs/core_catalog/bindings/math.lm2#L18387)

  **Call shape [`glmc_persp_sizes`](../../docs/core_catalog/bindings/math.lm2#L18387):**

  ```lm2
  math\linear\cglm\glmc_persp_sizes(input_proj input_fovy input_dest)
  ```

  **C implementation:** [cam.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-181)

  Source: [cam.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-136) · [LMX adapter: math.lm2:18379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18379) · [cam.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-181)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e4cf1e9c6c56ba2d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_sizes_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18394)

  **Call shape [`glmc_persp_sizes_lh_no`](../../docs/core_catalog/bindings/math.lm2#L18394):**

  ```lm2
  math\linear\cglm\glmc_persp_sizes_lh_no(input_proj input_fovy input_dest)
  ```

  **C implementation:** [persp_lh_no.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-102)

  Source: [persp_lh_no.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-78) · [LMX adapter: math.lm2:18379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18379) · [persp_lh_no.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-102)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_df693b61582f5025).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_sizes_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18401)

  **Call shape [`glmc_persp_sizes_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L18401):**

  ```lm2
  math\linear\cglm\glmc_persp_sizes_lh_zo(input_proj input_fovy input_dest)
  ```

  **C implementation:** [persp_lh_zo.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-102)

  Source: [persp_lh_zo.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-78) · [LMX adapter: math.lm2:18379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18379) · [persp_lh_zo.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-102)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f05a1a27100ec86b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_sizes_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18408)

  **Call shape [`glmc_persp_sizes_rh_no`](../../docs/core_catalog/bindings/math.lm2#L18408):**

  ```lm2
  math\linear\cglm\glmc_persp_sizes_rh_no(input_proj input_fovy input_dest)
  ```

  **C implementation:** [persp_rh_no.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-102)

  Source: [persp_rh_no.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-78) · [LMX adapter: math.lm2:18379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18379) · [persp_rh_no.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-102)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4bf6ecc81d0e47f7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: 3D projection](https://en.wikipedia.org/wiki/3D_projection) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_persp_sizes_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18415)

  **Call shape [`glmc_persp_sizes_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L18415):**

  ```lm2
  math\linear\cglm\glmc_persp_sizes_rh_zo(input_proj input_fovy input_dest)
  ```

  **C implementation:** [persp_rh_zo.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-102)

  Source: [persp_rh_zo.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-78) · [LMX adapter: math.lm2:18379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18379) · [persp_rh_zo.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-102)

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

- [`math\linear\project`](../../docs/core_catalog/bindings/math.lm2#L21881)

  map object coordinates to window coordinates

  **Call shape [`glm_project`](../../docs/core_catalog/bindings/math.lm2#L21881):**

  ```lm2
  math\linear\cglm\project(input_pos input_m input_vp input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Computing MVP:
  glm_mat4_mul(proj, view, viewProj);
  glm_mat4_mul(viewProj, model, MVP);

  </details>

  **Implementation in header:** [project.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=en#line-109) · [LMX adapter: math.lm2:21838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21838)

  Source: [project.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=en#line-95) · [LMX adapter: math.lm2:21838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21838) · [project.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=en#line-109) · [LMX adapter: math.lm2:21838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21838)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_183565c8c63aed11).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\project_no`](../../docs/core_catalog/bindings/math.lm2#L21890)

  map object coordinates to window coordinates

  **Call shape [`glm_project_no`](../../docs/core_catalog/bindings/math.lm2#L21890):**

  ```lm2
  math\linear\cglm\project_no(input_pos input_m input_vp input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Computing MVP:
  glm_mat4_mul(proj, view, viewProj);
  glm_mat4_mul(viewProj, model, MVP);

  </details>

  **Implementation in header:** [project_no.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_no.h&lang=en#line-71) · [LMX adapter: math.lm2:21838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21838)

  Source: [project_no.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_no.h&lang=en#line-57) · [LMX adapter: math.lm2:21838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21838) · [project_no.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_no.h&lang=en#line-71) · [LMX adapter: math.lm2:21838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21838)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_230a55218a272d8d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\project_z`](../../docs/core_catalog/bindings/math.lm2#L21760)

  map object's z coordinate to window coordinates

  **Result:** projected z coordinate

  **Call shape [`glm_project_z`](../../docs/core_catalog/bindings/math.lm2#L21760):**

  ```lm2
  math\linear\cglm\project_z(input_v input_m)
  ```

  <a id="worked-capi_e7b934b3f2519d6d"></a>
  **LMX example · `glm_project_z`**

  Measure how far the result of `project_z` lies from `reference`.

  ```lm2
  float: observed := math\linear\cglm\project_z(v m)
  float: difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  <details>
  <summary>Details from the library documentation</summary>

  Computing MVP:
  glm_mat4_mul(proj, view, viewProj);
  glm_mat4_mul(viewProj, model, MVP);

  </details>

  **Implementation in header:** [project.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=en#line-131) · [LMX adapter: math.lm2:21751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21751)

  Source: [project.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=en#line-117) · [LMX adapter: math.lm2:21751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21751) · [project.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=en#line-131) · [LMX adapter: math.lm2:21751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21751)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e7b934b3f2519d6d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\project_z_no`](../../docs/core_catalog/bindings/math.lm2#L21768)

  map object's z coordinate to window coordinates

  **Result:** projected z coordinate

  **Call shape [`glm_project_z_no`](../../docs/core_catalog/bindings/math.lm2#L21768):**

  ```lm2
  math\linear\cglm\project_z_no(input_v input_m)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Computing MVP:
  glm_mat4_mul(proj, view, viewProj);
  glm_mat4_mul(viewProj, model, MVP);

  </details>

  **Implementation in header:** [project_no.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_no.h&lang=en#line-100) · [LMX adapter: math.lm2:21751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21751)

  Source: [project_no.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_no.h&lang=en#line-86) · [LMX adapter: math.lm2:21751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21751) · [project_no.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_no.h&lang=en#line-100) · [LMX adapter: math.lm2:21751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21751)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5a1cb0e02f1ff8b6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\project_z_zo`](../../docs/core_catalog/bindings/math.lm2#L21776)

  map object's z coordinate to window coordinates

  **Result:** projected z coordinate

  **Call shape [`glm_project_z_zo`](../../docs/core_catalog/bindings/math.lm2#L21776):**

  ```lm2
  math\linear\cglm\project_z_zo(input_v input_m)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Computing MVP:
  glm_mat4_mul(proj, view, viewProj);
  glm_mat4_mul(viewProj, model, MVP);

  </details>

  **Implementation in header:** [project_zo.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_zo.h&lang=en#line-102) · [LMX adapter: math.lm2:21751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21751)

  Source: [project_zo.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_zo.h&lang=en#line-88) · [LMX adapter: math.lm2:21751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21751) · [project_zo.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_zo.h&lang=en#line-102) · [LMX adapter: math.lm2:21751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21751)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_66e1f3583cc16c29).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\project_zo`](../../docs/core_catalog/bindings/math.lm2#L21899)

  map object coordinates to window coordinates

  **Call shape [`glm_project_zo`](../../docs/core_catalog/bindings/math.lm2#L21899):**

  ```lm2
  math\linear\cglm\project_zo(input_pos input_m input_vp input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Computing MVP:
  glm_mat4_mul(proj, view, viewProj);
  glm_mat4_mul(viewProj, model, MVP);

  </details>

  **Implementation in header:** [project_zo.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_zo.h&lang=en#line-71) · [LMX adapter: math.lm2:21838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21838)

  Source: [project_zo.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_zo.h&lang=en#line-57) · [LMX adapter: math.lm2:21838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21838) · [project_zo.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_zo.h&lang=en#line-71) · [LMX adapter: math.lm2:21838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21838)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2aab7c6d9b0e6c78).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\unproject`](../../docs/core_catalog/bindings/math.lm2#L21908)

  maps the specified viewport coordinates into specified space [1] the matrix should contain projection matrix.

  **Call shape [`glm_unproject`](../../docs/core_catalog/bindings/math.lm2#L21908):**

  ```lm2
  math\linear\cglm\unproject(input_pos input_m input_vp input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this is same as glm_unprojecti except this function get inverse matrix for
  you.

  [1] space:
  1- if m = proj:     View Space
  2- if m = viewProj: World Space
  3- if m = MVP:      Object Space

  You probably want to map the coordinates into object space
  so use MVP as m

  Computing viewProj and MVP:
  glm_mat4_mul(proj, view, viewProj);
  glm_mat4_mul(viewProj, model, MVP);

  </details>

  **Implementation in header:** [project.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=en#line-89) · [LMX adapter: math.lm2:21838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21838)

  Source: [project.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=en#line-63) · [LMX adapter: math.lm2:21838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21838) · [project.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=en#line-89) · [LMX adapter: math.lm2:21838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21838)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9f01cfecb13423a7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\unprojecti`](../../docs/core_catalog/bindings/math.lm2#L21816)

  maps the specified viewport coordinates into specified space [1] the matrix should contain projection matrix.

  **Call shape [`glm_unprojecti`](../../docs/core_catalog/bindings/math.lm2#L21816):**

  ```lm2
  math\linear\cglm\unprojecti(input_pos input_invMat input_vp input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  if you don't have ( and don't want to have ) an inverse matrix then use
  glm_unproject version. You may use existing inverse of matrix in somewhere
  else, this is why glm_unprojecti exists to save save inversion cost

  [1] space:
  1- if m = invProj:     View Space
  2- if m = invViewProj: World Space
  3- if m = invMVP:      Object Space

  You probably want to map the coordinates into object space
  so use invMVP as m

  Computing viewProj:
  glm_mat4_mul(proj, view, viewProj);
  glm_mat4_mul(viewProj, model, MVP);
  glm_mat4_inv(viewProj, invMVP);

  </details>

  **Implementation in header:** [project.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=en#line-55) · [LMX adapter: math.lm2:21781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21781)

  Source: [project.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=en#line-27) · [LMX adapter: math.lm2:21781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21781) · [project.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=en#line-55) · [LMX adapter: math.lm2:21781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21781)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_160fee9353bf789c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\unprojecti_no`](../../docs/core_catalog/bindings/math.lm2#L21825)

  maps the specified viewport coordinates into specified space [1] the matrix should contain projection matrix.

  **Call shape [`glm_unprojecti_no`](../../docs/core_catalog/bindings/math.lm2#L21825):**

  ```lm2
  math\linear\cglm\unprojecti_no(input_pos input_invMat input_vp input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  if you don't have ( and don't want to have ) an inverse matrix then use
  glm_unproject version. You may use existing inverse of matrix in somewhere
  else, this is why glm_unprojecti exists to save save inversion cost

  [1] space:
  1- if m = invProj:     View Space
  2- if m = invViewProj: World Space
  3- if m = invMVP:      Object Space

  You probably want to map the coordinates into object space
  so use invMVP as m

  Computing viewProj:
  glm_mat4_mul(proj, view, viewProj);
  glm_mat4_mul(viewProj, model, MVP);
  glm_mat4_inv(viewProj, invMVP);

  </details>

  **Implementation in header:** [project_no.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_no.h&lang=en#line-44) · [LMX adapter: math.lm2:21781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21781)

  Source: [project_no.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_no.h&lang=en#line-16) · [LMX adapter: math.lm2:21781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21781) · [project_no.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_no.h&lang=en#line-44) · [LMX adapter: math.lm2:21781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21781)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9338f4e61c9e9b47).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\unprojecti_zo`](../../docs/core_catalog/bindings/math.lm2#L21834)

  maps the specified viewport coordinates into specified space [1] the matrix should contain projection matrix.

  **Call shape [`glm_unprojecti_zo`](../../docs/core_catalog/bindings/math.lm2#L21834):**

  ```lm2
  math\linear\cglm\unprojecti_zo(input_pos input_invMat input_vp input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  if you don't have ( and don't want to have ) an inverse matrix then use
  glm_unproject version. You may use existing inverse of matrix in somewhere
  else, this is why glm_unprojecti exists to save save inversion cost

  [1] space:
  1- if m = invProj:     View Space
  2- if m = invViewProj: World Space
  3- if m = invMVP:      Object Space

  You probably want to map the coordinates into object space
  so use invMVP as m

  Computing viewProj:
  glm_mat4_mul(proj, view, viewProj);
  glm_mat4_mul(viewProj, model, MVP);
  glm_mat4_inv(viewProj, invMVP);

  </details>

  **Implementation in header:** [project_zo.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_zo.h&lang=en#line-44) · [LMX adapter: math.lm2:21781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21781)

  Source: [project_zo.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_zo.h&lang=en#line-16) · [LMX adapter: math.lm2:21781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21781) · [project_zo.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_zo.h&lang=en#line-44) · [LMX adapter: math.lm2:21781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21781)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c967b46159212d03).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_project`](../../docs/core_catalog/bindings/math.lm2#L21848)

  **Call shape [`glmc_project`](../../docs/core_catalog/bindings/math.lm2#L21848):**

  ```lm2
  math\linear\cglm\glmc_project(input_pos input_m input_vp input_dest)
  ```

  **C implementation:** [project.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fproject.c&lang=en#line-25)

  Source: [project.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fproject.h&lang=en#line-26) · [LMX adapter: math.lm2:21838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21838) · [project.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fproject.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0e99ecb9f11f4c07).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_project_no`](../../docs/core_catalog/bindings/math.lm2#L21856)

  **Call shape [`glmc_project_no`](../../docs/core_catalog/bindings/math.lm2#L21856):**

  ```lm2
  math\linear\cglm\glmc_project_no(input_pos input_m input_vp input_dest)
  ```

  **C implementation:** [project_no.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_no.c&lang=en#line-19)

  Source: [project_no.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fproject_no.h&lang=en#line-22) · [LMX adapter: math.lm2:21838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21838) · [project_no.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_no.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_62b54576825777f7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_project_z`](../../docs/core_catalog/bindings/math.lm2#L21735)

  **Call shape [`glmc_project_z`](../../docs/core_catalog/bindings/math.lm2#L21735):**

  ```lm2
  math\linear\cglm\glmc_project_z(input_pos input_m)
  ```

  **C implementation:** [project.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fproject.c&lang=en#line-31)

  Source: [project.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fproject.h&lang=en#line-30) · [LMX adapter: math.lm2:21728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21728) · [project.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fproject.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e7a1c175459340c1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_project_z_no`](../../docs/core_catalog/bindings/math.lm2#L21741)

  **Call shape [`glmc_project_z_no`](../../docs/core_catalog/bindings/math.lm2#L21741):**

  ```lm2
  math\linear\cglm\glmc_project_z_no(input_pos input_m)
  ```

  **C implementation:** [project_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_no.c&lang=en#line-25)

  Source: [project_no.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fproject_no.h&lang=en#line-26) · [LMX adapter: math.lm2:21728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21728) · [project_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_no.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4b7eb401ce302191).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_project_z_zo`](../../docs/core_catalog/bindings/math.lm2#L21747)

  **Call shape [`glmc_project_z_zo`](../../docs/core_catalog/bindings/math.lm2#L21747):**

  ```lm2
  math\linear\cglm\glmc_project_z_zo(input_pos input_m)
  ```

  **C implementation:** [project_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_zo.c&lang=en#line-25)

  Source: [project_zo.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fproject_zo.h&lang=en#line-26) · [LMX adapter: math.lm2:21728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21728) · [project_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_zo.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_97bef63ec98e47b0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_project_zo`](../../docs/core_catalog/bindings/math.lm2#L21864)

  **Call shape [`glmc_project_zo`](../../docs/core_catalog/bindings/math.lm2#L21864):**

  ```lm2
  math\linear\cglm\glmc_project_zo(input_pos input_m input_vp input_dest)
  ```

  **C implementation:** [project_zo.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_zo.c&lang=en#line-19)

  Source: [project_zo.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fproject_zo.h&lang=en#line-22) · [LMX adapter: math.lm2:21838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21838) · [project_zo.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_zo.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_688c8668beb3df89).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_unproject`](../../docs/core_catalog/bindings/math.lm2#L21872)

  **Call shape [`glmc_unproject`](../../docs/core_catalog/bindings/math.lm2#L21872):**

  ```lm2
  math\linear\cglm\glmc_unproject(input_pos input_m input_vp input_dest)
  ```

  **C implementation:** [project.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fproject.c&lang=en#line-19)

  Source: [project.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fproject.h&lang=en#line-22) · [LMX adapter: math.lm2:21838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21838) · [project.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fproject.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_74480b0dd0f85e38).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_unprojecti`](../../docs/core_catalog/bindings/math.lm2#L21791)

  **Call shape [`glmc_unprojecti`](../../docs/core_catalog/bindings/math.lm2#L21791):**

  ```lm2
  math\linear\cglm\glmc_unprojecti(input_pos input_invMat input_vp input_dest)
  ```

  **C implementation:** [project.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fproject.c&lang=en#line-13)

  Source: [project.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fproject.h&lang=en#line-18) · [LMX adapter: math.lm2:21781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21781) · [project.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fproject.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bc471cf25e5e9877).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_unprojecti_no`](../../docs/core_catalog/bindings/math.lm2#L21799)

  **Call shape [`glmc_unprojecti_no`](../../docs/core_catalog/bindings/math.lm2#L21799):**

  ```lm2
  math\linear\cglm\glmc_unprojecti_no(input_pos input_invMat input_vp input_dest)
  ```

  **C implementation:** [project_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_no.c&lang=en#line-13)

  Source: [project_no.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fproject_no.h&lang=en#line-18) · [LMX adapter: math.lm2:21781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21781) · [project_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_no.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_123af4bd2580fe54).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_unprojecti_zo`](../../docs/core_catalog/bindings/math.lm2#L21807)

  **Call shape [`glmc_unprojecti_zo`](../../docs/core_catalog/bindings/math.lm2#L21807):**

  ```lm2
  math\linear\cglm\glmc_unprojecti_zo(input_pos input_invMat input_vp input_dest)
  ```

  **C implementation:** [project_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_zo.c&lang=en#line-13)

  Source: [project_zo.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fproject_zo.h&lang=en#line-18) · [LMX adapter: math.lm2:21781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21781) · [project_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_zo.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b73cd4f5f9408a63).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Linear algebra](https://en.wikipedia.org/wiki/Linear_algebra) · [Repository: cglm](https://github.com/recp/cglm)

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
