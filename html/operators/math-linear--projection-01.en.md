# Cameras and projections — 1

Cameras and projections — the cglm library.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math.linear`.

A view matrix defines the camera placement; a projection matrix maps camera space to clip space. The `lh` and `rh` suffixes select left- and right-handed coordinates; `zo` and `no` select depth ranges `[0, 1]` and `[-1, 1]`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lm2) · [Example](../../docs/core_catalog/bindings/help/extras_cglm.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8586) | Vectors, matrices, quaternions and graphics transforms. |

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

- [`math.linear\aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L20344)

  check if AABB intersects with frustum planes

  **Call shape [`glm_aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L20344):**

  ```lm2
  math.linear\cglm\aabb_frustum(input_box input_planes)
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

  **Implementation in header:** [box.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-136) · [LMX adapter: math.lm2:20336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20336)

  Source: [box.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-120) · [LMX adapter: math.lm2:20336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20336) · [box.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbox.h&lang=en#line-136) · [LMX adapter: math.lm2:20336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20336)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d8f3ad8110823e84).

  <a id="reading-method-capi_d8f3ad8110823e84"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\frustum`](../../docs/core_catalog/bindings/math.lm2#L13050)

  set up perspective projection matrix

  **Call shape [`glm_frustum`](../../docs/core_catalog/bindings/math.lm2#L13050):**

  ```lm2
  math.linear\cglm\frustum(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Implementation in header:** [cam.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-107) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13038)

  Source: [cam.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-94) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13038) · [cam.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-107) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13038)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ac22bf1b147665fe).

  <a id="reading-method-capi_ac22bf1b147665fe"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\frustum_box`](../../docs/core_catalog/bindings/math.lm2#L22500)

  finds bounding box of frustum relative to given matrix e.g. view mat

  **Call shape [`glm_frustum_box`](../../docs/core_catalog/bindings/math.lm2#L22500):**

  ```lm2
  math.linear\cglm\frustum_box(input_corners input_m input_box)
  ```

  **Implementation in header:** [frustum.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=en#line-185) · [LMX adapter: math.lm2:22491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22491)

  Source: [frustum.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=en#line-176) · [LMX adapter: math.lm2:22491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22491) · [frustum.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=en#line-185) · [LMX adapter: math.lm2:22491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22491)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d5f52dd163d0b847).

  <a id="reading-method-capi_d5f52dd163d0b847"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\frustum_center`](../../docs/core_catalog/bindings/math.lm2#L22519)

  finds center of view frustum

  **Call shape [`glm_frustum_center`](../../docs/core_catalog/bindings/math.lm2#L22519):**

  ```lm2
  math.linear\cglm\frustum_center(input_corners input_dest)
  ```

  **Implementation in header:** [frustum.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=en#line-160) · [LMX adapter: math.lm2:22512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22512)

  Source: [frustum.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=en#line-152) · [LMX adapter: math.lm2:22512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22512) · [frustum.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=en#line-160) · [LMX adapter: math.lm2:22512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22512)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b35fa9020eaebc03).

  <a id="reading-method-capi_b35fa9020eaebc03"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L18021)

  extracts view frustum corners using clip-space coordinates

  **Call shape [`glm_frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L18021):**

  ```lm2
  math.linear\cglm\frustum_corners(input_invMat input_dest)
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

  **Implementation in header:** [frustum.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=en#line-117) · [LMX adapter: math.lm2:18014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18014)

  Source: [frustum.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=en#line-92) · [LMX adapter: math.lm2:18014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18014) · [frustum.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=en#line-117) · [LMX adapter: math.lm2:18014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18014)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_040d92d452dccbe4).

  <a id="reading-method-capi_040d92d452dccbe4"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L22478)

  finds planes corners which is between near and far planes (parallel)

  **Call shape [`glm_frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L22478):**

  ```lm2
  math.linear\cglm\frustum_corners_at(input_corners input_splitDist input_farDist input_planeCorners)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this will be helpful if you want to split a frustum e.g. CSM/PSSM. This will
  find planes' corners but you will need to one more plane.
  Actually you have it, it is near, far or created previously with this func ;)

  </details>

  **Implementation in header:** [frustum.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=en#line-223) · [LMX adapter: math.lm2:22468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22468)

  Source: [frustum.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=en#line-209) · [LMX adapter: math.lm2:22468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22468) · [frustum.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=en#line-223) · [LMX adapter: math.lm2:22468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22468)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8bc8345847424a56).

  <a id="reading-method-capi_8bc8345847424a56"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13062)

  set up perspective peprojection matrix with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13062):**

  ```lm2
  math.linear\cglm\frustum_lh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Implementation in header:** [persp_lh_no.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-72) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13038)

  Source: [persp_lh_no.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-57) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13038) · [persp_lh_no.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-72) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13038)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4d5e6e87827a2946).

  <a id="reading-method-capi_4d5e6e87827a2946"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13074)

  set up perspective peprojection matrix with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13074):**

  ```lm2
  math.linear\cglm\frustum_lh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Implementation in header:** [persp_lh_zo.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-71) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13038)

  Source: [persp_lh_zo.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-57) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13038) · [persp_lh_zo.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-71) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13038)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_732973e5b9786f0b).

  <a id="reading-method-capi_732973e5b9786f0b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L18003)

  extracts view frustum planes

  **Call shape [`glm_frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L18003):**

  ```lm2
  math.linear\cglm\frustum_planes(input_m input_dest)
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

  **Implementation in header:** [frustum.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=en#line-72) · [LMX adapter: math.lm2:17996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17996)

  Source: [frustum.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=en#line-53) · [LMX adapter: math.lm2:17996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17996) · [frustum.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Ffrustum.h&lang=en#line-72) · [LMX adapter: math.lm2:17996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17996)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_843dd914354301dd).

  <a id="reading-method-capi_843dd914354301dd"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13086)

  set up perspective peprojection matrix with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13086):**

  ```lm2
  math.linear\cglm\frustum_rh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Implementation in header:** [persp_rh_no.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-72) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13038)

  Source: [persp_rh_no.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-57) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13038) · [persp_rh_no.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-72) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13038)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6ea71e90f9c76050).

  <a id="reading-method-capi_6ea71e90f9c76050"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13098)

  set up perspective peprojection matrix with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13098):**

  ```lm2
  math.linear\cglm\frustum_rh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Implementation in header:** [persp_rh_zo.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-71) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13038)

  Source: [persp_rh_zo.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-57) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13038) · [persp_rh_zo.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-71) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13038)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ccc8316aa183c9ff).

  <a id="reading-method-capi_ccc8316aa183c9ff"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_move_far`](../../docs/core_catalog/bindings/math.lm2#L16717)

  extend perspective projection matrix's far distance

  **Call shape [`glm_persp_move_far`](../../docs/core_catalog/bindings/math.lm2#L16717):**

  ```lm2
  math.linear\cglm\persp_move_far(input_proj input_deltaFar)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this function does not guarantee far >= near, be aware of that!

  </details>

  **Implementation in header:** [cam.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-314) · [LMX adapter: math.lm2:16680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16680)

  Source: [cam.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-304) · [LMX adapter: math.lm2:16680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16680) · [cam.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-314) · [LMX adapter: math.lm2:16680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16680)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_341aa9f3bead5391).

  <a id="reading-method-capi_341aa9f3bead5391"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_move_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L16725)

  extend perspective projection matrix's far distance with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_persp_move_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L16725):**

  ```lm2
  math.linear\cglm\persp_move_far_lh_no(input_proj input_deltaFar)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this function does not guarantee far >= near, be aware of that!

  </details>

  **Implementation in header:** [persp_lh_no.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-213) · [LMX adapter: math.lm2:16680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16680)

  Source: [persp_lh_no.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-201) · [LMX adapter: math.lm2:16680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16680) · [persp_lh_no.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-213) · [LMX adapter: math.lm2:16680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16680)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_82337247923c953a).

  <a id="reading-method-capi_82337247923c953a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_move_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L16733)

  extend perspective projection matrix's far distance with a left-hand coordinate system and a clip-space with depth values from zero to one.

  **Call shape [`glm_persp_move_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L16733):**

  ```lm2
  math.linear\cglm\persp_move_far_lh_zo(input_proj input_deltaFar)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this function does not guarantee far >= near, be aware of that!

  </details>

  **Implementation in header:** [persp_lh_zo.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-165) · [LMX adapter: math.lm2:16680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16680)

  Source: [persp_lh_zo.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-153) · [LMX adapter: math.lm2:16680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16680) · [persp_lh_zo.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-165) · [LMX adapter: math.lm2:16680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16680)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_786df3d8fe20b7d8).

  <a id="reading-method-capi_786df3d8fe20b7d8"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_move_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L16741)

  extend perspective projection matrix's far distance with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_persp_move_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L16741):**

  ```lm2
  math.linear\cglm\persp_move_far_rh_no(input_proj input_deltaFar)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this function does not guarantee far >= near, be aware of that!

  </details>

  **Implementation in header:** [persp_rh_no.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-213) · [LMX adapter: math.lm2:16680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16680)

  Source: [persp_rh_no.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-201) · [LMX adapter: math.lm2:16680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16680) · [persp_rh_no.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-213) · [LMX adapter: math.lm2:16680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16680)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_57858236b6d9a642).

  <a id="reading-method-capi_57858236b6d9a642"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_move_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L16749)

  extend perspective projection matrix's far distance with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_persp_move_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L16749):**

  ```lm2
  math.linear\cglm\persp_move_far_rh_zo(input_proj input_deltaFar)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this function does not guarantee far >= near, be aware of that!

  </details>

  **Implementation in header:** [persp_rh_zo.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-210) · [LMX adapter: math.lm2:16680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16680)

  Source: [persp_rh_zo.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-199) · [LMX adapter: math.lm2:16680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16680) · [persp_rh_zo.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-210) · [LMX adapter: math.lm2:16680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16680)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7523249a534f1ad7).

  <a id="reading-method-capi_7523249a534f1ad7"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\perspective`](../../docs/core_catalog/bindings/math.lm2#L13384)

  set up perspective projection matrix

  **Call shape [`glm_perspective`](../../docs/core_catalog/bindings/math.lm2#L13384):**

  ```lm2
  math.linear\cglm\perspective(input_fovy input_aspect input_nearZ input_farZ input_dest)
  ```

  **Implementation in header:** [cam.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-270) · [LMX adapter: math.lm2:13365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13365)

  Source: [cam.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-259) · [LMX adapter: math.lm2:13365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13365) · [cam.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-270) · [LMX adapter: math.lm2:13365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13365)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6545221e52f076ab).

  <a id="reading-method-capi_6545221e52f076ab"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\perspective_default`](../../docs/core_catalog/bindings/math.lm2#L13731)

  set up perspective projection matrix with default near/far and angle values

  **Call shape [`glm_perspective_default`](../../docs/core_catalog/bindings/math.lm2#L13731):**

  ```lm2
  math.linear\cglm\perspective_default(input_aspect input_dest)
  ```

  **Implementation in header:** [cam.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-335) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647)

  Source: [cam.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-326) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647) · [cam.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-335) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_21958ac5cf7302d2).

  <a id="reading-method-capi_21958ac5cf7302d2"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\perspective_default_infinite`](../../docs/core_catalog/bindings/math.lm2#L13738)

  set up infinite perspective projection matrix with default near and angle values

  **Call shape [`glm_perspective_default_infinite`](../../docs/core_catalog/bindings/math.lm2#L13738):**

  ```lm2
  math.linear\cglm\perspective_default_infinite(input_aspect input_dest)
  ```

  **Implementation in header:** [cam.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-356) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647)

  Source: [cam.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-347) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647) · [cam.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-356) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c2881cd2f356dcf3).

  <a id="reading-method-capi_c2881cd2f356dcf3"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\perspective_default_infinite_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13746)

  set up infinite perspective projection matrix with default near and angle values with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_perspective_default_infinite_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13746):**

  ```lm2
  math.linear\cglm\perspective_default_infinite_lh_no(input_aspect input_dest)
  ```

  **Implementation in header:** [persp_lh_no.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-179) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647)

  Source: [persp_lh_no.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-169) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647) · [persp_lh_no.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-179) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f3665eea07e42a83).

  <a id="reading-method-capi_f3665eea07e42a83"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\perspective_default_infinite_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13754)

  set up infinite perspective projection matrix with default near and angle values with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_perspective_default_infinite_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13754):**

  ```lm2
  math.linear\cglm\perspective_default_infinite_lh_zo(input_aspect input_dest)
  ```

  **Implementation in header:** [persp_lh_zo.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-203) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647)

  Source: [persp_lh_zo.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-193) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647) · [persp_lh_zo.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-203) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0d9b45be416e5240).

  <a id="reading-method-capi_0d9b45be416e5240"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\perspective_default_infinite_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13762)

  set up infinite perspective projection matrix with default near and angle values with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_perspective_default_infinite_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13762):**

  ```lm2
  math.linear\cglm\perspective_default_infinite_rh_no(input_aspect input_dest)
  ```

  **Implementation in header:** [persp_rh_no.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-179) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647)

  Source: [persp_rh_no.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-169) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647) · [persp_rh_no.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-179) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4417c4fae0e99283).

  <a id="reading-method-capi_4417c4fae0e99283"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\perspective_default_infinite_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13770)

  set up infinite perspective projection matrix with default near and angle values with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_perspective_default_infinite_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13770):**

  ```lm2
  math.linear\cglm\perspective_default_infinite_rh_zo(input_aspect input_dest)
  ```

  **Implementation in header:** [persp_rh_zo.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-177) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647)

  Source: [persp_rh_zo.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-167) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647) · [persp_rh_zo.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-177) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3e58f8b0028d1679).

  <a id="reading-method-capi_3e58f8b0028d1679"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\perspective_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13778)

  set up perspective projection matrix with default near/far and angle values with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_perspective_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13778):**

  ```lm2
  math.linear\cglm\perspective_default_lh_no(input_aspect input_dest)
  ```

  **Implementation in header:** [persp_lh_no.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-165) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647)

  Source: [persp_lh_no.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-155) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647) · [persp_lh_no.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-165) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e9388c568f9f8abc).

  <a id="reading-method-capi_e9388c568f9f8abc"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\perspective_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13786)

  set up perspective projection matrix with default near/far and angle values with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_perspective_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13786):**

  ```lm2
  math.linear\cglm\perspective_default_lh_zo(input_aspect input_dest)
  ```

  **Implementation in header:** [persp_lh_zo.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-189) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647)

  Source: [persp_lh_zo.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-179) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647) · [persp_lh_zo.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-189) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1d72d757134efc03).

  <a id="reading-method-capi_1d72d757134efc03"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\perspective_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13794)

  set up perspective projection matrix with default near/far and angle values with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_perspective_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13794):**

  ```lm2
  math.linear\cglm\perspective_default_rh_no(input_aspect input_dest)
  ```

  **Implementation in header:** [persp_rh_no.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-165) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647)

  Source: [persp_rh_no.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-155) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647) · [persp_rh_no.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-165) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1d204f949635a30b).

  <a id="reading-method-capi_1d204f949635a30b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\perspective_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13802)

  set up perspective projection matrix with default near/far and angle values with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_perspective_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13802):**

  ```lm2
  math.linear\cglm\perspective_default_rh_zo(input_aspect input_dest)
  ```

  **Implementation in header:** [persp_rh_zo.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-163) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647)

  Source: [persp_rh_zo.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-153) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647) · [persp_rh_zo.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-163) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_aecd997912fb65e2).

  <a id="reading-method-capi_aecd997912fb65e2"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\perspective_infinite`](../../docs/core_catalog/bindings/math.lm2#L13446)

  set up perspective projection matrix with infinite far plane

  **Call shape [`glm_perspective_infinite`](../../docs/core_catalog/bindings/math.lm2#L13446):**

  ```lm2
  math.linear\cglm\perspective_infinite(input_fovy input_aspect input_nearZ input_dest)
  ```

  **Implementation in header:** [cam.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-292) · [LMX adapter: math.lm2:13429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13429)

  Source: [cam.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-282) · [LMX adapter: math.lm2:13429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13429) · [cam.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-292) · [LMX adapter: math.lm2:13429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13429)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5405e15cb64c37c0).

  <a id="reading-method-capi_5405e15cb64c37c0"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\perspective_infinite_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13455)

  set up infinite perspective projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_perspective_infinite_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13455):**

  ```lm2
  math.linear\cglm\perspective_infinite_lh_no(input_fovy input_aspect input_nearZ input_dest)
  ```

  **Implementation in header:** [persp_lh_no.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-138) · [LMX adapter: math.lm2:13429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13429)

  Source: [persp_lh_no.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-126) · [LMX adapter: math.lm2:13429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13429) · [persp_lh_no.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-138) · [LMX adapter: math.lm2:13429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13429)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_73e65ac9733866a5).

  <a id="reading-method-capi_73e65ac9733866a5"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\perspective_infinite_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13464)

  set up infinite perspective projection matrix with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_perspective_infinite_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13464):**

  ```lm2
  math.linear\cglm\perspective_infinite_lh_zo(input_fovy input_aspect input_nearZ input_dest)
  ```

  **Implementation in header:** [persp_lh_zo.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-136) · [LMX adapter: math.lm2:13429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13429)

  Source: [persp_lh_zo.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-124) · [LMX adapter: math.lm2:13429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13429) · [persp_lh_zo.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-136) · [LMX adapter: math.lm2:13429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13429)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5ed40277063ad9c7).

  <a id="reading-method-capi_5ed40277063ad9c7"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\perspective_infinite_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13473)

  set up infinite perspective projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_perspective_infinite_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13473):**

  ```lm2
  math.linear\cglm\perspective_infinite_rh_no(input_fovy input_aspect input_nearZ input_dest)
  ```

  **Implementation in header:** [persp_rh_no.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-138) · [LMX adapter: math.lm2:13429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13429)

  Source: [persp_rh_no.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-126) · [LMX adapter: math.lm2:13429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13429) · [persp_rh_no.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-138) · [LMX adapter: math.lm2:13429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13429)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9d143fea10dad88c).

  <a id="reading-method-capi_9d143fea10dad88c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\perspective_infinite_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13482)

  set up infinite perspective projection matrix with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_perspective_infinite_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13482):**

  ```lm2
  math.linear\cglm\perspective_infinite_rh_zo(input_fovy input_aspect input_nearZ input_dest)
  ```

  **Implementation in header:** [persp_rh_zo.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-136) · [LMX adapter: math.lm2:13429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13429)

  Source: [persp_rh_zo.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-124) · [LMX adapter: math.lm2:13429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13429) · [persp_rh_zo.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-136) · [LMX adapter: math.lm2:13429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13429)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_94365d9f6fb7a044).

  <a id="reading-method-capi_94365d9f6fb7a044"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\perspective_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13394)

  set up perspective projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_perspective_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13394):**

  ```lm2
  math.linear\cglm\perspective_lh_no(input_fovy input_aspect input_nearZ input_farZ input_dest)
  ```

  **Implementation in header:** [persp_lh_no.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-107) · [LMX adapter: math.lm2:13365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13365)

  Source: [persp_lh_no.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-94) · [LMX adapter: math.lm2:13365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13365) · [persp_lh_no.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-107) · [LMX adapter: math.lm2:13365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13365)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_49aa166c871b6e60).

  <a id="reading-method-capi_49aa166c871b6e60"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\perspective_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13404)

  set up perspective projection matrix with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_perspective_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13404):**

  ```lm2
  math.linear\cglm\perspective_lh_zo(input_fovy input_aspect input_nearZ input_farZ input_dest)
  ```

  **Implementation in header:** [persp_lh_zo.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-105) · [LMX adapter: math.lm2:13365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13365)

  Source: [persp_lh_zo.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-93) · [LMX adapter: math.lm2:13365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13365) · [persp_lh_zo.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-105) · [LMX adapter: math.lm2:13365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13365)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_054e053bec04ce21).

  <a id="reading-method-capi_054e053bec04ce21"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\perspective_resize`](../../docs/core_catalog/bindings/math.lm2#L13844)

  resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized

  **Call shape [`glm_perspective_resize`](../../docs/core_catalog/bindings/math.lm2#L13844):**

  ```lm2
  math.linear\cglm\perspective_resize(input_aspect input_proj)
  ```

  <a id="worked-capi_6d0eec64aebcedf7"></a>
  **LMX example · `glm_perspective_resize`**

  Count calls to `perspective_resize` while processing the next item.

  ```lm2
  if: hasItem
      math.linear\cglm\perspective_resize(aspect proj)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **Implementation in header:** [cam.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-378) · [LMX adapter: math.lm2:13806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13806)

  Source: [cam.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-368) · [LMX adapter: math.lm2:13806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13806) · [cam.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-378) · [LMX adapter: math.lm2:13806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13806)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6d0eec64aebcedf7).

  <a id="reading-method-capi_6d0eec64aebcedf7"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\perspective_resize_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13852)

  resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport resized with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_perspective_resize_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13852):**

  ```lm2
  math.linear\cglm\perspective_resize_lh_no(input_aspect input_proj)
  ```

  **Implementation in header:** [persp_lh_no.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-194) · [LMX adapter: math.lm2:13806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13806)

  Source: [persp_lh_no.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-183) · [LMX adapter: math.lm2:13806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13806) · [persp_lh_no.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-194) · [LMX adapter: math.lm2:13806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13806)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_89609f84d9c19df9).

  <a id="reading-method-capi_89609f84d9c19df9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\perspective_resize_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13860)

  resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized

  **Call shape [`glm_perspective_resize_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13860):**

  ```lm2
  math.linear\cglm\perspective_resize_lh_zo(input_aspect input_proj)
  ```

  **Implementation in header:** [persp_lh_zo.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-217) · [LMX adapter: math.lm2:13806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13806)

  Source: [persp_lh_zo.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-207) · [LMX adapter: math.lm2:13806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13806) · [persp_lh_zo.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-217) · [LMX adapter: math.lm2:13806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13806)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f1034e9245063997).

  <a id="reading-method-capi_f1034e9245063997"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\perspective_resize_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13868)

  resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport resized with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_perspective_resize_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13868):**

  ```lm2
  math.linear\cglm\perspective_resize_rh_no(input_aspect input_proj)
  ```

  **Implementation in header:** [persp_rh_no.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-194) · [LMX adapter: math.lm2:13806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13806)

  Source: [persp_rh_no.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-183) · [LMX adapter: math.lm2:13806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13806) · [persp_rh_no.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-194) · [LMX adapter: math.lm2:13806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13806)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7da8acd62cad6f02).

  <a id="reading-method-capi_7da8acd62cad6f02"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\perspective_resize_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13876)

  resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport resized with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_perspective_resize_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13876):**

  ```lm2
  math.linear\cglm\perspective_resize_rh_zo(input_aspect input_proj)
  ```

  **Implementation in header:** [persp_rh_zo.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-192) · [LMX adapter: math.lm2:13806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13806)

  Source: [persp_rh_zo.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-181) · [LMX adapter: math.lm2:13806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13806) · [persp_rh_zo.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-192) · [LMX adapter: math.lm2:13806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13806)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_83613593b4780730).

  <a id="reading-method-capi_83613593b4780730"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\perspective_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13414)

  set up perspective projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_perspective_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13414):**

  ```lm2
  math.linear\cglm\perspective_rh_no(input_fovy input_aspect input_nearZ input_farZ input_dest)
  ```

  **Implementation in header:** [persp_rh_no.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-107) · [LMX adapter: math.lm2:13365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13365)

  Source: [persp_rh_no.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-94) · [LMX adapter: math.lm2:13365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13365) · [persp_rh_no.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-107) · [LMX adapter: math.lm2:13365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13365)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3ee546d476f0ac13).

  <a id="reading-method-capi_3ee546d476f0ac13"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\perspective_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13424)

  set up perspective projection matrix with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_perspective_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13424):**

  ```lm2
  math.linear\cglm\perspective_rh_zo(input_fovy input_aspect input_nearZ input_farZ input_dest)
  ```

  **Implementation in header:** [persp_rh_zo.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-105) · [LMX adapter: math.lm2:13365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13365)

  Source: [persp_rh_zo.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-93) · [LMX adapter: math.lm2:13365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13365) · [persp_rh_zo.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-105) · [LMX adapter: math.lm2:13365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13365)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ca180f438d646ab3).

  <a id="reading-method-capi_ca180f438d646ab3"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L20355)

  **Call shape [`glmc_aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L20355):**

  ```lm2
  math.linear\cglm\glmc_aabb_frustum(input_box input_planes)
  ```

  **C implementation:** [box.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-40)

  Source: [box.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbox.h&lang=en#line-37) · [LMX adapter: math.lm2:20348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20348) · [box.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbox.c&lang=en#line-40)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1d1434935fdf4747).

  <a id="reading-method-capi_1d1434935fdf4747"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_frustum`](../../docs/core_catalog/bindings/math.lm2#L13109)

  **Call shape [`glmc_frustum`](../../docs/core_catalog/bindings/math.lm2#L13109):**

  ```lm2
  math.linear\cglm\glmc_frustum(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **C implementation:** [cam.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-13)

  Source: [cam.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-18) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13038) · [cam.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_21e5d6fb9cc03775).

  <a id="reading-method-capi_21e5d6fb9cc03775"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_frustum_box`](../../docs/core_catalog/bindings/math.lm2#L22507)

  **Call shape [`glmc_frustum_box`](../../docs/core_catalog/bindings/math.lm2#L22507):**

  ```lm2
  math.linear\cglm\glmc_frustum_box(input_corners input_m input_box)
  ```

  **C implementation:** [frustum.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Ffrustum.c&lang=en#line-31)

  Source: [frustum.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Ffrustum.h&lang=en#line-30) · [LMX adapter: math.lm2:22491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22491) · [frustum.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Ffrustum.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_eb193ae2c8ca590b).

  <a id="reading-method-capi_eb193ae2c8ca590b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_frustum_center`](../../docs/core_catalog/bindings/math.lm2#L22525)

  **Call shape [`glmc_frustum_center`](../../docs/core_catalog/bindings/math.lm2#L22525):**

  ```lm2
  math.linear\cglm\glmc_frustum_center(input_corners input_dest)
  ```

  **C implementation:** [frustum.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Ffrustum.c&lang=en#line-25)

  Source: [frustum.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Ffrustum.h&lang=en#line-26) · [LMX adapter: math.lm2:22512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22512) · [frustum.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Ffrustum.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_20b00c93d452ec63).

  <a id="reading-method-capi_20b00c93d452ec63"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L18027)

  **Call shape [`glmc_frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L18027):**

  ```lm2
  math.linear\cglm\glmc_frustum_corners(input_invMat input_dest)
  ```

  **C implementation:** [frustum.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Ffrustum.c&lang=en#line-19)

  Source: [frustum.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Ffrustum.h&lang=en#line-22) · [LMX adapter: math.lm2:18014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18014) · [frustum.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Ffrustum.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8d1eb8a94189b646).

  <a id="reading-method-capi_8d1eb8a94189b646"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L22486)

  **Call shape [`glmc_frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L22486):**

  ```lm2
  math.linear\cglm\glmc_frustum_corners_at(input_corners input_splitDist input_farDist input_planeCorners)
  ```

  **C implementation:** [frustum.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Ffrustum.c&lang=en#line-37)

  Source: [frustum.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Ffrustum.h&lang=en#line-34) · [LMX adapter: math.lm2:22468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22468) · [frustum.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Ffrustum.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3aedad845427f083).

  <a id="reading-method-capi_3aedad845427f083"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13120)

  **Call shape [`glmc_frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13120):**

  ```lm2
  math.linear\cglm\glmc_frustum_lh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **C implementation:** [persp_lh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-13)

  Source: [persp_lh_no.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-18) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13038) · [persp_lh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_565b94abe1ee9203).

  <a id="reading-method-capi_565b94abe1ee9203"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13131)

  **Call shape [`glmc_frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13131):**

  ```lm2
  math.linear\cglm\glmc_frustum_lh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **C implementation:** [persp_lh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-13)

  Source: [persp_lh_zo.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-18) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13038) · [persp_lh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7e0bfbd2524e42bd).

  <a id="reading-method-capi_7e0bfbd2524e42bd"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L18009)

  **Call shape [`glmc_frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L18009):**

  ```lm2
  math.linear\cglm\glmc_frustum_planes(input_m input_dest)
  ```

  **C implementation:** [frustum.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Ffrustum.c&lang=en#line-13)

  Source: [frustum.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Ffrustum.h&lang=en#line-18) · [LMX adapter: math.lm2:17996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17996) · [frustum.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Ffrustum.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8b0fe8249d8d779f).

  <a id="reading-method-capi_8b0fe8249d8d779f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13142)

  **Call shape [`glmc_frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13142):**

  ```lm2
  math.linear\cglm\glmc_frustum_rh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **C implementation:** [persp_rh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-13)

  Source: [persp_rh_no.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-18) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13038) · [persp_rh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e9352ce7355b11ec).

  <a id="reading-method-capi_e9352ce7355b11ec"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13153)

  **Call shape [`glmc_frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13153):**

  ```lm2
  math.linear\cglm\glmc_frustum_rh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **C implementation:** [persp_rh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-13)

  Source: [persp_rh_zo.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-18) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13038) · [persp_rh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_74a6f118eb73ad78).

  <a id="reading-method-capi_74a6f118eb73ad78"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_move_far`](../../docs/core_catalog/bindings/math.lm2#L16686)

  **Call shape [`glmc_persp_move_far`](../../docs/core_catalog/bindings/math.lm2#L16686):**

  ```lm2
  math.linear\cglm\glmc_persp_move_far(input_proj input_deltaFar)
  ```

  **C implementation:** [cam.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-73)

  Source: [cam.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-60) · [LMX adapter: math.lm2:16680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16680) · [cam.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-73)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4c7f3dc456ca6798).

  <a id="reading-method-capi_4c7f3dc456ca6798"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_move_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L16692)

  **Call shape [`glmc_persp_move_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L16692):**

  ```lm2
  math.linear\cglm\glmc_persp_move_far_lh_no(input_proj input_deltaFar)
  ```

  **C implementation:** [persp_lh_no.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-45)

  Source: [persp_lh_no.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-37) · [LMX adapter: math.lm2:16680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16680) · [persp_lh_no.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_43bb165b36a58555).

  <a id="reading-method-capi_43bb165b36a58555"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_move_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L16698)

  **Call shape [`glmc_persp_move_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L16698):**

  ```lm2
  math.linear\cglm\glmc_persp_move_far_lh_zo(input_proj input_deltaFar)
  ```

  **C implementation:** [persp_lh_zo.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-45)

  Source: [persp_lh_zo.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-37) · [LMX adapter: math.lm2:16680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16680) · [persp_lh_zo.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_af974bfdf6ab58fb).

  <a id="reading-method-capi_af974bfdf6ab58fb"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_move_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L16704)

  **Call shape [`glmc_persp_move_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L16704):**

  ```lm2
  math.linear\cglm\glmc_persp_move_far_rh_no(input_proj input_deltaFar)
  ```

  **C implementation:** [persp_rh_no.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-45)

  Source: [persp_rh_no.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-37) · [LMX adapter: math.lm2:16680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16680) · [persp_rh_no.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c5e80dd7424d2beb).

  <a id="reading-method-capi_c5e80dd7424d2beb"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_move_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L16710)

  **Call shape [`glmc_persp_move_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L16710):**

  ```lm2
  math.linear\cglm\glmc_persp_move_far_rh_zo(input_proj input_deltaFar)
  ```

  **C implementation:** [persp_rh_zo.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-45)

  Source: [persp_rh_zo.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-37) · [LMX adapter: math.lm2:16680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16680) · [persp_rh_zo.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d5f3c11f75926e3c).

  <a id="reading-method-capi_d5f3c11f75926e3c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_perspective`](../../docs/core_catalog/bindings/math.lm2#L13374)

  **Call shape [`glmc_perspective`](../../docs/core_catalog/bindings/math.lm2#L13374):**

  ```lm2
  math.linear\cglm\glmc_perspective(input_fovy input_aspect input_nearZ input_farZ input_dest)
  ```

  **C implementation:** [cam.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-61)

  Source: [cam.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-52) · [LMX adapter: math.lm2:13365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13365) · [cam.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-61)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d8d19838f95bdd8a).

  <a id="reading-method-capi_d8d19838f95bdd8a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_perspective_default`](../../docs/core_catalog/bindings/math.lm2#L13683)

  **Call shape [`glmc_perspective_default`](../../docs/core_catalog/bindings/math.lm2#L13683):**

  ```lm2
  math.linear\cglm\glmc_perspective_default(input_aspect input_dest)
  ```

  **C implementation:** [cam.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-79)

  Source: [cam.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-64) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647) · [cam.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-79)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c075122a5ff90537).

  <a id="reading-method-capi_c075122a5ff90537"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_perspective_default_infinite`](../../docs/core_catalog/bindings/math.lm2#L13689)

  **Call shape [`glmc_perspective_default_infinite`](../../docs/core_catalog/bindings/math.lm2#L13689):**

  ```lm2
  math.linear\cglm\glmc_perspective_default_infinite(input_aspect input_dest)
  ```

  **C implementation:** [cam.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-85)

  Source: [cam.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-68) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647) · [cam.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-85)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a836ccf83eaf6ae7).

  <a id="reading-method-capi_a836ccf83eaf6ae7"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_perspective_infinite`](../../docs/core_catalog/bindings/math.lm2#L13437)

  **Call shape [`glmc_perspective_infinite`](../../docs/core_catalog/bindings/math.lm2#L13437):**

  ```lm2
  math.linear\cglm\glmc_perspective_infinite(input_fovy input_aspect input_nearZ input_dest)
  ```

  **C implementation:** [cam.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-67)

  Source: [cam.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-56) · [LMX adapter: math.lm2:13429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13429) · [cam.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-67)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_23a5f3376205c037).

  <a id="reading-method-capi_23a5f3376205c037"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_perspective_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13334)

  **Call shape [`glmc_perspective_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13334):**

  ```lm2
  math.linear\cglm\glmc_perspective_lh_no(input_fovy input_aspect input_nearVal input_farVal input_dest)
  ```

  **C implementation:** [persp_lh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-25)

  Source: [persp_lh_no.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-25) · [LMX adapter: math.lm2:13325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13325) · [persp_lh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c939b1fffdb1da6c).

  <a id="reading-method-capi_c939b1fffdb1da6c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_perspective_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13343)

  **Call shape [`glmc_perspective_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13343):**

  ```lm2
  math.linear\cglm\glmc_perspective_lh_zo(input_fovy input_aspect input_nearVal input_farVal input_dest)
  ```

  **C implementation:** [persp_lh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-25)

  Source: [persp_lh_zo.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-25) · [LMX adapter: math.lm2:13325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13325) · [persp_lh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8d9a3cf530912be4).

  <a id="reading-method-capi_8d9a3cf530912be4"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_perspective_resize`](../../docs/core_catalog/bindings/math.lm2#L13812)

  **Call shape [`glmc_perspective_resize`](../../docs/core_catalog/bindings/math.lm2#L13812):**

  ```lm2
  math.linear\cglm\glmc_perspective_resize(input_aspect input_proj)
  ```

  **C implementation:** [cam.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-91)

  Source: [cam.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-72) · [LMX adapter: math.lm2:13806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13806) · [cam.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-91)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6551063848a7864a).

  <a id="reading-method-capi_6551063848a7864a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_perspective_resize_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13818)

  **Call shape [`glmc_perspective_resize_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13818):**

  ```lm2
  math.linear\cglm\glmc_perspective_resize_lh_no(input_aspect input_proj)
  ```

  **C implementation:** [persp_lh_no.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-39)

  Source: [persp_lh_no.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-33) · [LMX adapter: math.lm2:13806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13806) · [persp_lh_no.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-39)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_23dc688da3bf2d85).

  <a id="reading-method-capi_23dc688da3bf2d85"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_perspective_resize_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13824)

  **Call shape [`glmc_perspective_resize_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13824):**

  ```lm2
  math.linear\cglm\glmc_perspective_resize_lh_zo(input_aspect input_proj)
  ```

  **C implementation:** [persp_lh_zo.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-39)

  Source: [persp_lh_zo.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-33) · [LMX adapter: math.lm2:13806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13806) · [persp_lh_zo.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-39)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f2b8ae8269146b1f).

  <a id="reading-method-capi_f2b8ae8269146b1f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_perspective_resize_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13830)

  **Call shape [`glmc_perspective_resize_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13830):**

  ```lm2
  math.linear\cglm\glmc_perspective_resize_rh_no(input_aspect input_proj)
  ```

  **C implementation:** [persp_rh_no.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-39)

  Source: [persp_rh_no.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-33) · [LMX adapter: math.lm2:13806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13806) · [persp_rh_no.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-39)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4091aee1139b1845).

  <a id="reading-method-capi_4091aee1139b1845"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_perspective_resize_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13836)

  **Call shape [`glmc_perspective_resize_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13836):**

  ```lm2
  math.linear\cglm\glmc_perspective_resize_rh_zo(input_aspect input_proj)
  ```

  **C implementation:** [persp_rh_zo.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-39)

  Source: [persp_rh_zo.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-33) · [LMX adapter: math.lm2:13806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13806) · [persp_rh_zo.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-39)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_da1fdcdfca82ffd8).

  <a id="reading-method-capi_da1fdcdfca82ffd8"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_perspective_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13352)

  **Call shape [`glmc_perspective_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13352):**

  ```lm2
  math.linear\cglm\glmc_perspective_rh_no(input_fovy input_aspect input_nearVal input_farVal input_dest)
  ```

  **C implementation:** [persp_rh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-25)

  Source: [persp_rh_no.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-25) · [LMX adapter: math.lm2:13325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13325) · [persp_rh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_586cc202f9483802).

  <a id="reading-method-capi_586cc202f9483802"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_perspective_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13361)

  **Call shape [`glmc_perspective_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13361):**

  ```lm2
  math.linear\cglm\glmc_perspective_rh_zo(input_fovy input_aspect input_nearVal input_farVal input_dest)
  ```

  **C implementation:** [persp_rh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-25)

  Source: [persp_rh_zo.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-25) · [LMX adapter: math.lm2:13325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13325) · [persp_rh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d5907e27f721f8ca).

  <a id="reading-method-capi_d5907e27f721f8ca"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L21985)

  **Call shape [`glms_aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L21985):**

  ```lm2
  math.linear\cglm\glms_aabb_frustum(input_box input_planes)
  ```

  **Implementation in header:** [box.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-124) · [LMX adapter: math.lm2:21978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21978)

  Source: [box.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-124) · [LMX adapter: math.lm2:21978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21978) · [box.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fbox.h&lang=en#line-119) · [LMX adapter: math.lm2:21978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21978)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e9b1b178308c52be).

  <a id="reading-method-capi_e9b1b178308c52be"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_frustum`](../../docs/core_catalog/bindings/math.lm2#L9141)

  set up perspective peprojection matrix

  **Result:** result matrix

  **Call shape [`glms_frustum`](../../docs/core_catalog/bindings/math.lm2#L9141):**

  ```lm2
  math.linear\cglm\glms_frustum(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  **Implementation in header:** [cam.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-100) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9129)

  Source: [cam.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-87) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9129) · [cam.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-100) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9129)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_70ef43710c4afb94).

  <a id="reading-method-capi_70ef43710c4afb94"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_frustum_box`](../../docs/core_catalog/bindings/math.lm2#L23088)

  finds bounding box of frustum relative to given matrix e.g. view mat

  **Call shape [`glms_frustum_box`](../../docs/core_catalog/bindings/math.lm2#L23088):**

  ```lm2
  math.linear\cglm\glms_frustum_box(input_corners input_m input_box)
  ```

  **Implementation in header:** [frustum.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=en#line-120) · [LMX adapter: math.lm2:23079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23079)

  Source: [frustum.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=en#line-111) · [LMX adapter: math.lm2:23079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23079) · [frustum.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=en#line-120) · [LMX adapter: math.lm2:23079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23079)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b5e8369de12f5563).

  <a id="reading-method-capi_b5e8369de12f5563"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_frustum_center`](../../docs/core_catalog/bindings/math.lm2#L28430)

  finds center of view frustum

  **Result:** view frustum center

  **Call shape [`glms_frustum_center`](../../docs/core_catalog/bindings/math.lm2#L28430):**

  ```lm2
  math.linear\cglm\glms_frustum_center(input_corners)
  ```

  **Implementation in header:** [frustum.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=en#line-102) · [LMX adapter: math.lm2:28423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28423)

  Source: [frustum.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=en#line-94) · [LMX adapter: math.lm2:28423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28423) · [frustum.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=en#line-102) · [LMX adapter: math.lm2:28423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28423)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c13fd489f70fa7ef).

  <a id="reading-method-capi_c13fd489f70fa7ef"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L19017)

  extracts view frustum corners using clip-space coordinates

  **Call shape [`glms_frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L19017):**

  ```lm2
  math.linear\cglm\glms_frustum_corners(input_invMat input_dest)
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

  **Implementation in header:** [frustum.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=en#line-88) · [LMX adapter: math.lm2:19010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19010)

  Source: [frustum.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=en#line-63) · [LMX adapter: math.lm2:19010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19010) · [frustum.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=en#line-88) · [LMX adapter: math.lm2:19010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19010)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1a883246a5ceed9e).

  <a id="reading-method-capi_1a883246a5ceed9e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L23074)

  finds planes corners which is between near and far planes (parallel)

  **Call shape [`glms_frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L23074):**

  ```lm2
  math.linear\cglm\glms_frustum_corners_at(input_corners input_splitDist input_farDist input_planeCorners)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this will be helpful if you want to split a frustum e.g. CSM/PSSM. This will
  find planes' corners but you will need to one more plane.
  Actually you have it, it is near, far or created previously with this func ;)

  </details>

  **Implementation in header:** [frustum.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=en#line-143) · [LMX adapter: math.lm2:23064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23064)

  Source: [frustum.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=en#line-129) · [LMX adapter: math.lm2:23064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23064) · [frustum.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=en#line-143) · [LMX adapter: math.lm2:23064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23064)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c5fb8b52c6b80ec4).

  <a id="reading-method-capi_c5fb8b52c6b80ec4"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9153)

  set up perspective peprojection matrix with a left-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9153):**

  ```lm2
  math.linear\cglm\glms_frustum_lh_no(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  **Implementation in header:** [persp_lh_no.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-59) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9129)

  Source: [persp_lh_no.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-44) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9129) · [persp_lh_no.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-59) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9129)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0703fb1afd4bef5d).

  <a id="reading-method-capi_0703fb1afd4bef5d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9165)

  set up perspective peprojection matrix with a left-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9165):**

  ```lm2
  math.linear\cglm\glms_frustum_lh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  **Implementation in header:** [persp_lh_zo.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-59) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9129)

  Source: [persp_lh_zo.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-44) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9129) · [persp_lh_zo.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-59) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9129)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cb19ab6edb74ad22).

  <a id="reading-method-capi_cb19ab6edb74ad22"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L19005)

  extracts view frustum planes

  **Call shape [`glms_frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L19005):**

  ```lm2
  math.linear\cglm\glms_frustum_planes(input_m input_dest)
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

  **Implementation in header:** [frustum.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=en#line-57) · [LMX adapter: math.lm2:18998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18998)

  Source: [frustum.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=en#line-38) · [LMX adapter: math.lm2:18998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18998) · [frustum.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Ffrustum.h&lang=en#line-57) · [LMX adapter: math.lm2:18998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18998)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c7718980b9df1594).

  <a id="reading-method-capi_c7718980b9df1594"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9177)

  set up perspective peprojection matrix with a right-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9177):**

  ```lm2
  math.linear\cglm\glms_frustum_rh_no(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  **Implementation in header:** [persp_rh_no.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-59) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9129)

  Source: [persp_rh_no.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-44) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9129) · [persp_rh_no.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-59) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9129)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a3d00913285be91b).

  <a id="reading-method-capi_a3d00913285be91b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9189)

  set up perspective peprojection matrix with a right-hand coordinate system and a clip-space of [0, 1].

  **Result:** result matrix

  **Call shape [`glms_frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9189):**

  ```lm2
  math.linear\cglm\glms_frustum_rh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ)
  ```

  **Implementation in header:** [persp_rh_zo.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-59) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9129)

  Source: [persp_rh_zo.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-44) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9129) · [persp_rh_zo.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-59) · [LMX adapter: math.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9129)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9d48281b6565743f).

  <a id="reading-method-capi_9d48281b6565743f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

<a id="family-view"></a>
### Camera placement and view matrix

| Arguments | Meaning and use |
| --- | --- |
| `eye`, `center` | Camera position and target point: two three-component vectors. |
| `dir`, `up` | Viewing direction instead of a target point, and the up direction. |
| `dest` | 4 × 4 view matrix; `glms_*` returns it by value. |

- [`math.linear\look`](../../docs/core_catalog/bindings/math.lm2#L21446)

  set up view matrix

  **Call shape [`glm_look`](../../docs/core_catalog/bindings/math.lm2#L21446):**

  ```lm2
  math.linear\cglm\look(input_eye input_dir input_up input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convenient wrapper for lookat: if you only have direction not target self
  then this might be useful. Because you need to get target from direction.

  NOTE: The UP vector must not be parallel to the line of sight from
  the eye point to the reference point

  </details>

  **Implementation in header:** [cam.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-422) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21397)

  Source: [cam.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-406) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21397) · [cam.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-422) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21397)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_143b6e3b871d6874).

  <a id="reading-method-capi_143b6e3b871d6874"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\look_anyup`](../../docs/core_catalog/bindings/math.lm2#L21237)

  set up view matrix

  **Call shape [`glm_look_anyup`](../../docs/core_catalog/bindings/math.lm2#L21237):**

  ```lm2
  math.linear\cglm\look_anyup(input_eye input_dir input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convenient wrapper for look: if you only have direction and if you don't
  care what UP vector is then this might be useful to create view matrix

  </details>

  **Implementation in header:** [cam.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-442) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21194)

  Source: [cam.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-430) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21194) · [cam.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-442) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21194)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c24f6d3f84eb2e76).

  <a id="reading-method-capi_c24f6d3f84eb2e76"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\look_anyup_lh`](../../docs/core_catalog/bindings/math.lm2#L21245)

  set up view matrix with left handed coordinate system

  **Call shape [`glm_look_anyup_lh`](../../docs/core_catalog/bindings/math.lm2#L21245):**

  ```lm2
  math.linear\cglm\look_anyup_lh(input_eye input_dir input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convenient wrapper for look: if you only have direction and if you don't
  care what UP vector is then this might be useful to create view matrix

  </details>

  **Implementation in header:** [view_lh.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh.h&lang=en#line-93) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21194)

  Source: [view_lh.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh.h&lang=en#line-81) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21194) · [view_lh.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh.h&lang=en#line-93) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21194)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9f0bfdf25e20b6b9).

  <a id="reading-method-capi_9f0bfdf25e20b6b9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21253)

  set up view matrix with left handed coordinate system.

  **Call shape [`glm_look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21253):**

  ```lm2
  math.linear\cglm\look_anyup_lh_no(input_eye input_dir input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convenient wrapper for look: if you only have direction and if you don't
  care what UP vector is then this might be useful to create view matrix

  </details>

  **Implementation in header:** [view_lh_no.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_no.h&lang=en#line-70) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21194)

  Source: [view_lh_no.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_no.h&lang=en#line-58) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21194) · [view_lh_no.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_no.h&lang=en#line-70) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21194)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_09a766f66a79c2e0).

  <a id="reading-method-capi_09a766f66a79c2e0"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\look_anyup_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21261)

  set up view matrix with left handed coordinate system.

  **Call shape [`glm_look_anyup_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21261):**

  ```lm2
  math.linear\cglm\look_anyup_lh_zo(input_eye input_dir input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convenient wrapper for look: if you only have direction and if you don't
  care what UP vector is then this might be useful to create view matrix

  </details>

  **Implementation in header:** [view_lh_zo.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_zo.h&lang=en#line-70) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21194)

  Source: [view_lh_zo.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_zo.h&lang=en#line-58) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21194) · [view_lh_zo.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_zo.h&lang=en#line-70) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21194)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1db759747636a7f8).

  <a id="reading-method-capi_1db759747636a7f8"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\look_anyup_rh`](../../docs/core_catalog/bindings/math.lm2#L21269)

  set up view matrix with right handed coordinate system.

  **Call shape [`glm_look_anyup_rh`](../../docs/core_catalog/bindings/math.lm2#L21269):**

  ```lm2
  math.linear\cglm\look_anyup_rh(input_eye input_dir input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convenient wrapper for look: if you only have direction and if you don't
  care what UP vector is then this might be useful to create view matrix

  </details>

  **Implementation in header:** [view_rh.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh.h&lang=en#line-93) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21194)

  Source: [view_rh.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh.h&lang=en#line-81) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21194) · [view_rh.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh.h&lang=en#line-93) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21194)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ea568fd1da798fc4).

  <a id="reading-method-capi_ea568fd1da798fc4"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\look_anyup_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21277)

  set up view matrix with right handed coordinate system.

  **Call shape [`glm_look_anyup_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21277):**

  ```lm2
  math.linear\cglm\look_anyup_rh_no(input_eye input_dir input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convenient wrapper for look: if you only have direction and if you don't
  care what UP vector is then this might be useful to create view matrix

  </details>

  **Implementation in header:** [view_rh_no.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_no.h&lang=en#line-70) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21194)

  Source: [view_rh_no.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_no.h&lang=en#line-58) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21194) · [view_rh_no.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_no.h&lang=en#line-70) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21194)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9e578a5e77699de8).

  <a id="reading-method-capi_9e578a5e77699de8"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\look_anyup_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21285)

  set up view matrix with right handed coordinate system.

  **Call shape [`glm_look_anyup_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21285):**

  ```lm2
  math.linear\cglm\look_anyup_rh_zo(input_eye input_dir input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convenient wrapper for look: if you only have direction and if you don't
  care what UP vector is then this might be useful to create view matrix

  </details>

  **Implementation in header:** [view_rh_zo.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_zo.h&lang=en#line-70) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21194)

  Source: [view_rh_zo.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_zo.h&lang=en#line-58) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21194) · [view_rh_zo.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_zo.h&lang=en#line-70) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21194)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c68e72dab62c27f5).

  <a id="reading-method-capi_c68e72dab62c27f5"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\look_lh`](../../docs/core_catalog/bindings/math.lm2#L21455)

  set up view matrix with left handed coordinate system

  **Call shape [`glm_look_lh`](../../docs/core_catalog/bindings/math.lm2#L21455):**

  ```lm2
  math.linear\cglm\look_lh(input_eye input_dir input_up input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convenient wrapper for lookat: if you only have direction not target self
  then this might be useful. Because you need to get target from direction.

  NOTE: The UP vector must not be parallel to the line of sight from
  the eye point to the reference point

  </details>

  **Implementation in header:** [view_lh.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh.h&lang=en#line-75) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21397)

  Source: [view_lh.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh.h&lang=en#line-59) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21397) · [view_lh.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh.h&lang=en#line-75) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21397)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e5c63caa89b960aa).

  <a id="reading-method-capi_e5c63caa89b960aa"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\look_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21464)

  set up view matrix with left handed coordinate system.

  **Call shape [`glm_look_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21464):**

  ```lm2
  math.linear\cglm\look_lh_no(input_eye input_dir input_up input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convenient wrapper for lookat: if you only have direction not target self
  then this might be useful. Because you need to get target from direction.

  NOTE: The UP vector must not be parallel to the line of sight from
  the eye point to the reference point

  </details>

  **Implementation in header:** [view_lh_no.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_no.h&lang=en#line-54) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21397)

  Source: [view_lh_no.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_no.h&lang=en#line-38) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21397) · [view_lh_no.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_no.h&lang=en#line-54) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21397)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_781bfdfa89f2c657).

  <a id="reading-method-capi_781bfdfa89f2c657"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\look_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21473)

  set up view matrix with left handed coordinate system.

  **Call shape [`glm_look_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21473):**

  ```lm2
  math.linear\cglm\look_lh_zo(input_eye input_dir input_up input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convenient wrapper for lookat: if you only have direction not target self
  then this might be useful. Because you need to get target from direction.

  NOTE: The UP vector must not be parallel to the line of sight from
  the eye point to the reference point

  </details>

  **Implementation in header:** [view_lh_zo.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_zo.h&lang=en#line-54) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21397)

  Source: [view_lh_zo.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_zo.h&lang=en#line-38) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21397) · [view_lh_zo.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_zo.h&lang=en#line-54) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21397)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_802a759ec5efc149).

  <a id="reading-method-capi_802a759ec5efc149"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\look_rh`](../../docs/core_catalog/bindings/math.lm2#L21482)

  set up view matrix with right handed coordinate system.

  **Call shape [`glm_look_rh`](../../docs/core_catalog/bindings/math.lm2#L21482):**

  ```lm2
  math.linear\cglm\look_rh(input_eye input_dir input_up input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convenient wrapper for lookat: if you only have direction not target self
  then this might be useful. Because you need to get target from direction.

  NOTE: The UP vector must not be parallel to the line of sight from
  the eye point to the reference point

  </details>

  **Implementation in header:** [view_rh.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh.h&lang=en#line-75) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21397)

  Source: [view_rh.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh.h&lang=en#line-59) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21397) · [view_rh.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh.h&lang=en#line-75) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21397)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_837a7a3aec28d131).

  <a id="reading-method-capi_837a7a3aec28d131"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\look_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21491)

  set up view matrix with right handed coordinate system.

  **Call shape [`glm_look_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21491):**

  ```lm2
  math.linear\cglm\look_rh_no(input_eye input_dir input_up input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convenient wrapper for lookat: if you only have direction not target self
  then this might be useful. Because you need to get target from direction.

  NOTE: The UP vector must not be parallel to the line of sight from
  the eye point to the reference point

  </details>

  **Implementation in header:** [view_rh_no.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_no.h&lang=en#line-54) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21397)

  Source: [view_rh_no.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_no.h&lang=en#line-38) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21397) · [view_rh_no.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_no.h&lang=en#line-54) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21397)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f2408e30269957c3).

  <a id="reading-method-capi_f2408e30269957c3"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\look_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21500)

  set up view matrix with right handed coordinate system.

  **Call shape [`glm_look_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21500):**

  ```lm2
  math.linear\cglm\look_rh_zo(input_eye input_dir input_up input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convenient wrapper for lookat: if you only have direction not target self
  then this might be useful. Because you need to get target from direction.

  NOTE: The UP vector must not be parallel to the line of sight from
  the eye point to the reference point

  </details>

  **Implementation in header:** [view_rh_zo.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_zo.h&lang=en#line-54) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21397)

  Source: [view_rh_zo.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_zo.h&lang=en#line-38) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21397) · [view_rh_zo.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_zo.h&lang=en#line-54) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21397)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_653f8af12894127f).

  <a id="reading-method-capi_653f8af12894127f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\lookat`](../../docs/core_catalog/bindings/math.lm2#L21339)

  set up view matrix

  **Call shape [`glm_lookat`](../../docs/core_catalog/bindings/math.lm2#L21339):**

  ```lm2
  math.linear\cglm\lookat(input_eye input_center input_up input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: The UP vector must not be parallel to the line of sight from
  the eye point to the reference point

  </details>

  **Implementation in header:** [cam.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-398) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21290)

  Source: [cam.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-385) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21290) · [cam.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-398) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21290)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_73e353c65a8ffad8).

  <a id="reading-method-capi_73e353c65a8ffad8"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\lookat_lh`](../../docs/core_catalog/bindings/math.lm2#L21348)

  set up view matrix (LH)

  **Call shape [`glm_lookat_lh`](../../docs/core_catalog/bindings/math.lm2#L21348):**

  ```lm2
  math.linear\cglm\lookat_lh(input_eye input_center input_up input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: The UP vector must not be parallel to the line of sight from
  the eye point to the reference point

  </details>

  **Implementation in header:** [view_lh.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh.h&lang=en#line-34) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21290)

  Source: [view_lh.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh.h&lang=en#line-21) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21290) · [view_lh.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh.h&lang=en#line-34) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21290)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_588a485cda61ad51).

  <a id="reading-method-capi_588a485cda61ad51"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\lookat_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21357)

  set up view matrix with left handed coordinate system.

  **Call shape [`glm_lookat_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21357):**

  ```lm2
  math.linear\cglm\lookat_lh_no(input_eye input_center input_up input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: The UP vector must not be parallel to the line of sight from
  the eye point to the reference point

  </details>

  **Implementation in header:** [view_lh_no.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_no.h&lang=en#line-34) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21290)

  Source: [view_lh_no.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_no.h&lang=en#line-21) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21290) · [view_lh_no.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_no.h&lang=en#line-34) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21290)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7d121436b3fddbc2).

  <a id="reading-method-capi_7d121436b3fddbc2"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\lookat_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21366)

  set up view matrix with left handed coordinate system.

  **Call shape [`glm_lookat_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21366):**

  ```lm2
  math.linear\cglm\lookat_lh_zo(input_eye input_center input_up input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: The UP vector must not be parallel to the line of sight from
  the eye point to the reference point

  </details>

  **Implementation in header:** [view_lh_zo.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_zo.h&lang=en#line-34) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21290)

  Source: [view_lh_zo.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_zo.h&lang=en#line-21) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21290) · [view_lh_zo.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_lh_zo.h&lang=en#line-34) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21290)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cb4e7fa9a291053e).

  <a id="reading-method-capi_cb4e7fa9a291053e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\lookat_rh`](../../docs/core_catalog/bindings/math.lm2#L21375)

  set up view matrix with right handed coordinate system.

  **Call shape [`glm_lookat_rh`](../../docs/core_catalog/bindings/math.lm2#L21375):**

  ```lm2
  math.linear\cglm\lookat_rh(input_eye input_center input_up input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: The UP vector must not be parallel to the line of sight from
  the eye point to the reference point

  </details>

  **Implementation in header:** [view_rh.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh.h&lang=en#line-34) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21290)

  Source: [view_rh.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh.h&lang=en#line-21) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21290) · [view_rh.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh.h&lang=en#line-34) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21290)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_18d43807e6bf64ab).

  <a id="reading-method-capi_18d43807e6bf64ab"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\lookat_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21384)

  set up view matrix with right handed coordinate system.

  **Call shape [`glm_lookat_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21384):**

  ```lm2
  math.linear\cglm\lookat_rh_no(input_eye input_center input_up input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: The UP vector must not be parallel to the line of sight from
  the eye point to the reference point

  </details>

  **Implementation in header:** [view_rh_no.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_no.h&lang=en#line-34) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21290)

  Source: [view_rh_no.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_no.h&lang=en#line-21) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21290) · [view_rh_no.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_no.h&lang=en#line-34) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21290)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ba07661e487cf470).

  <a id="reading-method-capi_ba07661e487cf470"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\lookat_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21393)

  set up view matrix with right handed coordinate system.

  **Call shape [`glm_lookat_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21393):**

  ```lm2
  math.linear\cglm\lookat_rh_zo(input_eye input_center input_up input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: The UP vector must not be parallel to the line of sight from
  the eye point to the reference point

  </details>

  **Implementation in header:** [view_rh_zo.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_zo.h&lang=en#line-34) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21290)

  Source: [view_rh_zo.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_zo.h&lang=en#line-21) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21290) · [view_rh_zo.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fview_rh_zo.h&lang=en#line-34) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21290)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b204c305db6f0a0a).

  <a id="reading-method-capi_b204c305db6f0a0a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_look`](../../docs/core_catalog/bindings/math.lm2#L21405)

  **Call shape [`glmc_look`](../../docs/core_catalog/bindings/math.lm2#L21405):**

  ```lm2
  math.linear\cglm\glmc_look(input_eye input_dir input_up input_dest)
  ```

  **C implementation:** [cam.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-103)

  Source: [cam.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-80) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21397) · [cam.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-103)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6968ac60d5b0b277).

  <a id="reading-method-capi_6968ac60d5b0b277"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_look_anyup`](../../docs/core_catalog/bindings/math.lm2#L21201)

  **Call shape [`glmc_look_anyup`](../../docs/core_catalog/bindings/math.lm2#L21201):**

  ```lm2
  math.linear\cglm\glmc_look_anyup(input_eye input_dir input_dest)
  ```

  **C implementation:** [cam.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-109)

  Source: [cam.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-84) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21194) · [cam.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-109)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_600e6c49981e119b).

  <a id="reading-method-capi_600e6c49981e119b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21208)

  **Call shape [`glmc_look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21208):**

  ```lm2
  math.linear\cglm\glmc_look_anyup_lh_no(input_eye input_dir input_dest)
  ```

  **C implementation:** [view_lh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_no.c&lang=en#line-25)

  Source: [view_lh_no.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_lh_no.h&lang=en#line-26) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21194) · [view_lh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_no.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cca73733ddac50e9).

  <a id="reading-method-capi_cca73733ddac50e9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_look_anyup_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21215)

  **Call shape [`glmc_look_anyup_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21215):**

  ```lm2
  math.linear\cglm\glmc_look_anyup_lh_zo(input_eye input_dir input_dest)
  ```

  **C implementation:** [view_lh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_zo.c&lang=en#line-25)

  Source: [view_lh_zo.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_lh_zo.h&lang=en#line-26) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21194) · [view_lh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_zo.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_367446c17ecc476b).

  <a id="reading-method-capi_367446c17ecc476b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_look_anyup_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21222)

  **Call shape [`glmc_look_anyup_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21222):**

  ```lm2
  math.linear\cglm\glmc_look_anyup_rh_no(input_eye input_dir input_dest)
  ```

  **C implementation:** [view_rh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_no.c&lang=en#line-25)

  Source: [view_rh_no.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_rh_no.h&lang=en#line-26) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21194) · [view_rh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_no.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6f6bd05e51de4292).

  <a id="reading-method-capi_6f6bd05e51de4292"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_look_anyup_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21229)

  **Call shape [`glmc_look_anyup_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21229):**

  ```lm2
  math.linear\cglm\glmc_look_anyup_rh_zo(input_eye input_dir input_dest)
  ```

  **C implementation:** [view_rh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_zo.c&lang=en#line-25)

  Source: [view_rh_zo.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_rh_zo.h&lang=en#line-26) · [LMX adapter: math.lm2:21194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21194) · [view_rh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_zo.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f78ab03131db3966).

  <a id="reading-method-capi_f78ab03131db3966"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_look_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21413)

  **Call shape [`glmc_look_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21413):**

  ```lm2
  math.linear\cglm\glmc_look_lh_no(input_eye input_dir input_up input_dest)
  ```

  **C implementation:** [view_lh_no.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_no.c&lang=en#line-19)

  Source: [view_lh_no.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_lh_no.h&lang=en#line-22) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21397) · [view_lh_no.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_no.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_da0f9b97139da85c).

  <a id="reading-method-capi_da0f9b97139da85c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_look_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21421)

  **Call shape [`glmc_look_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21421):**

  ```lm2
  math.linear\cglm\glmc_look_lh_zo(input_eye input_dir input_up input_dest)
  ```

  **C implementation:** [view_lh_zo.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_zo.c&lang=en#line-19)

  Source: [view_lh_zo.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_lh_zo.h&lang=en#line-22) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21397) · [view_lh_zo.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_zo.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_72722057c5b7d249).

  <a id="reading-method-capi_72722057c5b7d249"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_look_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21429)

  **Call shape [`glmc_look_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21429):**

  ```lm2
  math.linear\cglm\glmc_look_rh_no(input_eye input_dir input_up input_dest)
  ```

  **C implementation:** [view_rh_no.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_no.c&lang=en#line-19)

  Source: [view_rh_no.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_rh_no.h&lang=en#line-22) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21397) · [view_rh_no.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_no.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bd36f3e349ed7d1d).

  <a id="reading-method-capi_bd36f3e349ed7d1d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_look_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21437)

  **Call shape [`glmc_look_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21437):**

  ```lm2
  math.linear\cglm\glmc_look_rh_zo(input_eye input_dir input_up input_dest)
  ```

  **C implementation:** [view_rh_zo.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_zo.c&lang=en#line-19)

  Source: [view_rh_zo.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_rh_zo.h&lang=en#line-22) · [LMX adapter: math.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21397) · [view_rh_zo.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_zo.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_634c47414b38d259).

  <a id="reading-method-capi_634c47414b38d259"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_lookat`](../../docs/core_catalog/bindings/math.lm2#L21298)

  **Call shape [`glmc_lookat`](../../docs/core_catalog/bindings/math.lm2#L21298):**

  ```lm2
  math.linear\cglm\glmc_lookat(input_eye input_center input_up input_dest)
  ```

  **C implementation:** [cam.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-97)

  Source: [cam.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-76) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21290) · [cam.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-97)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_44c30dcec7fa4334).

  <a id="reading-method-capi_44c30dcec7fa4334"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_lookat_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21306)

  **Call shape [`glmc_lookat_lh_no`](../../docs/core_catalog/bindings/math.lm2#L21306):**

  ```lm2
  math.linear\cglm\glmc_lookat_lh_no(input_eye input_center input_up input_dest)
  ```

  **C implementation:** [view_lh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_no.c&lang=en#line-13)

  Source: [view_lh_no.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_lh_no.h&lang=en#line-18) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21290) · [view_lh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_no.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0f49562e06c2c4fe).

  <a id="reading-method-capi_0f49562e06c2c4fe"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_lookat_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21314)

  **Call shape [`glmc_lookat_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L21314):**

  ```lm2
  math.linear\cglm\glmc_lookat_lh_zo(input_eye input_center input_up input_dest)
  ```

  **C implementation:** [view_lh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_zo.c&lang=en#line-13)

  Source: [view_lh_zo.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_lh_zo.h&lang=en#line-18) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21290) · [view_lh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_lh_zo.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5289f6191f985b67).

  <a id="reading-method-capi_5289f6191f985b67"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_lookat_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21322)

  **Call shape [`glmc_lookat_rh_no`](../../docs/core_catalog/bindings/math.lm2#L21322):**

  ```lm2
  math.linear\cglm\glmc_lookat_rh_no(input_eye input_center input_up input_dest)
  ```

  **C implementation:** [view_rh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_no.c&lang=en#line-13)

  Source: [view_rh_no.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_rh_no.h&lang=en#line-18) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21290) · [view_rh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_no.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_db91dabb6efacddc).

  <a id="reading-method-capi_db91dabb6efacddc"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_lookat_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21330)

  **Call shape [`glmc_lookat_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L21330):**

  ```lm2
  math.linear\cglm\glmc_lookat_rh_zo(input_eye input_center input_up input_dest)
  ```

  **C implementation:** [view_rh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_zo.c&lang=en#line-13)

  Source: [view_rh_zo.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fview_rh_zo.h&lang=en#line-18) · [LMX adapter: math.lm2:21290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-21290) · [view_rh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fview_rh_zo.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3dbb93641c527afc).

  <a id="reading-method-capi_3dbb93641c527afc"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_look`](../../docs/core_catalog/bindings/math.lm2#L26817)

  set up view matrix

  **Result:** result matrix

  **Call shape [`glms_look`](../../docs/core_catalog/bindings/math.lm2#L26817):**

  ```lm2
  math.linear\cglm\glms_look(input_eye input_dir input_up)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convenient wrapper for lookat: if you only have direction not target self
  then this might be useful. Because you need to get target from direction.

  NOTE: The UP vector must not be parallel to the line of sight from
  the eye point to the reference point

  </details>

  **Implementation in header:** [cam.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-387) · [LMX adapter: math.lm2:26808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26808)

  Source: [cam.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-371) · [LMX adapter: math.lm2:26808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26808) · [cam.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-387) · [LMX adapter: math.lm2:26808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26808)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_07414bc65cd43974).

  <a id="reading-method-capi_07414bc65cd43974"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_look_anyup`](../../docs/core_catalog/bindings/math.lm2#L26772)

  set up view matrix

  **Result:** result matrix

  **Call shape [`glms_look_anyup`](../../docs/core_catalog/bindings/math.lm2#L26772):**

  ```lm2
  math.linear\cglm\glms_look_anyup(input_eye input_dir)
  ```

  <a id="worked-capi_496b58c06f33d745"></a>
  **LMX example · `glms_look_anyup`**

  Collect the inputs of `glms_look_anyup` in one method description.

  ```lm2
  ReadGlmsLookAnyup:
      eye :math.linear\cglm\vec3s
      dir :math.linear\cglm\vec3s
      return: math.linear\cglm\mat4s
      run:
          return: math.linear\cglm\glms_look_anyup(eye dir)
  ```

  Calling `run` yields a `mat4s` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  convenient wrapper for look: if you only have direction and if you don't
  care what UP vector is then this might be useful to create view matrix

  </details>

  **Implementation in header:** [cam.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-411) · [LMX adapter: math.lm2:26764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26764)

  Source: [cam.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-399) · [LMX adapter: math.lm2:26764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26764) · [cam.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcam.h&lang=en#line-411) · [LMX adapter: math.lm2:26764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26764)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_496b58c06f33d745).

  <a id="reading-method-capi_496b58c06f33d745"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L26780)

  set up view matrix with a left-hand coordinate system and a clip-space of [-1, 1].

  **Result:** result matrix

  **Call shape [`glms_look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L26780):**

  ```lm2
  math.linear\cglm\glms_look_anyup_lh_no(input_eye input_dir)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convenient wrapper for look: if you only have direction and if you don't
  care what UP vector is then this might be useful to create view matrix

  </details>

  **Implementation in header:** [view_lh_no.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_no.h&lang=en#line-83) · [LMX adapter: math.lm2:26764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26764)

  Source: [view_lh_no.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_no.h&lang=en#line-69) · [LMX adapter: math.lm2:26764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26764) · [view_lh_no.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fclipspace%2Fview_lh_no.h&lang=en#line-83) · [LMX adapter: math.lm2:26764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26764)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7f81fefb2b08de83).

  <a id="reading-method-capi_7f81fefb2b08de83"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

<a id="family-ortho"></a>
### Orthographic projection

| Arguments | Meaning and use |
| --- | --- |
| `left`, `right`, `bottom`, `top`, `nearZ`, `farZ` | Projection-volume bounds and distances to the near/far planes. |
| `aspect` | Vertical field of view in radians and width-to-height ratio. |
| `box`, `padding`, `size` | `box` contains the minimum and maximum AABB corners; `padding` expands its bounds. `size` sets volume size in `_default_s` forms. |
| `dest` | Result matrix or array; `glms_*` returns the corresponding structure by value. |

- [`math.linear\ortho`](../../docs/core_catalog/bindings/math.lm2#L13220)

  set up orthographic projection matrix

  **Call shape [`glm_ortho`](../../docs/core_catalog/bindings/math.lm2#L13220):**

  ```lm2
  math.linear\cglm\ortho(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Implementation in header:** [cam.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-135) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13038)

  Source: [cam.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-122) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13038) · [cam.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-135) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13038)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b39551fd5d29e222).

  <a id="reading-method-capi_b39551fd5d29e222"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ortho_aabb`](../../docs/core_catalog/bindings/math.lm2#L20237)

  set up orthographic projection matrix using bounding box

  **Call shape [`glm_ortho_aabb`](../../docs/core_catalog/bindings/math.lm2#L20237):**

  ```lm2
  math.linear\cglm\ortho_aabb(input_box input_dest)
  ```

  <a id="worked-capi_dd6c4c6d3981d09f"></a>
  **LMX example · `glm_ortho_aabb`**

  Count calls to `ortho_aabb` while processing the next item.

  ```lm2
  if: hasItem
      math.linear\cglm\ortho_aabb(box dest)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [cam.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-160) · [LMX adapter: math.lm2:20200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20200)

  Source: [cam.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-150) · [LMX adapter: math.lm2:20200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20200) · [cam.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-160) · [LMX adapter: math.lm2:20200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20200)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dd6c4c6d3981d09f).

  <a id="reading-method-capi_dd6c4c6d3981d09f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ortho_aabb_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20245)

  set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_ortho_aabb_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20245):**

  ```lm2
  math.linear\cglm\ortho_aabb_lh_no(input_box input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_lh_no.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=en#line-83) · [LMX adapter: math.lm2:20200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20200)

  Source: [ortho_lh_no.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=en#line-71) · [LMX adapter: math.lm2:20200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20200) · [ortho_lh_no.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=en#line-83) · [LMX adapter: math.lm2:20200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20200)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a5b660e4528b0ac3).

  <a id="reading-method-capi_a5b660e4528b0ac3"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20253)

  set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20253):**

  ```lm2
  math.linear\cglm\ortho_aabb_lh_zo(input_box input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_lh_zo.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-81) · [LMX adapter: math.lm2:20200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20200)

  Source: [ortho_lh_zo.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-70) · [LMX adapter: math.lm2:20200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20200) · [ortho_lh_zo.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-81) · [LMX adapter: math.lm2:20200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20200)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4354c1ea6db8bec1).

  <a id="reading-method-capi_4354c1ea6db8bec1"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ortho_aabb_p`](../../docs/core_catalog/bindings/math.lm2#L20115)

  set up orthographic projection matrix using bounding box

  **Call shape [`glm_ortho_aabb_p`](../../docs/core_catalog/bindings/math.lm2#L20115):**

  ```lm2
  math.linear\cglm\ortho_aabb_p(input_box input_padding input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [cam.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-183) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20036)

  Source: [cam.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-172) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20036) · [cam.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-183) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20036)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_362a3f5cf47f9eaa).

  <a id="reading-method-capi_362a3f5cf47f9eaa"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20124)

  set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20124):**

  ```lm2
  math.linear\cglm\ortho_aabb_p_lh_no(input_box input_padding input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_lh_no.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=en#line-103) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20036)

  Source: [ortho_lh_no.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=en#line-90) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20036) · [ortho_lh_no.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=en#line-103) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20036)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e7abc0eb6f8d9fb2).

  <a id="reading-method-capi_e7abc0eb6f8d9fb2"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20133)

  set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20133):**

  ```lm2
  math.linear\cglm\ortho_aabb_p_lh_zo(input_box input_padding input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_lh_zo.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-100) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20036)

  Source: [ortho_lh_zo.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-88) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20036) · [ortho_lh_zo.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-100) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20036)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2289b34170d58b99).

  <a id="reading-method-capi_2289b34170d58b99"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20142)

  set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20142):**

  ```lm2
  math.linear\cglm\ortho_aabb_p_rh_no(input_box input_padding input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_rh_no.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=en#line-103) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20036)

  Source: [ortho_rh_no.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=en#line-90) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20036) · [ortho_rh_no.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=en#line-103) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20036)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d144793966157c1f).

  <a id="reading-method-capi_d144793966157c1f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20151)

  set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space with depth values from zero to one.

  **Call shape [`glm_ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20151):**

  ```lm2
  math.linear\cglm\ortho_aabb_p_rh_zo(input_box input_padding input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_rh_zo.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-102) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20036)

  Source: [ortho_rh_zo.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-89) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20036) · [ortho_rh_zo.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-102) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20036)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9de26043316ed8d1).

  <a id="reading-method-capi_9de26043316ed8d1"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ortho_aabb_pz`](../../docs/core_catalog/bindings/math.lm2#L20159)

  set up orthographic projection matrix using bounding box

  **Call shape [`glm_ortho_aabb_pz`](../../docs/core_catalog/bindings/math.lm2#L20159):**

  ```lm2
  math.linear\cglm\ortho_aabb_pz(input_box input_padding input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [cam.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-206) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20036)

  Source: [cam.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-195) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20036) · [cam.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-206) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20036)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6455a65d31d421de).

  <a id="reading-method-capi_6455a65d31d421de"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20168)

  set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20168):**

  ```lm2
  math.linear\cglm\ortho_aabb_pz_lh_no(input_box input_padding input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_lh_no.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=en#line-123) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20036)

  Source: [ortho_lh_no.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=en#line-110) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20036) · [ortho_lh_no.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=en#line-123) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20036)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0b91b78e35cc0f73).

  <a id="reading-method-capi_0b91b78e35cc0f73"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20177)

  set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20177):**

  ```lm2
  math.linear\cglm\ortho_aabb_pz_lh_zo(input_box input_padding input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_lh_zo.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-119) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20036)

  Source: [ortho_lh_zo.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-107) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20036) · [ortho_lh_zo.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-119) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20036)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_332e344bc3bd6db9).

  <a id="reading-method-capi_332e344bc3bd6db9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20186)

  set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20186):**

  ```lm2
  math.linear\cglm\ortho_aabb_pz_rh_no(input_box input_padding input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_rh_no.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=en#line-123) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20036)

  Source: [ortho_rh_no.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=en#line-110) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20036) · [ortho_rh_no.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=en#line-123) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20036)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8c0591b5b1a14e2b).

  <a id="reading-method-capi_8c0591b5b1a14e2b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20195)

  set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space with depth values from zero to one.

  **Call shape [`glm_ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20195):**

  ```lm2
  math.linear\cglm\ortho_aabb_pz_rh_zo(input_box input_padding input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_rh_zo.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-122) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20036)

  Source: [ortho_rh_zo.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-109) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20036) · [ortho_rh_zo.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-122) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20036)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c2a12d64802b6907).

  <a id="reading-method-capi_c2a12d64802b6907"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ortho_aabb_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20261)

  set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_ortho_aabb_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20261):**

  ```lm2
  math.linear\cglm\ortho_aabb_rh_no(input_box input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_rh_no.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=en#line-83) · [LMX adapter: math.lm2:20200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20200)

  Source: [ortho_rh_no.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=en#line-71) · [LMX adapter: math.lm2:20200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20200) · [ortho_rh_no.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=en#line-83) · [LMX adapter: math.lm2:20200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20200)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d6002f4ffd13a935).

  <a id="reading-method-capi_d6002f4ffd13a935"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20269)

  set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space with depth values from zero to one.

  **Call shape [`glm_ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20269):**

  ```lm2
  math.linear\cglm\ortho_aabb_rh_zo(input_box input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bounding box (AABB) must be in view space

  </details>

  **Implementation in header:** [ortho_rh_zo.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-82) · [LMX adapter: math.lm2:20200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20200)

  Source: [ortho_rh_zo.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-70) · [LMX adapter: math.lm2:20200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20200) · [ortho_rh_zo.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-82) · [LMX adapter: math.lm2:20200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20200)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dfea6b562c78cb49).

  <a id="reading-method-capi_dfea6b562c78cb49"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ortho_default`](../../docs/core_catalog/bindings/math.lm2#L13696)

  set up unit orthographic projection matrix

  **Call shape [`glm_ortho_default`](../../docs/core_catalog/bindings/math.lm2#L13696):**

  ```lm2
  math.linear\cglm\ortho_default(input_aspect input_dest)
  ```

  **Implementation in header:** [cam.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-226) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647)

  Source: [cam.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-218) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647) · [cam.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-226) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_398c3c0a19c42acb).

  <a id="reading-method-capi_398c3c0a19c42acb"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ortho_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13703)

  set up unit orthographic projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_ortho_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13703):**

  ```lm2
  math.linear\cglm\ortho_default_lh_no(input_aspect input_dest)
  ```

  **Implementation in header:** [ortho_lh_no.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=en#line-140) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647)

  Source: [ortho_lh_no.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=en#line-130) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647) · [ortho_lh_no.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=en#line-140) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e0030ee2354a3908).

  <a id="reading-method-capi_e0030ee2354a3908"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ortho_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13710)

  set up unit orthographic projection matrix with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_ortho_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13710):**

  ```lm2
  math.linear\cglm\ortho_default_lh_zo(input_aspect input_dest)
  ```

  **Implementation in header:** [ortho_lh_zo.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-135) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647)

  Source: [ortho_lh_zo.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-126) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647) · [ortho_lh_zo.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-135) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6caf355f8b303a9a).

  <a id="reading-method-capi_6caf355f8b303a9a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ortho_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13717)

  set up unit orthographic projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_ortho_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13717):**

  ```lm2
  math.linear\cglm\ortho_default_rh_no(input_aspect input_dest)
  ```

  **Implementation in header:** [ortho_rh_no.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=en#line-140) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647)

  Source: [ortho_rh_no.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=en#line-130) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647) · [ortho_rh_no.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=en#line-140) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bb38259a4baf81b2).

  <a id="reading-method-capi_bb38259a4baf81b2"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ortho_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13724)

  set up unit orthographic projection matrix with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_ortho_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13724):**

  ```lm2
  math.linear\cglm\ortho_default_rh_zo(input_aspect input_dest)
  ```

  **Implementation in header:** [ortho_rh_zo.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-138) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647)

  Source: [ortho_rh_zo.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-129) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647) · [ortho_rh_zo.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-138) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_18157cec2885afea).

  <a id="reading-method-capi_18157cec2885afea"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ortho_default_s`](../../docs/core_catalog/bindings/math.lm2#L13530)

  set up orthographic projection matrix with given CUBE size

  **Call shape [`glm_ortho_default_s`](../../docs/core_catalog/bindings/math.lm2#L13530):**

  ```lm2
  math.linear\cglm\ortho_default_s(input_aspect input_size input_dest)
  ```

  **Implementation in header:** [cam.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-247) · [LMX adapter: math.lm2:13487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13487)

  Source: [cam.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-238) · [LMX adapter: math.lm2:13487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13487) · [cam.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-247) · [LMX adapter: math.lm2:13487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13487)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fcf1c674d7643860).

  <a id="reading-method-capi_fcf1c674d7643860"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ortho_default_s_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13539)

  set up orthographic projection matrix with given CUBE size with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_ortho_default_s_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13539):**

  ```lm2
  math.linear\cglm\ortho_default_s_lh_no(input_aspect input_size input_dest)
  ```

  **Implementation in header:** [ortho_lh_no.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=en#line-162) · [LMX adapter: math.lm2:13487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13487)

  Source: [ortho_lh_no.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=en#line-151) · [LMX adapter: math.lm2:13487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13487) · [ortho_lh_no.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=en#line-162) · [LMX adapter: math.lm2:13487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13487)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ee0b53723ba8be75).

  <a id="reading-method-capi_ee0b53723ba8be75"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13548)

  set up orthographic projection matrix with given CUBE size with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13548):**

  ```lm2
  math.linear\cglm\ortho_default_s_lh_zo(input_aspect input_size input_dest)
  ```

  **Implementation in header:** [ortho_lh_zo.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-156) · [LMX adapter: math.lm2:13487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13487)

  Source: [ortho_lh_zo.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-146) · [LMX adapter: math.lm2:13487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13487) · [ortho_lh_zo.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-156) · [LMX adapter: math.lm2:13487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13487)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e36aa5ac0949e0f0).

  <a id="reading-method-capi_e36aa5ac0949e0f0"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ortho_default_s_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13557)

  set up orthographic projection matrix with given CUBE size with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_ortho_default_s_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13557):**

  ```lm2
  math.linear\cglm\ortho_default_s_rh_no(input_aspect input_size input_dest)
  ```

  **Implementation in header:** [ortho_rh_no.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=en#line-162) · [LMX adapter: math.lm2:13487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13487)

  Source: [ortho_rh_no.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=en#line-151) · [LMX adapter: math.lm2:13487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13487) · [ortho_rh_no.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=en#line-162) · [LMX adapter: math.lm2:13487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13487)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3942e680a2a82936).

  <a id="reading-method-capi_3942e680a2a82936"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13566)

  set up orthographic projection matrix with given CUBE size with a right-hand coordinate system and a clip-space with depth values from zero to one.

  **Call shape [`glm_ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13566):**

  ```lm2
  math.linear\cglm\ortho_default_s_rh_zo(input_aspect input_size input_dest)
  ```

  **Implementation in header:** [ortho_rh_zo.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-160) · [LMX adapter: math.lm2:13487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13487)

  Source: [ortho_rh_zo.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-149) · [LMX adapter: math.lm2:13487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13487) · [ortho_rh_zo.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-160) · [LMX adapter: math.lm2:13487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13487)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7865244db599d184).

  <a id="reading-method-capi_7865244db599d184"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ortho_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13232)

  set up orthographic projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_ortho_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13232):**

  ```lm2
  math.linear\cglm\ortho_lh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Implementation in header:** [ortho_lh_no.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=en#line-50) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13038)

  Source: [ortho_lh_no.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=en#line-35) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13038) · [ortho_lh_no.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_no.h&lang=en#line-50) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13038)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d1e64bdacfd85349).

  <a id="reading-method-capi_d1e64bdacfd85349"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ortho_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13244)

  set up orthographic projection matrix with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_ortho_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13244):**

  ```lm2
  math.linear\cglm\ortho_lh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Implementation in header:** [ortho_lh_zo.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-49) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13038)

  Source: [ortho_lh_zo.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-35) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13038) · [ortho_lh_zo.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-49) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13038)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d20aa1234c0e7c36).

  <a id="reading-method-capi_d20aa1234c0e7c36"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ortho_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13256)

  set up orthographic projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_ortho_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13256):**

  ```lm2
  math.linear\cglm\ortho_rh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Implementation in header:** [ortho_rh_no.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=en#line-50) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13038)

  Source: [ortho_rh_no.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=en#line-35) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13038) · [ortho_rh_no.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_no.h&lang=en#line-50) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13038)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_63e8c639f9c78759).

  <a id="reading-method-capi_63e8c639f9c78759"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\ortho_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13268)

  set up orthographic projection matrix with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_ortho_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13268):**

  ```lm2
  math.linear\cglm\ortho_rh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **Implementation in header:** [ortho_rh_zo.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-49) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13038)

  Source: [ortho_rh_zo.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-35) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13038) · [ortho_rh_zo.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-49) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13038)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1c1d03ef3b0252b2).

  <a id="reading-method-capi_1c1d03ef3b0252b2"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ortho`](../../docs/core_catalog/bindings/math.lm2#L13164)

  **Call shape [`glmc_ortho`](../../docs/core_catalog/bindings/math.lm2#L13164):**

  ```lm2
  math.linear\cglm\glmc_ortho(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **C implementation:** [cam.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-22)

  Source: [cam.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-25) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13038) · [cam.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-22)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5661efce0a541f12).

  <a id="reading-method-capi_5661efce0a541f12"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ortho_aabb`](../../docs/core_catalog/bindings/math.lm2#L20206)

  **Call shape [`glmc_ortho_aabb`](../../docs/core_catalog/bindings/math.lm2#L20206):**

  ```lm2
  math.linear\cglm\glmc_ortho_aabb(input_box input_dest)
  ```

  **C implementation:** [cam.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-31)

  Source: [cam.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-32) · [LMX adapter: math.lm2:20200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20200) · [cam.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_99fa5debef67fb7d).

  <a id="reading-method-capi_99fa5debef67fb7d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ortho_aabb_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20212)

  **Call shape [`glmc_ortho_aabb_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20212):**

  ```lm2
  math.linear\cglm\glmc_ortho_aabb_lh_no(input_box input_dest)
  ```

  **C implementation:** [ortho_lh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=en#line-25)

  Source: [ortho_lh_no.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_no.h&lang=en#line-25) · [LMX adapter: math.lm2:20200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20200) · [ortho_lh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_10e0b028afc7c95f).

  <a id="reading-method-capi_10e0b028afc7c95f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20218)

  **Call shape [`glmc_ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20218):**

  ```lm2
  math.linear\cglm\glmc_ortho_aabb_lh_zo(input_box input_dest)
  ```

  **C implementation:** [ortho_lh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=en#line-25)

  Source: [ortho_lh_zo.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-25) · [LMX adapter: math.lm2:20200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20200) · [ortho_lh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0de83c181141776d).

  <a id="reading-method-capi_0de83c181141776d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ortho_aabb_p`](../../docs/core_catalog/bindings/math.lm2#L20044)

  **Call shape [`glmc_ortho_aabb_p`](../../docs/core_catalog/bindings/math.lm2#L20044):**

  ```lm2
  math.linear\cglm\glmc_ortho_aabb_p(input_box input_padding input_dest)
  ```

  **C implementation:** [cam.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-37)

  Source: [cam.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-36) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20036) · [cam.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0a4031173da9ebb4).

  <a id="reading-method-capi_0a4031173da9ebb4"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20051)

  **Call shape [`glmc_ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20051):**

  ```lm2
  math.linear\cglm\glmc_ortho_aabb_p_lh_no(input_box input_padding input_dest)
  ```

  **C implementation:** [ortho_lh_no.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=en#line-31)

  Source: [ortho_lh_no.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_no.h&lang=en#line-29) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20036) · [ortho_lh_no.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_46f7dd0b8921425b).

  <a id="reading-method-capi_46f7dd0b8921425b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20058)

  **Call shape [`glmc_ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20058):**

  ```lm2
  math.linear\cglm\glmc_ortho_aabb_p_lh_zo(input_box input_padding input_dest)
  ```

  **C implementation:** [ortho_lh_zo.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=en#line-31)

  Source: [ortho_lh_zo.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-29) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20036) · [ortho_lh_zo.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_76eca5cd1f2fc542).

  <a id="reading-method-capi_76eca5cd1f2fc542"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20065)

  **Call shape [`glmc_ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20065):**

  ```lm2
  math.linear\cglm\glmc_ortho_aabb_p_rh_no(input_box input_padding input_dest)
  ```

  **C implementation:** [ortho_rh_no.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=en#line-31)

  Source: [ortho_rh_no.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_no.h&lang=en#line-29) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20036) · [ortho_rh_no.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_848377dbb7783d7d).

  <a id="reading-method-capi_848377dbb7783d7d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20072)

  **Call shape [`glmc_ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20072):**

  ```lm2
  math.linear\cglm\glmc_ortho_aabb_p_rh_zo(input_box input_padding input_dest)
  ```

  **C implementation:** [ortho_rh_zo.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=en#line-31)

  Source: [ortho_rh_zo.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-29) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20036) · [ortho_rh_zo.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e5d1c41b4bc51b16).

  <a id="reading-method-capi_e5d1c41b4bc51b16"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ortho_aabb_pz`](../../docs/core_catalog/bindings/math.lm2#L20079)

  **Call shape [`glmc_ortho_aabb_pz`](../../docs/core_catalog/bindings/math.lm2#L20079):**

  ```lm2
  math.linear\cglm\glmc_ortho_aabb_pz(input_box input_padding input_dest)
  ```

  **C implementation:** [cam.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-43)

  Source: [cam.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-40) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20036) · [cam.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e9895cedc6e4a39b).

  <a id="reading-method-capi_e9895cedc6e4a39b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20086)

  **Call shape [`glmc_ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/math.lm2#L20086):**

  ```lm2
  math.linear\cglm\glmc_ortho_aabb_pz_lh_no(input_box input_padding input_dest)
  ```

  **C implementation:** [ortho_lh_no.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=en#line-37)

  Source: [ortho_lh_no.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_no.h&lang=en#line-33) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20036) · [ortho_lh_no.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8859388d32f78d58).

  <a id="reading-method-capi_8859388d32f78d58"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20093)

  **Call shape [`glmc_ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L20093):**

  ```lm2
  math.linear\cglm\glmc_ortho_aabb_pz_lh_zo(input_box input_padding input_dest)
  ```

  **C implementation:** [ortho_lh_zo.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=en#line-37)

  Source: [ortho_lh_zo.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-33) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20036) · [ortho_lh_zo.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d871ae2ba476223c).

  <a id="reading-method-capi_d871ae2ba476223c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20100)

  **Call shape [`glmc_ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20100):**

  ```lm2
  math.linear\cglm\glmc_ortho_aabb_pz_rh_no(input_box input_padding input_dest)
  ```

  **C implementation:** [ortho_rh_no.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=en#line-37)

  Source: [ortho_rh_no.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_no.h&lang=en#line-33) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20036) · [ortho_rh_no.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6fb27d5fd368371a).

  <a id="reading-method-capi_6fb27d5fd368371a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20107)

  **Call shape [`glmc_ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20107):**

  ```lm2
  math.linear\cglm\glmc_ortho_aabb_pz_rh_zo(input_box input_padding input_dest)
  ```

  **C implementation:** [ortho_rh_zo.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=en#line-37)

  Source: [ortho_rh_zo.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-33) · [LMX adapter: math.lm2:20036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20036) · [ortho_rh_zo.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d6effd72bdbdc149).

  <a id="reading-method-capi_d6effd72bdbdc149"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ortho_aabb_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20224)

  **Call shape [`glmc_ortho_aabb_rh_no`](../../docs/core_catalog/bindings/math.lm2#L20224):**

  ```lm2
  math.linear\cglm\glmc_ortho_aabb_rh_no(input_box input_dest)
  ```

  **C implementation:** [ortho_rh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=en#line-25)

  Source: [ortho_rh_no.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_no.h&lang=en#line-25) · [LMX adapter: math.lm2:20200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20200) · [ortho_rh_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0aa1247ddbac458f).

  <a id="reading-method-capi_0aa1247ddbac458f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20230)

  **Call shape [`glmc_ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L20230):**

  ```lm2
  math.linear\cglm\glmc_ortho_aabb_rh_zo(input_box input_dest)
  ```

  **C implementation:** [ortho_rh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=en#line-25)

  Source: [ortho_rh_zo.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-25) · [LMX adapter: math.lm2:20200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20200) · [ortho_rh_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_155349e974cc0eb6).

  <a id="reading-method-capi_155349e974cc0eb6"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ortho_default`](../../docs/core_catalog/bindings/math.lm2#L13653)

  **Call shape [`glmc_ortho_default`](../../docs/core_catalog/bindings/math.lm2#L13653):**

  ```lm2
  math.linear\cglm\glmc_ortho_default(input_aspect input_dest)
  ```

  **C implementation:** [cam.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-49)

  Source: [cam.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-44) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647) · [cam.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a0e21b9a85d921a6).

  <a id="reading-method-capi_a0e21b9a85d921a6"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ortho_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13659)

  **Call shape [`glmc_ortho_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13659):**

  ```lm2
  math.linear\cglm\glmc_ortho_default_lh_no(input_aspect input_dest)
  ```

  **C implementation:** [ortho_lh_no.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=en#line-43)

  Source: [ortho_lh_no.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_no.h&lang=en#line-37) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647) · [ortho_lh_no.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fba5ab4663cc4efb).

  <a id="reading-method-capi_fba5ab4663cc4efb"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ortho_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13665)

  **Call shape [`glmc_ortho_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13665):**

  ```lm2
  math.linear\cglm\glmc_ortho_default_lh_zo(input_aspect input_dest)
  ```

  **C implementation:** [ortho_lh_zo.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=en#line-43)

  Source: [ortho_lh_zo.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-37) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647) · [ortho_lh_zo.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d031319db660fdfe).

  <a id="reading-method-capi_d031319db660fdfe"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ortho_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13671)

  **Call shape [`glmc_ortho_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13671):**

  ```lm2
  math.linear\cglm\glmc_ortho_default_rh_no(input_aspect input_dest)
  ```

  **C implementation:** [ortho_rh_no.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=en#line-43)

  Source: [ortho_rh_no.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_no.h&lang=en#line-37) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647) · [ortho_rh_no.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6a1a1ca4d0b3fef3).

  <a id="reading-method-capi_6a1a1ca4d0b3fef3"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ortho_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13677)

  **Call shape [`glmc_ortho_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13677):**

  ```lm2
  math.linear\cglm\glmc_ortho_default_rh_zo(input_aspect input_dest)
  ```

  **C implementation:** [ortho_rh_zo.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=en#line-43)

  Source: [ortho_rh_zo.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-37) · [LMX adapter: math.lm2:13647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13647) · [ortho_rh_zo.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_58b9c77814fbbfd9).

  <a id="reading-method-capi_58b9c77814fbbfd9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ortho_default_s`](../../docs/core_catalog/bindings/math.lm2#L13494)

  **Call shape [`glmc_ortho_default_s`](../../docs/core_catalog/bindings/math.lm2#L13494):**

  ```lm2
  math.linear\cglm\glmc_ortho_default_s(input_aspect input_size input_dest)
  ```

  **C implementation:** [cam.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-55)

  Source: [cam.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-48) · [LMX adapter: math.lm2:13487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13487) · [cam.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-55)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5a3fc657ece46677).

  <a id="reading-method-capi_5a3fc657ece46677"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ortho_default_s_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13501)

  **Call shape [`glmc_ortho_default_s_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13501):**

  ```lm2
  math.linear\cglm\glmc_ortho_default_s_lh_no(input_aspect input_size input_dest)
  ```

  **C implementation:** [ortho_lh_no.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=en#line-49)

  Source: [ortho_lh_no.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_no.h&lang=en#line-41) · [LMX adapter: math.lm2:13487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13487) · [ortho_lh_no.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7ff6e62a7d268c0b).

  <a id="reading-method-capi_7ff6e62a7d268c0b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13508)

  **Call shape [`glmc_ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13508):**

  ```lm2
  math.linear\cglm\glmc_ortho_default_s_lh_zo(input_aspect input_size input_dest)
  ```

  **C implementation:** [ortho_lh_zo.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=en#line-49)

  Source: [ortho_lh_zo.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-41) · [LMX adapter: math.lm2:13487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13487) · [ortho_lh_zo.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c45bc05c0b5f5ee8).

  <a id="reading-method-capi_c45bc05c0b5f5ee8"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ortho_default_s_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13515)

  **Call shape [`glmc_ortho_default_s_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13515):**

  ```lm2
  math.linear\cglm\glmc_ortho_default_s_rh_no(input_aspect input_size input_dest)
  ```

  **C implementation:** [ortho_rh_no.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=en#line-49)

  Source: [ortho_rh_no.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_no.h&lang=en#line-41) · [LMX adapter: math.lm2:13487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13487) · [ortho_rh_no.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0b02f84a54d9389a).

  <a id="reading-method-capi_0b02f84a54d9389a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13522)

  **Call shape [`glmc_ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13522):**

  ```lm2
  math.linear\cglm\glmc_ortho_default_s_rh_zo(input_aspect input_size input_dest)
  ```

  **C implementation:** [ortho_rh_zo.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=en#line-49)

  Source: [ortho_rh_zo.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-41) · [LMX adapter: math.lm2:13487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13487) · [ortho_rh_zo.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c1eec311aef6ee01).

  <a id="reading-method-capi_c1eec311aef6ee01"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ortho_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13175)

  **Call shape [`glmc_ortho_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13175):**

  ```lm2
  math.linear\cglm\glmc_ortho_lh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **C implementation:** [ortho_lh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=en#line-13)

  Source: [ortho_lh_no.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_no.h&lang=en#line-18) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13038) · [ortho_lh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_no.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5cadf38f3ab236f2).

  <a id="reading-method-capi_5cadf38f3ab236f2"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ortho_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13186)

  **Call shape [`glmc_ortho_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13186):**

  ```lm2
  math.linear\cglm\glmc_ortho_lh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **C implementation:** [ortho_lh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=en#line-13)

  Source: [ortho_lh_zo.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_lh_zo.h&lang=en#line-18) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13038) · [ortho_lh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_lh_zo.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f829ca7f5194739d).

  <a id="reading-method-capi_f829ca7f5194739d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ortho_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13197)

  **Call shape [`glmc_ortho_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13197):**

  ```lm2
  math.linear\cglm\glmc_ortho_rh_no(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **C implementation:** [ortho_rh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=en#line-13)

  Source: [ortho_rh_no.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_no.h&lang=en#line-18) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13038) · [ortho_rh_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_no.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4fc2c14391ee74ba).

  <a id="reading-method-capi_4fc2c14391ee74ba"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_ortho_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13208)

  **Call shape [`glmc_ortho_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13208):**

  ```lm2
  math.linear\cglm\glmc_ortho_rh_zo(input_left input_right input_bottom input_top input_nearZ input_farZ input_dest)
  ```

  **C implementation:** [ortho_rh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=en#line-13)

  Source: [ortho_rh_zo.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fortho_rh_zo.h&lang=en#line-18) · [LMX adapter: math.lm2:13038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13038) · [ortho_rh_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fortho_rh_zo.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9bf4fd96372c3436).

  <a id="reading-method-capi_9bf4fd96372c3436"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

<a id="family-decompose"></a>
### Parameters of an existing transform

| Arguments | Meaning and use |
| --- | --- |
| `proj` | Existing 4 × 4 projection matrix whose parameters are extracted. |
| `nearZ`, `farZ`, `top`, `bottom`, `left`, `right`, `dest` | Output locations for plane distances or the decomposed parameter array. |
| `fovy` | Vertical field of view in radians when computing plane sizes. |

- [`math.linear\persp_aspect`](../../docs/core_catalog/bindings/math.lm2#L12449)

  returns aspect ratio of perspective projection

  **Call shape [`glm_persp_aspect`](../../docs/core_catalog/bindings/math.lm2#L12449):**

  ```lm2
  math.linear\cglm\persp_aspect(input_proj)
  ```

  **Implementation in header:** [persp.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp.h&lang=en#line-44) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12393)

  Source: [persp.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp.h&lang=en#line-37) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12393) · [persp.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp.h&lang=en#line-44) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12393)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0369d40ebb0d315e).

  <a id="reading-method-capi_0369d40ebb0d315e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_aspect_lh_no`](../../docs/core_catalog/bindings/math.lm2#L12455)

  returns aspect ratio of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_persp_aspect_lh_no`](../../docs/core_catalog/bindings/math.lm2#L12455):**

  ```lm2
  math.linear\cglm\persp_aspect_lh_no(input_proj)
  ```

  **Implementation in header:** [persp_lh_no.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-438) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12393)

  Source: [persp_lh_no.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-430) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12393) · [persp_lh_no.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-438) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12393)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_485817b3aa1cd6b7).

  <a id="reading-method-capi_485817b3aa1cd6b7"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_aspect_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L12461)

  returns aspect ratio of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_persp_aspect_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L12461):**

  ```lm2
  math.linear\cglm\persp_aspect_lh_zo(input_proj)
  ```

  **Implementation in header:** [persp_lh_zo.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-431) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12393)

  Source: [persp_lh_zo.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-423) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12393) · [persp_lh_zo.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-431) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12393)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_210cfbe50f1085d0).

  <a id="reading-method-capi_210cfbe50f1085d0"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_aspect_rh_no`](../../docs/core_catalog/bindings/math.lm2#L12467)

  returns aspect ratio of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_persp_aspect_rh_no`](../../docs/core_catalog/bindings/math.lm2#L12467):**

  ```lm2
  math.linear\cglm\persp_aspect_rh_no(input_proj)
  ```

  **Implementation in header:** [persp_rh_no.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-438) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12393)

  Source: [persp_rh_no.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-430) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12393) · [persp_rh_no.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-438) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12393)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4f48a03e3a691572).

  <a id="reading-method-capi_4f48a03e3a691572"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_aspect_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L12473)

  returns aspect ratio of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_persp_aspect_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L12473):**

  ```lm2
  math.linear\cglm\persp_aspect_rh_zo(input_proj)
  ```

  **Implementation in header:** [persp_rh_zo.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-433) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12393)

  Source: [persp_rh_zo.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-425) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12393) · [persp_rh_zo.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-433) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12393)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_85224c115c413598).

  <a id="reading-method-capi_85224c115c413598"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_decomp`](../../docs/core_catalog/bindings/math.lm2#L17387)

  decomposes frustum values of perspective projection.

  **Call shape [`glm_persp_decomp`](../../docs/core_catalog/bindings/math.lm2#L17387):**

  ```lm2
  math.linear\cglm\persp_decomp(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Implementation in header:** [cam.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-463) · [LMX adapter: math.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17320)

  Source: [cam.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-450) · [LMX adapter: math.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17320) · [cam.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-463) · [LMX adapter: math.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17320)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_375428a1a55411f3).

  <a id="reading-method-capi_375428a1a55411f3"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_decomp_far`](../../docs/core_catalog/bindings/math.lm2#L16966)

  decomposes far value of perspective projection.

  **Call shape [`glm_persp_decomp_far`](../../docs/core_catalog/bindings/math.lm2#L16966):**

  ```lm2
  math.linear\cglm\persp_decomp_far(input_proj input_farZ)
  ```

  **Implementation in header:** [cam.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-577) · [LMX adapter: math.lm2:16929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16929)

  Source: [cam.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-569) · [LMX adapter: math.lm2:16929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16929) · [cam.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-577) · [LMX adapter: math.lm2:16929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16929)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fd28a26fb552c99c).

  <a id="reading-method-capi_fd28a26fb552c99c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L16973)

  decomposes far value of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L16973):**

  ```lm2
  math.linear\cglm\persp_decomp_far_lh_no(input_proj input_farZ)
  ```

  **Implementation in header:** [persp_lh_no.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-372) · [LMX adapter: math.lm2:16929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16929)

  Source: [persp_lh_no.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-362) · [LMX adapter: math.lm2:16929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16929) · [persp_lh_no.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-372) · [LMX adapter: math.lm2:16929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16929)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_809bb97a291834de).

  <a id="reading-method-capi_809bb97a291834de"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L16981)

  decomposes far value of perspective projection with angle values with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L16981):**

  ```lm2
  math.linear\cglm\persp_decomp_far_lh_zo(input_proj input_farZ)
  ```

  **Implementation in header:** [persp_lh_zo.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-365) · [LMX adapter: math.lm2:16929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16929)

  Source: [persp_lh_zo.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-355) · [LMX adapter: math.lm2:16929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16929) · [persp_lh_zo.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-365) · [LMX adapter: math.lm2:16929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16929)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2ced23dc5159e2ec).

  <a id="reading-method-capi_2ced23dc5159e2ec"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L16988)

  decomposes far value of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L16988):**

  ```lm2
  math.linear\cglm\persp_decomp_far_rh_no(input_proj input_farZ)
  ```

  **Implementation in header:** [persp_rh_no.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-372) · [LMX adapter: math.lm2:16929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16929)

  Source: [persp_rh_no.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-362) · [LMX adapter: math.lm2:16929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16929) · [persp_rh_no.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-372) · [LMX adapter: math.lm2:16929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16929)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_742becf391f2261a).

  <a id="reading-method-capi_742becf391f2261a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L16996)

  decomposes far value of perspective projection with angle values with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L16996):**

  ```lm2
  math.linear\cglm\persp_decomp_far_rh_zo(input_proj input_farZ)
  ```

  **Implementation in header:** [persp_rh_zo.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-367) · [LMX adapter: math.lm2:16929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16929)

  Source: [persp_rh_zo.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-357) · [LMX adapter: math.lm2:16929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16929) · [persp_rh_zo.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-367) · [LMX adapter: math.lm2:16929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16929)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5b582a6b3686268c).

  <a id="reading-method-capi_5b582a6b3686268c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_decomp_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17400)

  decomposes frustum values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_persp_decomp_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17400):**

  ```lm2
  math.linear\cglm\persp_decomp_lh_no(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Implementation in header:** [persp_lh_no.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-242) · [LMX adapter: math.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17320)

  Source: [persp_lh_no.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-227) · [LMX adapter: math.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17320) · [persp_lh_no.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-242) · [LMX adapter: math.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17320)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ac9cd5869eb054e3).

  <a id="reading-method-capi_ac9cd5869eb054e3"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_decomp_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17413)

  decomposes frustum values of perspective projection with angle values with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_persp_decomp_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17413):**

  ```lm2
  math.linear\cglm\persp_decomp_lh_zo(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Implementation in header:** [persp_lh_zo.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-239) · [LMX adapter: math.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17320)

  Source: [persp_lh_zo.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-224) · [LMX adapter: math.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17320) · [persp_lh_zo.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-239) · [LMX adapter: math.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17320)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9f44a5b57f8ee4c8).

  <a id="reading-method-capi_9f44a5b57f8ee4c8"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_decomp_near`](../../docs/core_catalog/bindings/math.lm2#L17037)

  decomposes near value of perspective projection.

  **Call shape [`glm_persp_decomp_near`](../../docs/core_catalog/bindings/math.lm2#L17037):**

  ```lm2
  math.linear\cglm\persp_decomp_near(input_proj input_nearZ)
  ```

  **Implementation in header:** [cam.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-597) · [LMX adapter: math.lm2:17000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17000)

  Source: [cam.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-589) · [LMX adapter: math.lm2:17000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17000) · [cam.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-597) · [LMX adapter: math.lm2:17000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17000)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8920397baa7eca7d).

  <a id="reading-method-capi_8920397baa7eca7d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17044)

  decomposes near value of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17044):**

  ```lm2
  math.linear\cglm\persp_decomp_near_lh_no(input_proj input_nearZ)
  ```

  **Implementation in header:** [persp_lh_no.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-386) · [LMX adapter: math.lm2:17000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17000)

  Source: [persp_lh_no.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-376) · [LMX adapter: math.lm2:17000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17000) · [persp_lh_no.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-386) · [LMX adapter: math.lm2:17000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17000)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_76989286f05c7ca7).

  <a id="reading-method-capi_76989286f05c7ca7"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17052)

  decomposes near value of perspective projection with angle values with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17052):**

  ```lm2
  math.linear\cglm\persp_decomp_near_lh_zo(input_proj input_nearZ)
  ```

  **Implementation in header:** [persp_lh_zo.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-379) · [LMX adapter: math.lm2:17000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17000)

  Source: [persp_lh_zo.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-369) · [LMX adapter: math.lm2:17000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17000) · [persp_lh_zo.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-379) · [LMX adapter: math.lm2:17000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17000)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_922e119386ef4fad).

  <a id="reading-method-capi_922e119386ef4fad"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17059)

  decomposes near value of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17059):**

  ```lm2
  math.linear\cglm\persp_decomp_near_rh_no(input_proj input_nearZ)
  ```

  **Implementation in header:** [persp_rh_no.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-386) · [LMX adapter: math.lm2:17000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17000)

  Source: [persp_rh_no.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-376) · [LMX adapter: math.lm2:17000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17000) · [persp_rh_no.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-386) · [LMX adapter: math.lm2:17000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17000)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bf8030afa76202cf).

  <a id="reading-method-capi_bf8030afa76202cf"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17067)

  decomposes near value of perspective projection with angle values with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17067):**

  ```lm2
  math.linear\cglm\persp_decomp_near_rh_zo(input_proj input_nearZ)
  ```

  **Implementation in header:** [persp_rh_zo.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-381) · [LMX adapter: math.lm2:17000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17000)

  Source: [persp_rh_zo.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-371) · [LMX adapter: math.lm2:17000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17000) · [persp_rh_zo.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-381) · [LMX adapter: math.lm2:17000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17000)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5187fb000d2bb2c4).

  <a id="reading-method-capi_5187fb000d2bb2c4"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_decomp_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17426)

  decomposes frustum values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_persp_decomp_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17426):**

  ```lm2
  math.linear\cglm\persp_decomp_rh_no(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Implementation in header:** [persp_rh_no.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-242) · [LMX adapter: math.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17320)

  Source: [persp_rh_no.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-227) · [LMX adapter: math.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17320) · [persp_rh_no.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-242) · [LMX adapter: math.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17320)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7ee70d3c6c1ac3e9).

  <a id="reading-method-capi_7ee70d3c6c1ac3e9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_decomp_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17439)

  decomposes frustum values of perspective projection with angle values with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_persp_decomp_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17439):**

  ```lm2
  math.linear\cglm\persp_decomp_rh_zo(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **Implementation in header:** [persp_rh_zo.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-239) · [LMX adapter: math.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17320)

  Source: [persp_rh_zo.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-224) · [LMX adapter: math.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17320) · [persp_rh_zo.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-239) · [LMX adapter: math.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17320)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_62951facf50a1a72).

  <a id="reading-method-capi_62951facf50a1a72"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_decomp_x`](../../docs/core_catalog/bindings/math.lm2#L17115)

  decomposes left and right values of perspective projection. x stands for x axis (left / right axis)

  **Call shape [`glm_persp_decomp_x`](../../docs/core_catalog/bindings/math.lm2#L17115):**

  ```lm2
  math.linear\cglm\persp_decomp_x(input_proj input_left input_right)
  ```

  **Implementation in header:** [cam.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-509) · [LMX adapter: math.lm2:17072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17072)

  Source: [cam.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-499) · [LMX adapter: math.lm2:17072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17072) · [cam.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-509) · [LMX adapter: math.lm2:17072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17072)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f59c698f52d76d37).

  <a id="reading-method-capi_f59c698f52d76d37"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17124)

  decomposes left and right values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. x stands for x axis (left / right axis)

  **Call shape [`glm_persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17124):**

  ```lm2
  math.linear\cglm\persp_decomp_x_lh_no(input_proj input_left input_right)
  ```

  **Implementation in header:** [persp_lh_no.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-298) · [LMX adapter: math.lm2:17072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17072)

  Source: [persp_lh_no.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-286) · [LMX adapter: math.lm2:17072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17072) · [persp_lh_no.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-298) · [LMX adapter: math.lm2:17072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17072)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d74dff2aca5b2223).

  <a id="reading-method-capi_d74dff2aca5b2223"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17132)

  decomposes left and right values of perspective projection (ZO). x stands for x axis (left / right axis)

  **Call shape [`glm_persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17132):**

  ```lm2
  math.linear\cglm\persp_decomp_x_lh_zo(input_proj input_left input_right)
  ```

  **Implementation in header:** [persp_lh_zo.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-293) · [LMX adapter: math.lm2:17072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17072)

  Source: [persp_lh_zo.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-283) · [LMX adapter: math.lm2:17072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17072) · [persp_lh_zo.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-293) · [LMX adapter: math.lm2:17072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17072)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8f9728b1acac1658).

  <a id="reading-method-capi_8f9728b1acac1658"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17141)

  decomposes left and right values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. x stands for x axis (left / right axis)

  **Call shape [`glm_persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17141):**

  ```lm2
  math.linear\cglm\persp_decomp_x_rh_no(input_proj input_left input_right)
  ```

  **Implementation in header:** [persp_rh_no.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-298) · [LMX adapter: math.lm2:17072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17072)

  Source: [persp_rh_no.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-286) · [LMX adapter: math.lm2:17072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17072) · [persp_rh_no.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-298) · [LMX adapter: math.lm2:17072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17072)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b69424bfd742bcdb).

  <a id="reading-method-capi_b69424bfd742bcdb"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17149)

  decomposes left and right values of perspective projection (ZO). x stands for x axis (left / right axis)

  **Call shape [`glm_persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17149):**

  ```lm2
  math.linear\cglm\persp_decomp_x_rh_zo(input_proj input_left input_right)
  ```

  **Implementation in header:** [persp_rh_zo.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-293) · [LMX adapter: math.lm2:17072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17072)

  Source: [persp_rh_zo.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-283) · [LMX adapter: math.lm2:17072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17072) · [persp_rh_zo.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-293) · [LMX adapter: math.lm2:17072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17072)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e40fa2e0a4374f6f).

  <a id="reading-method-capi_e40fa2e0a4374f6f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_decomp_y`](../../docs/core_catalog/bindings/math.lm2#L17279)

  decomposes top and bottom values of perspective projection. y stands for y axis (top / bottom axis)

  **Call shape [`glm_persp_decomp_y`](../../docs/core_catalog/bindings/math.lm2#L17279):**

  ```lm2
  math.linear\cglm\persp_decomp_y(input_proj input_top input_bottom)
  ```

  **Implementation in header:** [cam.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-533) · [LMX adapter: math.lm2:17236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17236)

  Source: [cam.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-523) · [LMX adapter: math.lm2:17236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17236) · [cam.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-533) · [LMX adapter: math.lm2:17236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17236)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1b053727468b81b9).

  <a id="reading-method-capi_1b053727468b81b9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17288)

  decomposes top and bottom values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. y stands for y axis (top / bottom axis)

  **Call shape [`glm_persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17288):**

  ```lm2
  math.linear\cglm\persp_decomp_y_lh_no(input_proj input_top input_bottom)
  ```

  **Implementation in header:** [persp_lh_no.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-324) · [LMX adapter: math.lm2:17236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17236)

  Source: [persp_lh_no.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-312) · [LMX adapter: math.lm2:17236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17236) · [persp_lh_no.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-324) · [LMX adapter: math.lm2:17236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17236)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5a26a4420a5d79d8).

  <a id="reading-method-capi_5a26a4420a5d79d8"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17297)

  decomposes top and bottom values of perspective projection with angle values with a left-hand coordinate system and a clip-space of [0, 1]. y stands for y axis (top / bottom axis)

  **Call shape [`glm_persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17297):**

  ```lm2
  math.linear\cglm\persp_decomp_y_lh_zo(input_proj input_top input_bottom)
  ```

  **Implementation in header:** [persp_lh_zo.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-318) · [LMX adapter: math.lm2:17236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17236)

  Source: [persp_lh_zo.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-306) · [LMX adapter: math.lm2:17236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17236) · [persp_lh_zo.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-318) · [LMX adapter: math.lm2:17236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17236)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2264562e13001527).

  <a id="reading-method-capi_2264562e13001527"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17306)

  decomposes top and bottom values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. y stands for y axis (top / bottom axis)

  **Call shape [`glm_persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17306):**

  ```lm2
  math.linear\cglm\persp_decomp_y_rh_no(input_proj input_top input_bottom)
  ```

  **Implementation in header:** [persp_rh_no.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-324) · [LMX adapter: math.lm2:17236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17236)

  Source: [persp_rh_no.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-312) · [LMX adapter: math.lm2:17236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17236) · [persp_rh_no.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-324) · [LMX adapter: math.lm2:17236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17236)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0b79daab582a304d).

  <a id="reading-method-capi_0b79daab582a304d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17315)

  decomposes top and bottom values of perspective projection with angle values with a right-hand coordinate system and a clip-space of [0, 1]. y stands for y axis (top / bottom axis)

  **Call shape [`glm_persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17315):**

  ```lm2
  math.linear\cglm\persp_decomp_y_rh_zo(input_proj input_top input_bottom)
  ```

  **Implementation in header:** [persp_rh_zo.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-319) · [LMX adapter: math.lm2:17236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17236)

  Source: [persp_rh_zo.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-307) · [LMX adapter: math.lm2:17236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17236) · [persp_rh_zo.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-319) · [LMX adapter: math.lm2:17236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17236)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2e6c05be71ac3a5c).

  <a id="reading-method-capi_2e6c05be71ac3a5c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_decomp_z`](../../docs/core_catalog/bindings/math.lm2#L17196)

  decomposes near and far values of perspective projection. z stands for z axis (near / far axis)

  **Call shape [`glm_persp_decomp_z`](../../docs/core_catalog/bindings/math.lm2#L17196):**

  ```lm2
  math.linear\cglm\persp_decomp_z(input_proj input_nearZ input_farZ)
  ```

  **Implementation in header:** [cam.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-557) · [LMX adapter: math.lm2:17153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17153)

  Source: [cam.h:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-547) · [LMX adapter: math.lm2:17153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17153) · [cam.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-557) · [LMX adapter: math.lm2:17153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17153)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_01f4877c4b967757).

  <a id="reading-method-capi_01f4877c4b967757"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17205)

  decomposes near and far values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. z stands for z axis (near / far axis)

  **Call shape [`glm_persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17205):**

  ```lm2
  math.linear\cglm\persp_decomp_z_lh_no(input_proj input_nearZ input_farZ)
  ```

  **Implementation in header:** [persp_lh_no.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-350) · [LMX adapter: math.lm2:17153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17153)

  Source: [persp_lh_no.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-338) · [LMX adapter: math.lm2:17153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17153) · [persp_lh_no.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-350) · [LMX adapter: math.lm2:17153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17153)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3ba10b23158103b9).

  <a id="reading-method-capi_3ba10b23158103b9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17214)

  decomposes near and far values of perspective projection with angle values with a left-hand coordinate system and a clip-space of [0, 1]. z stands for z axis (near / far axis)

  **Call shape [`glm_persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17214):**

  ```lm2
  math.linear\cglm\persp_decomp_z_lh_zo(input_proj input_nearZ input_farZ)
  ```

  **Implementation in header:** [persp_lh_zo.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-343) · [LMX adapter: math.lm2:17153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17153)

  Source: [persp_lh_zo.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-331) · [LMX adapter: math.lm2:17153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17153) · [persp_lh_zo.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-343) · [LMX adapter: math.lm2:17153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17153)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7b964ce83fafe020).

  <a id="reading-method-capi_7b964ce83fafe020"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17223)

  decomposes near and far values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. z stands for z axis (near / far axis)

  **Call shape [`glm_persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17223):**

  ```lm2
  math.linear\cglm\persp_decomp_z_rh_no(input_proj input_nearZ input_farZ)
  ```

  **Implementation in header:** [persp_rh_no.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-350) · [LMX adapter: math.lm2:17153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17153)

  Source: [persp_rh_no.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-338) · [LMX adapter: math.lm2:17153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17153) · [persp_rh_no.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-350) · [LMX adapter: math.lm2:17153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17153)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2bc57f4d11723206).

  <a id="reading-method-capi_2bc57f4d11723206"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17232)

  decomposes near and far values of perspective projection with angle values with a right-hand coordinate system and a clip-space of [0, 1]. z stands for z axis (near / far axis)

  **Call shape [`glm_persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17232):**

  ```lm2
  math.linear\cglm\persp_decomp_z_rh_zo(input_proj input_nearZ input_farZ)
  ```

  **Implementation in header:** [persp_rh_zo.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-345) · [LMX adapter: math.lm2:17153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17153)

  Source: [persp_rh_zo.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-333) · [LMX adapter: math.lm2:17153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17153) · [persp_rh_zo.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-345) · [LMX adapter: math.lm2:17153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17153)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_073ccc7a9c527c90).

  <a id="reading-method-capi_073ccc7a9c527c90"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_decompv`](../../docs/core_catalog/bindings/math.lm2#L16791)

  decomposes frustum values of perspective projection. this makes easy to get all values at once

  **Call shape [`glm_persp_decompv`](../../docs/core_catalog/bindings/math.lm2#L16791):**

  ```lm2
  math.linear\cglm\persp_decompv(input_proj input_dest)
  ```

  **Implementation in header:** [cam.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-487) · [LMX adapter: math.lm2:16754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16754)

  Source: [cam.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-478) · [LMX adapter: math.lm2:16754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16754) · [cam.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-487) · [LMX adapter: math.lm2:16754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16754)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5492bf7b5717afdd).

  <a id="reading-method-capi_5492bf7b5717afdd"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_decompv_lh_no`](../../docs/core_catalog/bindings/math.lm2#L16799)

  decomposes frustum values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. this makes easy to get all values at once

  **Call shape [`glm_persp_decompv_lh_no`](../../docs/core_catalog/bindings/math.lm2#L16799):**

  ```lm2
  math.linear\cglm\persp_decompv_lh_no(input_proj input_dest)
  ```

  **Implementation in header:** [persp_lh_no.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-281) · [LMX adapter: math.lm2:16754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16754)

  Source: [persp_lh_no.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-270) · [LMX adapter: math.lm2:16754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16754) · [persp_lh_no.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-281) · [LMX adapter: math.lm2:16754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16754)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2ae1dcc7e21b95ad).

  <a id="reading-method-capi_2ae1dcc7e21b95ad"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_decompv_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L16807)

  decomposes frustum values of perspective projection with angle values with a left-hand coordinate system and a clip-space of [0, 1]. this makes easy to get all values at once

  **Call shape [`glm_persp_decompv_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L16807):**

  ```lm2
  math.linear\cglm\persp_decompv_lh_zo(input_proj input_dest)
  ```

  **Implementation in header:** [persp_lh_zo.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-278) · [LMX adapter: math.lm2:16754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16754)

  Source: [persp_lh_zo.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-267) · [LMX adapter: math.lm2:16754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16754) · [persp_lh_zo.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-278) · [LMX adapter: math.lm2:16754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16754)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_398ae00b3a4633a8).

  <a id="reading-method-capi_398ae00b3a4633a8"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_decompv_rh_no`](../../docs/core_catalog/bindings/math.lm2#L16815)

  decomposes frustum values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. this makes easy to get all values at once

  **Call shape [`glm_persp_decompv_rh_no`](../../docs/core_catalog/bindings/math.lm2#L16815):**

  ```lm2
  math.linear\cglm\persp_decompv_rh_no(input_proj input_dest)
  ```

  **Implementation in header:** [persp_rh_no.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-281) · [LMX adapter: math.lm2:16754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16754)

  Source: [persp_rh_no.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-270) · [LMX adapter: math.lm2:16754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16754) · [persp_rh_no.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-281) · [LMX adapter: math.lm2:16754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16754)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_eeabcc36ea8c5b8a).

  <a id="reading-method-capi_eeabcc36ea8c5b8a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_decompv_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L16823)

  decomposes frustum values of perspective projection with angle values with a right-hand coordinate system and a clip-space of [0, 1]. this makes easy to get all values at once

  **Call shape [`glm_persp_decompv_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L16823):**

  ```lm2
  math.linear\cglm\persp_decompv_rh_zo(input_proj input_dest)
  ```

  **Implementation in header:** [persp_rh_zo.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-278) · [LMX adapter: math.lm2:16754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16754)

  Source: [persp_rh_zo.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-267) · [LMX adapter: math.lm2:16754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16754) · [persp_rh_zo.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-278) · [LMX adapter: math.lm2:16754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16754)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_99f1ee088b44d589).

  <a id="reading-method-capi_99f1ee088b44d589"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_fovy`](../../docs/core_catalog/bindings/math.lm2#L12479)

  returns field of view angle along the Y-axis (in radians)

  **Call shape [`glm_persp_fovy`](../../docs/core_catalog/bindings/math.lm2#L12479):**

  ```lm2
  math.linear\cglm\persp_fovy(input_proj)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  if you need to degrees, use glm_deg to convert it or use this:
  fovy_deg = glm_deg(glm_persp_fovy(projMatrix))

  </details>

  **Implementation in header:** [persp.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp.h&lang=en#line-33) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12393)

  Source: [persp.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp.h&lang=en#line-23) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12393) · [persp.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp.h&lang=en#line-33) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12393)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8f24841ef5aaf1b9).

  <a id="reading-method-capi_8f24841ef5aaf1b9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_fovy_lh_no`](../../docs/core_catalog/bindings/math.lm2#L12486)

  returns field of view angle along the Y-axis (in radians) with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_persp_fovy_lh_no`](../../docs/core_catalog/bindings/math.lm2#L12486):**

  ```lm2
  math.linear\cglm\persp_fovy_lh_no(input_proj)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  if you need to degrees, use glm_deg to convert it or use this:
  fovy_deg = glm_deg(glm_persp_fovy(projMatrix))

  </details>

  **Implementation in header:** [persp_lh_no.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-426) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12393)

  Source: [persp_lh_no.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-415) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12393) · [persp_lh_no.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-426) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12393)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_386d98dda3b42c53).

  <a id="reading-method-capi_386d98dda3b42c53"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_fovy_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L12493)

  returns field of view angle along the Y-axis (in radians) with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_persp_fovy_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L12493):**

  ```lm2
  math.linear\cglm\persp_fovy_lh_zo(input_proj)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  if you need to degrees, use glm_deg to convert it or use this:
  fovy_deg = glm_deg(glm_persp_fovy(projMatrix))

  </details>

  **Implementation in header:** [persp_lh_zo.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-419) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12393)

  Source: [persp_lh_zo.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-408) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12393) · [persp_lh_zo.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-419) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12393)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f2d24c4abe3000bf).

  <a id="reading-method-capi_f2d24c4abe3000bf"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_fovy_rh_no`](../../docs/core_catalog/bindings/math.lm2#L12500)

  returns field of view angle along the Y-axis (in radians) with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_persp_fovy_rh_no`](../../docs/core_catalog/bindings/math.lm2#L12500):**

  ```lm2
  math.linear\cglm\persp_fovy_rh_no(input_proj)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  if you need to degrees, use glm_deg to convert it or use this:
  fovy_deg = glm_deg(glm_persp_fovy(projMatrix))

  </details>

  **Implementation in header:** [persp_rh_no.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-426) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12393)

  Source: [persp_rh_no.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-415) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12393) · [persp_rh_no.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-426) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12393)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b6c328f50e3318fa).

  <a id="reading-method-capi_b6c328f50e3318fa"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_fovy_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L12507)

  returns field of view angle along the Y-axis (in radians) with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_persp_fovy_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L12507):**

  ```lm2
  math.linear\cglm\persp_fovy_rh_zo(input_proj)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  if you need to degrees, use glm_deg to convert it or use this:
  fovy_deg = glm_deg(glm_persp_fovy(projMatrix))

  </details>

  **Implementation in header:** [persp_rh_zo.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-421) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12393)

  Source: [persp_rh_zo.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-410) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12393) · [persp_rh_zo.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-421) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12393)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_74f34930d9aae3f3).

  <a id="reading-method-capi_74f34930d9aae3f3"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_sizes`](../../docs/core_catalog/bindings/math.lm2#L17569)

  returns sizes of near and far planes of perspective projection

  **Call shape [`glm_persp_sizes`](../../docs/core_catalog/bindings/math.lm2#L17569):**

  ```lm2
  math.linear\cglm\persp_sizes(input_proj input_fovy input_dest)
  ```

  <a id="worked-capi_c714d345ca6470db"></a>
  **LMX example · `glm_persp_sizes`**

  Count calls to `persp_sizes` while processing the next item.

  ```lm2
  if: hasItem
      math.linear\cglm\persp_sizes(proj fovy dest)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **Implementation in header:** [cam.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-618) · [LMX adapter: math.lm2:17525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17525)

  Source: [cam.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-609) · [LMX adapter: math.lm2:17525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17525) · [cam.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcam.h&lang=en#line-618) · [LMX adapter: math.lm2:17525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17525)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c714d345ca6470db).

  <a id="reading-method-capi_c714d345ca6470db"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_sizes_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17578)

  returns sizes of near and far planes of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_persp_sizes_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17578):**

  ```lm2
  math.linear\cglm\persp_sizes_lh_no(input_proj input_fovy input_dest)
  ```

  **Implementation in header:** [persp_lh_no.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-401) · [LMX adapter: math.lm2:17525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17525)

  Source: [persp_lh_no.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-390) · [LMX adapter: math.lm2:17525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17525) · [persp_lh_no.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-401) · [LMX adapter: math.lm2:17525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17525)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c6632b28d3138d4b).

  <a id="reading-method-capi_c6632b28d3138d4b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_sizes_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17587)

  returns sizes of near and far planes of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_persp_sizes_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17587):**

  ```lm2
  math.linear\cglm\persp_sizes_lh_zo(input_proj input_fovy input_dest)
  ```

  **Implementation in header:** [persp_lh_zo.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-394) · [LMX adapter: math.lm2:17525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17525)

  Source: [persp_lh_zo.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-383) · [LMX adapter: math.lm2:17525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17525) · [persp_lh_zo.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-394) · [LMX adapter: math.lm2:17525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17525)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_85b979a5cdb27c17).

  <a id="reading-method-capi_85b979a5cdb27c17"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_sizes_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17596)

  returns sizes of near and far planes of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].

  **Call shape [`glm_persp_sizes_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17596):**

  ```lm2
  math.linear\cglm\persp_sizes_rh_no(input_proj input_fovy input_dest)
  ```

  **Implementation in header:** [persp_rh_no.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-401) · [LMX adapter: math.lm2:17525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17525)

  Source: [persp_rh_no.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-390) · [LMX adapter: math.lm2:17525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17525) · [persp_rh_no.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-401) · [LMX adapter: math.lm2:17525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17525)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c19e6f1dfbff8ca7).

  <a id="reading-method-capi_c19e6f1dfbff8ca7"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\persp_sizes_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17605)

  returns sizes of near and far planes of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].

  **Call shape [`glm_persp_sizes_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17605):**

  ```lm2
  math.linear\cglm\persp_sizes_rh_zo(input_proj input_fovy input_dest)
  ```

  **Implementation in header:** [persp_rh_zo.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-396) · [LMX adapter: math.lm2:17525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17525)

  Source: [persp_rh_zo.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-385) · [LMX adapter: math.lm2:17525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17525) · [persp_rh_zo.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-396) · [LMX adapter: math.lm2:17525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17525)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e6c8e025850d8495).

  <a id="reading-method-capi_e6c8e025850d8495"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_aspect`](../../docs/core_catalog/bindings/math.lm2#L12398)

  **Call shape [`glmc_persp_aspect`](../../docs/core_catalog/bindings/math.lm2#L12398):**

  ```lm2
  math.linear\cglm\glmc_persp_aspect(input_proj)
  ```

  **C implementation:** [cam.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-175)

  Source: [cam.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-132) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12393) · [cam.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-175)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_aa7ad9cee9b78bcc).

  <a id="reading-method-capi_aa7ad9cee9b78bcc"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_aspect_lh_no`](../../docs/core_catalog/bindings/math.lm2#L12403)

  **Call shape [`glmc_persp_aspect_lh_no`](../../docs/core_catalog/bindings/math.lm2#L12403):**

  ```lm2
  math.linear\cglm\glmc_persp_aspect_lh_no(input_proj)
  ```

  **C implementation:** [persp_lh_no.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-114)

  Source: [persp_lh_no.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-86) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12393) · [persp_lh_no.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-114)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e5ca87aa9e75aca9).

  <a id="reading-method-capi_e5ca87aa9e75aca9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_aspect_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L12408)

  **Call shape [`glmc_persp_aspect_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L12408):**

  ```lm2
  math.linear\cglm\glmc_persp_aspect_lh_zo(input_proj)
  ```

  **C implementation:** [persp_lh_zo.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-114)

  Source: [persp_lh_zo.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-86) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12393) · [persp_lh_zo.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-114)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ee80db376f5c22e6).

  <a id="reading-method-capi_ee80db376f5c22e6"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_aspect_rh_no`](../../docs/core_catalog/bindings/math.lm2#L12413)

  **Call shape [`glmc_persp_aspect_rh_no`](../../docs/core_catalog/bindings/math.lm2#L12413):**

  ```lm2
  math.linear\cglm\glmc_persp_aspect_rh_no(input_proj)
  ```

  **C implementation:** [persp_rh_no.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-114)

  Source: [persp_rh_no.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-86) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12393) · [persp_rh_no.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-114)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_62ddf01de14f30e5).

  <a id="reading-method-capi_62ddf01de14f30e5"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_aspect_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L12418)

  **Call shape [`glmc_persp_aspect_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L12418):**

  ```lm2
  math.linear\cglm\glmc_persp_aspect_rh_zo(input_proj)
  ```

  **C implementation:** [persp_rh_zo.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-114)

  Source: [persp_rh_zo.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-86) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12393) · [persp_rh_zo.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-114)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0f3d0dc8df28942f).

  <a id="reading-method-capi_0f3d0dc8df28942f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_decomp`](../../docs/core_catalog/bindings/math.lm2#L17331)

  **Call shape [`glmc_persp_decomp`](../../docs/core_catalog/bindings/math.lm2#L17331):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **C implementation:** [cam.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-115)

  Source: [cam.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-88) · [LMX adapter: math.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17320) · [cam.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-115)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6cb8d53e5a06e3a6).

  <a id="reading-method-capi_6cb8d53e5a06e3a6"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_decomp_far`](../../docs/core_catalog/bindings/math.lm2#L16935)

  **Call shape [`glmc_persp_decomp_far`](../../docs/core_catalog/bindings/math.lm2#L16935):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_far(input_proj input_farZ)
  ```

  **C implementation:** [cam.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-157)

  Source: [cam.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-120) · [LMX adapter: math.lm2:16929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16929) · [cam.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-157)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b192a63460cdabe6).

  <a id="reading-method-capi_b192a63460cdabe6"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L16941)

  **Call shape [`glmc_persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L16941):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_far_lh_no(input_proj input_farZ)
  ```

  **C implementation:** [persp_lh_no.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-90)

  Source: [persp_lh_no.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-70) · [LMX adapter: math.lm2:16929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16929) · [persp_lh_no.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-90)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2b2735501018fcfd).

  <a id="reading-method-capi_2b2735501018fcfd"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L16947)

  **Call shape [`glmc_persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L16947):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_far_lh_zo(input_proj input_farZ)
  ```

  **C implementation:** [persp_lh_zo.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-90)

  Source: [persp_lh_zo.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-70) · [LMX adapter: math.lm2:16929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16929) · [persp_lh_zo.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-90)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_af08a9f8fddc6822).

  <a id="reading-method-capi_af08a9f8fddc6822"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L16953)

  **Call shape [`glmc_persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L16953):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_far_rh_no(input_proj input_farZ)
  ```

  **C implementation:** [persp_rh_no.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-90)

  Source: [persp_rh_no.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-70) · [LMX adapter: math.lm2:16929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16929) · [persp_rh_no.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-90)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_87f2a9faa1c3b698).

  <a id="reading-method-capi_87f2a9faa1c3b698"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L16959)

  **Call shape [`glmc_persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L16959):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_far_rh_zo(input_proj input_farZ)
  ```

  **C implementation:** [persp_rh_zo.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-90)

  Source: [persp_rh_zo.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-70) · [LMX adapter: math.lm2:16929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16929) · [persp_rh_zo.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-90)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ee943502e2167a17).

  <a id="reading-method-capi_ee943502e2167a17"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_decomp_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17342)

  **Call shape [`glmc_persp_decomp_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17342):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_lh_no(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **C implementation:** [persp_lh_no.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-51)

  Source: [persp_lh_no.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-41) · [LMX adapter: math.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17320) · [persp_lh_no.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-51)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_58d785af761b6ee1).

  <a id="reading-method-capi_58d785af761b6ee1"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_decomp_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17353)

  **Call shape [`glmc_persp_decomp_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17353):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_lh_zo(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **C implementation:** [persp_lh_zo.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-51)

  Source: [persp_lh_zo.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-41) · [LMX adapter: math.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17320) · [persp_lh_zo.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-51)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_58263120bfdcdeb9).

  <a id="reading-method-capi_58263120bfdcdeb9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_decomp_near`](../../docs/core_catalog/bindings/math.lm2#L17006)

  **Call shape [`glmc_persp_decomp_near`](../../docs/core_catalog/bindings/math.lm2#L17006):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_near(input_proj input_nearZ)
  ```

  **C implementation:** [cam.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-163)

  Source: [cam.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-124) · [LMX adapter: math.lm2:17000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17000) · [cam.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-163)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_96f0ae5df0396c7e).

  <a id="reading-method-capi_96f0ae5df0396c7e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17012)

  **Call shape [`glmc_persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17012):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_near_lh_no(input_proj input_nearZ)
  ```

  **C implementation:** [persp_lh_no.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-96)

  Source: [persp_lh_no.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-74) · [LMX adapter: math.lm2:17000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17000) · [persp_lh_no.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-96)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6417a1a299655a5d).

  <a id="reading-method-capi_6417a1a299655a5d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17018)

  **Call shape [`glmc_persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17018):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_near_lh_zo(input_proj input_nearZ)
  ```

  **C implementation:** [persp_lh_zo.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-96)

  Source: [persp_lh_zo.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-74) · [LMX adapter: math.lm2:17000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17000) · [persp_lh_zo.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-96)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_797536470fae2a0e).

  <a id="reading-method-capi_797536470fae2a0e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17024)

  **Call shape [`glmc_persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17024):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_near_rh_no(input_proj input_nearZ)
  ```

  **C implementation:** [persp_rh_no.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-96)

  Source: [persp_rh_no.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-74) · [LMX adapter: math.lm2:17000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17000) · [persp_rh_no.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-96)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a07f1b5bb09b2f37).

  <a id="reading-method-capi_a07f1b5bb09b2f37"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17030)

  **Call shape [`glmc_persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17030):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_near_rh_zo(input_proj input_nearZ)
  ```

  **C implementation:** [persp_rh_zo.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-96)

  Source: [persp_rh_zo.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-74) · [LMX adapter: math.lm2:17000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17000) · [persp_rh_zo.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-96)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9a6caad036a6391f).

  <a id="reading-method-capi_9a6caad036a6391f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_decomp_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17364)

  **Call shape [`glmc_persp_decomp_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17364):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_rh_no(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **C implementation:** [persp_rh_no.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-51)

  Source: [persp_rh_no.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-41) · [LMX adapter: math.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17320) · [persp_rh_no.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-51)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4d83be62c5e94f65).

  <a id="reading-method-capi_4d83be62c5e94f65"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_decomp_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17375)

  **Call shape [`glmc_persp_decomp_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17375):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_rh_zo(input_proj input_nearZ input_farZ input_top input_bottom input_left input_right)
  ```

  **C implementation:** [persp_rh_zo.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-51)

  Source: [persp_rh_zo.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-41) · [LMX adapter: math.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17320) · [persp_rh_zo.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-51)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_33d8efaaba85e9a7).

  <a id="reading-method-capi_33d8efaaba85e9a7"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_decomp_x`](../../docs/core_catalog/bindings/math.lm2#L17079)

  **Call shape [`glmc_persp_decomp_x`](../../docs/core_catalog/bindings/math.lm2#L17079):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_x(input_proj input_left input_right)
  ```

  **C implementation:** [cam.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-133)

  Source: [cam.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-102) · [LMX adapter: math.lm2:17072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17072) · [cam.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-133)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d3d1aa3769bb286f).

  <a id="reading-method-capi_d3d1aa3769bb286f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17086)

  **Call shape [`glmc_persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17086):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_x_lh_no(input_proj input_left input_right)
  ```

  **C implementation:** [persp_lh_no.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-66)

  Source: [persp_lh_no.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-52) · [LMX adapter: math.lm2:17072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17072) · [persp_lh_no.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-66)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_268cf4ae4a00572d).

  <a id="reading-method-capi_268cf4ae4a00572d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17093)

  **Call shape [`glmc_persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17093):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_x_lh_zo(input_proj input_left input_right)
  ```

  **C implementation:** [persp_lh_zo.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-66)

  Source: [persp_lh_zo.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-52) · [LMX adapter: math.lm2:17072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17072) · [persp_lh_zo.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-66)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e2c25b736358b783).

  <a id="reading-method-capi_e2c25b736358b783"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17100)

  **Call shape [`glmc_persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17100):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_x_rh_no(input_proj input_left input_right)
  ```

  **C implementation:** [persp_rh_no.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-66)

  Source: [persp_rh_no.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-52) · [LMX adapter: math.lm2:17072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17072) · [persp_rh_no.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-66)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f4ea809623282189).

  <a id="reading-method-capi_f4ea809623282189"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17107)

  **Call shape [`glmc_persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17107):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_x_rh_zo(input_proj input_left input_right)
  ```

  **C implementation:** [persp_rh_zo.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-66)

  Source: [persp_rh_zo.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-52) · [LMX adapter: math.lm2:17072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17072) · [persp_rh_zo.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-66)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cba00fcb1c58fada).

  <a id="reading-method-capi_cba00fcb1c58fada"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_decomp_y`](../../docs/core_catalog/bindings/math.lm2#L17243)

  **Call shape [`glmc_persp_decomp_y`](../../docs/core_catalog/bindings/math.lm2#L17243):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_y(input_proj input_top input_bottom)
  ```

  **C implementation:** [cam.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-141)

  Source: [cam.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-108) · [LMX adapter: math.lm2:17236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17236) · [cam.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-141)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_06f06110195b8425).

  <a id="reading-method-capi_06f06110195b8425"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17250)

  **Call shape [`glmc_persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17250):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_y_lh_no(input_proj input_top input_bottom)
  ```

  **C implementation:** [persp_lh_no.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-74)

  Source: [persp_lh_no.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-58) · [LMX adapter: math.lm2:17236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17236) · [persp_lh_no.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-74)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9abdb0fa3b82985a).

  <a id="reading-method-capi_9abdb0fa3b82985a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17257)

  **Call shape [`glmc_persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17257):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_y_lh_zo(input_proj input_top input_bottom)
  ```

  **C implementation:** [persp_lh_zo.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-74)

  Source: [persp_lh_zo.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-58) · [LMX adapter: math.lm2:17236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17236) · [persp_lh_zo.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-74)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e8e05ab67a344204).

  <a id="reading-method-capi_e8e05ab67a344204"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17264)

  **Call shape [`glmc_persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17264):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_y_rh_no(input_proj input_top input_bottom)
  ```

  **C implementation:** [persp_rh_no.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-74)

  Source: [persp_rh_no.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-58) · [LMX adapter: math.lm2:17236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17236) · [persp_rh_no.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-74)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_28d50dabc324742c).

  <a id="reading-method-capi_28d50dabc324742c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17271)

  **Call shape [`glmc_persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17271):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_y_rh_zo(input_proj input_top input_bottom)
  ```

  **C implementation:** [persp_rh_zo.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-74)

  Source: [persp_rh_zo.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-58) · [LMX adapter: math.lm2:17236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17236) · [persp_rh_zo.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-74)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_407a303446be4c44).

  <a id="reading-method-capi_407a303446be4c44"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_decomp_z`](../../docs/core_catalog/bindings/math.lm2#L17160)

  **Call shape [`glmc_persp_decomp_z`](../../docs/core_catalog/bindings/math.lm2#L17160):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_z(input_proj input_nearZ input_farZ)
  ```

  **C implementation:** [cam.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-149)

  Source: [cam.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-114) · [LMX adapter: math.lm2:17153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17153) · [cam.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-149)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3f6597dfdec7c87b).

  <a id="reading-method-capi_3f6597dfdec7c87b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17167)

  **Call shape [`glmc_persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17167):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_z_lh_no(input_proj input_nearZ input_farZ)
  ```

  **C implementation:** [persp_lh_no.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-82)

  Source: [persp_lh_no.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-64) · [LMX adapter: math.lm2:17153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17153) · [persp_lh_no.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-82)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_106087bb9c42b7ee).

  <a id="reading-method-capi_106087bb9c42b7ee"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17174)

  **Call shape [`glmc_persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17174):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_z_lh_zo(input_proj input_nearZ input_farZ)
  ```

  **C implementation:** [persp_lh_zo.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-82)

  Source: [persp_lh_zo.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-64) · [LMX adapter: math.lm2:17153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17153) · [persp_lh_zo.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-82)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5421415b49d247c5).

  <a id="reading-method-capi_5421415b49d247c5"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17181)

  **Call shape [`glmc_persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17181):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_z_rh_no(input_proj input_nearZ input_farZ)
  ```

  **C implementation:** [persp_rh_no.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-82)

  Source: [persp_rh_no.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-64) · [LMX adapter: math.lm2:17153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17153) · [persp_rh_no.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-82)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c9af5c2f93812d34).

  <a id="reading-method-capi_c9af5c2f93812d34"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17188)

  **Call shape [`glmc_persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17188):**

  ```lm2
  math.linear\cglm\glmc_persp_decomp_z_rh_zo(input_proj input_nearZ input_farZ)
  ```

  **C implementation:** [persp_rh_zo.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-82)

  Source: [persp_rh_zo.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-64) · [LMX adapter: math.lm2:17153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17153) · [persp_rh_zo.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-82)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_605a0f13b7b9ee60).

  <a id="reading-method-capi_605a0f13b7b9ee60"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_decompv`](../../docs/core_catalog/bindings/math.lm2#L16760)

  **Call shape [`glmc_persp_decompv`](../../docs/core_catalog/bindings/math.lm2#L16760):**

  ```lm2
  math.linear\cglm\glmc_persp_decompv(input_proj input_dest)
  ```

  **C implementation:** [cam.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-127)

  Source: [cam.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-98) · [LMX adapter: math.lm2:16754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16754) · [cam.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-127)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_20e203d607945ee2).

  <a id="reading-method-capi_20e203d607945ee2"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_decompv_lh_no`](../../docs/core_catalog/bindings/math.lm2#L16766)

  **Call shape [`glmc_persp_decompv_lh_no`](../../docs/core_catalog/bindings/math.lm2#L16766):**

  ```lm2
  math.linear\cglm\glmc_persp_decompv_lh_no(input_proj input_dest)
  ```

  **C implementation:** [persp_lh_no.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-60)

  Source: [persp_lh_no.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-48) · [LMX adapter: math.lm2:16754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16754) · [persp_lh_no.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-60)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_749e96f47b54a78a).

  <a id="reading-method-capi_749e96f47b54a78a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_decompv_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L16772)

  **Call shape [`glmc_persp_decompv_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L16772):**

  ```lm2
  math.linear\cglm\glmc_persp_decompv_lh_zo(input_proj input_dest)
  ```

  **C implementation:** [persp_lh_zo.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-60)

  Source: [persp_lh_zo.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-48) · [LMX adapter: math.lm2:16754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16754) · [persp_lh_zo.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-60)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9c41b8b0210d4db6).

  <a id="reading-method-capi_9c41b8b0210d4db6"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_decompv_rh_no`](../../docs/core_catalog/bindings/math.lm2#L16778)

  **Call shape [`glmc_persp_decompv_rh_no`](../../docs/core_catalog/bindings/math.lm2#L16778):**

  ```lm2
  math.linear\cglm\glmc_persp_decompv_rh_no(input_proj input_dest)
  ```

  **C implementation:** [persp_rh_no.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-60)

  Source: [persp_rh_no.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-48) · [LMX adapter: math.lm2:16754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16754) · [persp_rh_no.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-60)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b440d91077eaee9f).

  <a id="reading-method-capi_b440d91077eaee9f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_decompv_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L16784)

  **Call shape [`glmc_persp_decompv_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L16784):**

  ```lm2
  math.linear\cglm\glmc_persp_decompv_rh_zo(input_proj input_dest)
  ```

  **C implementation:** [persp_rh_zo.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-60)

  Source: [persp_rh_zo.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-48) · [LMX adapter: math.lm2:16754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16754) · [persp_rh_zo.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-60)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b314382b0a4938b7).

  <a id="reading-method-capi_b314382b0a4938b7"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_fovy`](../../docs/core_catalog/bindings/math.lm2#L12423)

  **Call shape [`glmc_persp_fovy`](../../docs/core_catalog/bindings/math.lm2#L12423):**

  ```lm2
  math.linear\cglm\glmc_persp_fovy(input_proj)
  ```

  **C implementation:** [cam.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-169)

  Source: [cam.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-128) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12393) · [cam.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-169)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_13d0411901241939).

  <a id="reading-method-capi_13d0411901241939"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_fovy_lh_no`](../../docs/core_catalog/bindings/math.lm2#L12428)

  **Call shape [`glmc_persp_fovy_lh_no`](../../docs/core_catalog/bindings/math.lm2#L12428):**

  ```lm2
  math.linear\cglm\glmc_persp_fovy_lh_no(input_proj)
  ```

  **C implementation:** [persp_lh_no.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-108)

  Source: [persp_lh_no.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-82) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12393) · [persp_lh_no.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-108)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5c7c3e9b277062d6).

  <a id="reading-method-capi_5c7c3e9b277062d6"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_fovy_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L12433)

  **Call shape [`glmc_persp_fovy_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L12433):**

  ```lm2
  math.linear\cglm\glmc_persp_fovy_lh_zo(input_proj)
  ```

  **C implementation:** [persp_lh_zo.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-108)

  Source: [persp_lh_zo.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-82) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12393) · [persp_lh_zo.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-108)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0e923376086f04ea).

  <a id="reading-method-capi_0e923376086f04ea"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_fovy_rh_no`](../../docs/core_catalog/bindings/math.lm2#L12438)

  **Call shape [`glmc_persp_fovy_rh_no`](../../docs/core_catalog/bindings/math.lm2#L12438):**

  ```lm2
  math.linear\cglm\glmc_persp_fovy_rh_no(input_proj)
  ```

  **C implementation:** [persp_rh_no.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-108)

  Source: [persp_rh_no.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-82) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12393) · [persp_rh_no.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-108)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_75380f36c7e3cee9).

  <a id="reading-method-capi_75380f36c7e3cee9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_fovy_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L12443)

  **Call shape [`glmc_persp_fovy_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L12443):**

  ```lm2
  math.linear\cglm\glmc_persp_fovy_rh_zo(input_proj)
  ```

  **C implementation:** [persp_rh_zo.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-108)

  Source: [persp_rh_zo.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-82) · [LMX adapter: math.lm2:12393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12393) · [persp_rh_zo.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-108)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5a51c4eacd46db29).

  <a id="reading-method-capi_5a51c4eacd46db29"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_sizes`](../../docs/core_catalog/bindings/math.lm2#L17533)

  **Call shape [`glmc_persp_sizes`](../../docs/core_catalog/bindings/math.lm2#L17533):**

  ```lm2
  math.linear\cglm\glmc_persp_sizes(input_proj input_fovy input_dest)
  ```

  **C implementation:** [cam.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-181)

  Source: [cam.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcam.h&lang=en#line-136) · [LMX adapter: math.lm2:17525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17525) · [cam.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcam.c&lang=en#line-181)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e4cf1e9c6c56ba2d).

  <a id="reading-method-capi_e4cf1e9c6c56ba2d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_sizes_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17540)

  **Call shape [`glmc_persp_sizes_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17540):**

  ```lm2
  math.linear\cglm\glmc_persp_sizes_lh_no(input_proj input_fovy input_dest)
  ```

  **C implementation:** [persp_lh_no.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-102)

  Source: [persp_lh_no.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_no.h&lang=en#line-78) · [LMX adapter: math.lm2:17525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17525) · [persp_lh_no.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_no.c&lang=en#line-102)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_df693b61582f5025).

  <a id="reading-method-capi_df693b61582f5025"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_sizes_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17547)

  **Call shape [`glmc_persp_sizes_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17547):**

  ```lm2
  math.linear\cglm\glmc_persp_sizes_lh_zo(input_proj input_fovy input_dest)
  ```

  **C implementation:** [persp_lh_zo.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-102)

  Source: [persp_lh_zo.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_lh_zo.h&lang=en#line-78) · [LMX adapter: math.lm2:17525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17525) · [persp_lh_zo.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_lh_zo.c&lang=en#line-102)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f05a1a27100ec86b).

  <a id="reading-method-capi_f05a1a27100ec86b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_sizes_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17554)

  **Call shape [`glmc_persp_sizes_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17554):**

  ```lm2
  math.linear\cglm\glmc_persp_sizes_rh_no(input_proj input_fovy input_dest)
  ```

  **C implementation:** [persp_rh_no.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-102)

  Source: [persp_rh_no.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_no.h&lang=en#line-78) · [LMX adapter: math.lm2:17525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17525) · [persp_rh_no.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_no.c&lang=en#line-102)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4bf6ecc81d0e47f7).

  <a id="reading-method-capi_4bf6ecc81d0e47f7"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_persp_sizes_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17561)

  **Call shape [`glmc_persp_sizes_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17561):**

  ```lm2
  math.linear\cglm\glmc_persp_sizes_rh_zo(input_proj input_fovy input_dest)
  ```

  **C implementation:** [persp_rh_zo.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-102)

  Source: [persp_rh_zo.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fpersp_rh_zo.h&lang=en#line-78) · [LMX adapter: math.lm2:17525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17525) · [persp_rh_zo.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fpersp_rh_zo.c&lang=en#line-102)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0b076ed879eb2320).

  <a id="reading-method-capi_0b076ed879eb2320"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

<a id="family-project"></a>
### Coordinate conversion

| Arguments | Meaning and use |
| --- | --- |
| `pos`, `v` | Three-component point: object coordinates for `project`, window coordinates for `unproject`. |
| `m`, `invMat` | 4 × 4 transform; `invMat` is already inverted. |
| `vp` | Viewport `[x, y, width, height]`. |
| `dest` | Transformed coordinates; `glms_*` returns them by value. |

- [`math.linear\project`](../../docs/core_catalog/bindings/math.lm2#L21002)

  map object coordinates to window coordinates

  **Call shape [`glm_project`](../../docs/core_catalog/bindings/math.lm2#L21002):**

  ```lm2
  math.linear\cglm\project(input_pos input_m input_vp input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Computing MVP:
  glm_mat4_mul(proj, view, viewProj);
  glm_mat4_mul(viewProj, model, MVP);

  </details>

  **Implementation in header:** [project.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=en#line-109) · [LMX adapter: math.lm2:20959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20959)

  Source: [project.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=en#line-95) · [LMX adapter: math.lm2:20959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20959) · [project.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=en#line-109) · [LMX adapter: math.lm2:20959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20959)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_183565c8c63aed11).

  <a id="reading-method-capi_183565c8c63aed11"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\project_no`](../../docs/core_catalog/bindings/math.lm2#L21011)

  map object coordinates to window coordinates

  **Call shape [`glm_project_no`](../../docs/core_catalog/bindings/math.lm2#L21011):**

  ```lm2
  math.linear\cglm\project_no(input_pos input_m input_vp input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Computing MVP:
  glm_mat4_mul(proj, view, viewProj);
  glm_mat4_mul(viewProj, model, MVP);

  </details>

  **Implementation in header:** [project_no.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_no.h&lang=en#line-71) · [LMX adapter: math.lm2:20959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20959)

  Source: [project_no.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_no.h&lang=en#line-57) · [LMX adapter: math.lm2:20959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20959) · [project_no.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_no.h&lang=en#line-71) · [LMX adapter: math.lm2:20959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20959)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_230a55218a272d8d).

  <a id="reading-method-capi_230a55218a272d8d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\project_z`](../../docs/core_catalog/bindings/math.lm2#L20881)

  map object's z coordinate to window coordinates

  **Result:** projected z coordinate

  **Call shape [`glm_project_z`](../../docs/core_catalog/bindings/math.lm2#L20881):**

  ```lm2
  math.linear\cglm\project_z(input_v input_m)
  ```

  <a id="worked-capi_e7b934b3f2519d6d"></a>
  **LMX example · `glm_project_z`**

  Measure how far the result of `project_z` lies from `reference`.

  ```lm2
  float:
      observed := math.linear\cglm\project_z(v m), difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  <details>
  <summary>Details from the library documentation</summary>

  Computing MVP:
  glm_mat4_mul(proj, view, viewProj);
  glm_mat4_mul(viewProj, model, MVP);

  </details>

  **Implementation in header:** [project.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=en#line-131) · [LMX adapter: math.lm2:20872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20872)

  Source: [project.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=en#line-117) · [LMX adapter: math.lm2:20872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20872) · [project.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=en#line-131) · [LMX adapter: math.lm2:20872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20872)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e7b934b3f2519d6d).

  <a id="reading-method-capi_e7b934b3f2519d6d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\project_z_no`](../../docs/core_catalog/bindings/math.lm2#L20889)

  map object's z coordinate to window coordinates

  **Result:** projected z coordinate

  **Call shape [`glm_project_z_no`](../../docs/core_catalog/bindings/math.lm2#L20889):**

  ```lm2
  math.linear\cglm\project_z_no(input_v input_m)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Computing MVP:
  glm_mat4_mul(proj, view, viewProj);
  glm_mat4_mul(viewProj, model, MVP);

  </details>

  **Implementation in header:** [project_no.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_no.h&lang=en#line-100) · [LMX adapter: math.lm2:20872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20872)

  Source: [project_no.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_no.h&lang=en#line-86) · [LMX adapter: math.lm2:20872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20872) · [project_no.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_no.h&lang=en#line-100) · [LMX adapter: math.lm2:20872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20872)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5a1cb0e02f1ff8b6).

  <a id="reading-method-capi_5a1cb0e02f1ff8b6"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\project_z_zo`](../../docs/core_catalog/bindings/math.lm2#L20897)

  map object's z coordinate to window coordinates

  **Result:** projected z coordinate

  **Call shape [`glm_project_z_zo`](../../docs/core_catalog/bindings/math.lm2#L20897):**

  ```lm2
  math.linear\cglm\project_z_zo(input_v input_m)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Computing MVP:
  glm_mat4_mul(proj, view, viewProj);
  glm_mat4_mul(viewProj, model, MVP);

  </details>

  **Implementation in header:** [project_zo.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_zo.h&lang=en#line-102) · [LMX adapter: math.lm2:20872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20872)

  Source: [project_zo.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_zo.h&lang=en#line-88) · [LMX adapter: math.lm2:20872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20872) · [project_zo.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_zo.h&lang=en#line-102) · [LMX adapter: math.lm2:20872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20872)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_66e1f3583cc16c29).

  <a id="reading-method-capi_66e1f3583cc16c29"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\project_zo`](../../docs/core_catalog/bindings/math.lm2#L21020)

  map object coordinates to window coordinates

  **Call shape [`glm_project_zo`](../../docs/core_catalog/bindings/math.lm2#L21020):**

  ```lm2
  math.linear\cglm\project_zo(input_pos input_m input_vp input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Computing MVP:
  glm_mat4_mul(proj, view, viewProj);
  glm_mat4_mul(viewProj, model, MVP);

  </details>

  **Implementation in header:** [project_zo.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_zo.h&lang=en#line-71) · [LMX adapter: math.lm2:20959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20959)

  Source: [project_zo.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_zo.h&lang=en#line-57) · [LMX adapter: math.lm2:20959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20959) · [project_zo.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_zo.h&lang=en#line-71) · [LMX adapter: math.lm2:20959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20959)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2aab7c6d9b0e6c78).

  <a id="reading-method-capi_2aab7c6d9b0e6c78"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\unproject`](../../docs/core_catalog/bindings/math.lm2#L21029)

  maps the specified viewport coordinates into specified space [1] the matrix should contain projection matrix.

  **Call shape [`glm_unproject`](../../docs/core_catalog/bindings/math.lm2#L21029):**

  ```lm2
  math.linear\cglm\unproject(input_pos input_m input_vp input_dest)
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

  **Implementation in header:** [project.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=en#line-89) · [LMX adapter: math.lm2:20959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20959)

  Source: [project.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=en#line-63) · [LMX adapter: math.lm2:20959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20959) · [project.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=en#line-89) · [LMX adapter: math.lm2:20959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20959)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9f01cfecb13423a7).

  <a id="reading-method-capi_9f01cfecb13423a7"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\unprojecti`](../../docs/core_catalog/bindings/math.lm2#L20937)

  maps the specified viewport coordinates into specified space [1] the matrix should contain projection matrix.

  **Call shape [`glm_unprojecti`](../../docs/core_catalog/bindings/math.lm2#L20937):**

  ```lm2
  math.linear\cglm\unprojecti(input_pos input_invMat input_vp input_dest)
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

  **Implementation in header:** [project.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=en#line-55) · [LMX adapter: math.lm2:20902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20902)

  Source: [project.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=en#line-27) · [LMX adapter: math.lm2:20902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20902) · [project.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=en#line-55) · [LMX adapter: math.lm2:20902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20902)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_160fee9353bf789c).

  <a id="reading-method-capi_160fee9353bf789c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\unprojecti_no`](../../docs/core_catalog/bindings/math.lm2#L20946)

  maps the specified viewport coordinates into specified space [1] the matrix should contain projection matrix.

  **Call shape [`glm_unprojecti_no`](../../docs/core_catalog/bindings/math.lm2#L20946):**

  ```lm2
  math.linear\cglm\unprojecti_no(input_pos input_invMat input_vp input_dest)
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

  **Implementation in header:** [project_no.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_no.h&lang=en#line-44) · [LMX adapter: math.lm2:20902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20902)

  Source: [project_no.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_no.h&lang=en#line-16) · [LMX adapter: math.lm2:20902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20902) · [project_no.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_no.h&lang=en#line-44) · [LMX adapter: math.lm2:20902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20902)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9338f4e61c9e9b47).

  <a id="reading-method-capi_9338f4e61c9e9b47"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\unprojecti_zo`](../../docs/core_catalog/bindings/math.lm2#L20955)

  maps the specified viewport coordinates into specified space [1] the matrix should contain projection matrix.

  **Call shape [`glm_unprojecti_zo`](../../docs/core_catalog/bindings/math.lm2#L20955):**

  ```lm2
  math.linear\cglm\unprojecti_zo(input_pos input_invMat input_vp input_dest)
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

  **Implementation in header:** [project_zo.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_zo.h&lang=en#line-44) · [LMX adapter: math.lm2:20902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20902)

  Source: [project_zo.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_zo.h&lang=en#line-16) · [LMX adapter: math.lm2:20902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20902) · [project_zo.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fclipspace%2Fproject_zo.h&lang=en#line-44) · [LMX adapter: math.lm2:20902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20902)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c967b46159212d03).

  <a id="reading-method-capi_c967b46159212d03"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_project`](../../docs/core_catalog/bindings/math.lm2#L20969)

  **Call shape [`glmc_project`](../../docs/core_catalog/bindings/math.lm2#L20969):**

  ```lm2
  math.linear\cglm\glmc_project(input_pos input_m input_vp input_dest)
  ```

  **C implementation:** [project.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fproject.c&lang=en#line-25)

  Source: [project.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fproject.h&lang=en#line-26) · [LMX adapter: math.lm2:20959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20959) · [project.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fproject.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0e99ecb9f11f4c07).

  <a id="reading-method-capi_0e99ecb9f11f4c07"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_project_no`](../../docs/core_catalog/bindings/math.lm2#L20977)

  **Call shape [`glmc_project_no`](../../docs/core_catalog/bindings/math.lm2#L20977):**

  ```lm2
  math.linear\cglm\glmc_project_no(input_pos input_m input_vp input_dest)
  ```

  **C implementation:** [project_no.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_no.c&lang=en#line-19)

  Source: [project_no.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fproject_no.h&lang=en#line-22) · [LMX adapter: math.lm2:20959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20959) · [project_no.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_no.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_62b54576825777f7).

  <a id="reading-method-capi_62b54576825777f7"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_project_z`](../../docs/core_catalog/bindings/math.lm2#L20856)

  **Call shape [`glmc_project_z`](../../docs/core_catalog/bindings/math.lm2#L20856):**

  ```lm2
  math.linear\cglm\glmc_project_z(input_pos input_m)
  ```

  **C implementation:** [project.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fproject.c&lang=en#line-31)

  Source: [project.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fproject.h&lang=en#line-30) · [LMX adapter: math.lm2:20849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20849) · [project.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fproject.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e7a1c175459340c1).

  <a id="reading-method-capi_e7a1c175459340c1"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_project_z_no`](../../docs/core_catalog/bindings/math.lm2#L20862)

  **Call shape [`glmc_project_z_no`](../../docs/core_catalog/bindings/math.lm2#L20862):**

  ```lm2
  math.linear\cglm\glmc_project_z_no(input_pos input_m)
  ```

  **C implementation:** [project_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_no.c&lang=en#line-25)

  Source: [project_no.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fproject_no.h&lang=en#line-26) · [LMX adapter: math.lm2:20849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20849) · [project_no.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_no.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4b7eb401ce302191).

  <a id="reading-method-capi_4b7eb401ce302191"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_project_z_zo`](../../docs/core_catalog/bindings/math.lm2#L20868)

  **Call shape [`glmc_project_z_zo`](../../docs/core_catalog/bindings/math.lm2#L20868):**

  ```lm2
  math.linear\cglm\glmc_project_z_zo(input_pos input_m)
  ```

  **C implementation:** [project_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_zo.c&lang=en#line-25)

  Source: [project_zo.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fproject_zo.h&lang=en#line-26) · [LMX adapter: math.lm2:20849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20849) · [project_zo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_zo.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_97bef63ec98e47b0).

  <a id="reading-method-capi_97bef63ec98e47b0"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_project_zo`](../../docs/core_catalog/bindings/math.lm2#L20985)

  **Call shape [`glmc_project_zo`](../../docs/core_catalog/bindings/math.lm2#L20985):**

  ```lm2
  math.linear\cglm\glmc_project_zo(input_pos input_m input_vp input_dest)
  ```

  **C implementation:** [project_zo.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_zo.c&lang=en#line-19)

  Source: [project_zo.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fproject_zo.h&lang=en#line-22) · [LMX adapter: math.lm2:20959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20959) · [project_zo.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_zo.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_688c8668beb3df89).

  <a id="reading-method-capi_688c8668beb3df89"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_unproject`](../../docs/core_catalog/bindings/math.lm2#L20993)

  **Call shape [`glmc_unproject`](../../docs/core_catalog/bindings/math.lm2#L20993):**

  ```lm2
  math.linear\cglm\glmc_unproject(input_pos input_m input_vp input_dest)
  ```

  **C implementation:** [project.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fproject.c&lang=en#line-19)

  Source: [project.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fproject.h&lang=en#line-22) · [LMX adapter: math.lm2:20959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20959) · [project.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fproject.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_74480b0dd0f85e38).

  <a id="reading-method-capi_74480b0dd0f85e38"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_unprojecti`](../../docs/core_catalog/bindings/math.lm2#L20912)

  **Call shape [`glmc_unprojecti`](../../docs/core_catalog/bindings/math.lm2#L20912):**

  ```lm2
  math.linear\cglm\glmc_unprojecti(input_pos input_invMat input_vp input_dest)
  ```

  **C implementation:** [project.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fproject.c&lang=en#line-13)

  Source: [project.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fproject.h&lang=en#line-18) · [LMX adapter: math.lm2:20902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20902) · [project.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fproject.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bc471cf25e5e9877).

  <a id="reading-method-capi_bc471cf25e5e9877"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_unprojecti_no`](../../docs/core_catalog/bindings/math.lm2#L20920)

  **Call shape [`glmc_unprojecti_no`](../../docs/core_catalog/bindings/math.lm2#L20920):**

  ```lm2
  math.linear\cglm\glmc_unprojecti_no(input_pos input_invMat input_vp input_dest)
  ```

  **C implementation:** [project_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_no.c&lang=en#line-13)

  Source: [project_no.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fproject_no.h&lang=en#line-18) · [LMX adapter: math.lm2:20902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20902) · [project_no.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_no.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_123af4bd2580fe54).

  <a id="reading-method-capi_123af4bd2580fe54"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_unprojecti_zo`](../../docs/core_catalog/bindings/math.lm2#L20928)

  **Call shape [`glmc_unprojecti_zo`](../../docs/core_catalog/bindings/math.lm2#L20928):**

  ```lm2
  math.linear\cglm\glmc_unprojecti_zo(input_pos input_invMat input_vp input_dest)
  ```

  **C implementation:** [project_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_zo.c&lang=en#line-13)

  Source: [project_zo.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fclipspace%2Fproject_zo.h&lang=en#line-18) · [LMX adapter: math.lm2:20902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20902) · [project_zo.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fclipspace%2Fproject_zo.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b73cd4f5f9408a63).

  <a id="reading-method-capi_b73cd4f5f9408a63"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
