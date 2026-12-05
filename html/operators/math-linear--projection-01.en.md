# Cameras and projections — 1

Cameras and projections — the cglm library.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\linear`.

A view matrix defines the camera placement; a projection matrix maps camera space to clip space. The `lh` and `rh` suffixes select left- and right-handed coordinates; `zo` and `no` select depth ranges `[0, 1]` and `[-1, 1]`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Adapters](../../docs/core_catalog/bindings/extras_cglm.lm3) | Vectors, matrices, quaternions and graphics transforms. |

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

- [`math\linear\glm_aabb_frustum`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21264) — check if AABB intersects with frustum planes
- [`math\linear\glm_frustum`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22305) — set up perspective projection matrix
- [`math\linear\glm_frustum_box`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22323) — finds bounding box of frustum relative to given matrix e.g. view mat
- [`math\linear\glm_frustum_center`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22337) — finds center of view frustum
- [`math\linear\glm_frustum_corners`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22350) — extracts view frustum corners using clip-space coordinates
- [`math\linear\glm_frustum_corners_at`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22363) — finds planes corners which is between near and far planes (parallel)
- [`math\linear\glm_frustum_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22378) — set up perspective peprojection matrix with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glm_frustum_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22396) — set up perspective peprojection matrix with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glm_frustum_planes`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22414) — extracts view frustum planes
- [`math\linear\glm_frustum_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22427) — set up perspective peprojection matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glm_frustum_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22445) — set up perspective peprojection matrix with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glm_persp_move_far`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27077) — extend perspective projection matrix's far distance
- [`math\linear\glm_persp_move_far_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27090) — extend perspective projection matrix's far distance with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glm_persp_move_far_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27103) — extend perspective projection matrix's far distance with a left-hand coordinate system and a clip-space with depth values from zero to one.
- [`math\linear\glm_persp_move_far_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27116) — extend perspective projection matrix's far distance with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glm_persp_move_far_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27129) — extend perspective projection matrix's far distance with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glm_perspective`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27212) — set up perspective projection matrix
- [`math\linear\glm_perspective_default`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27228) — set up perspective projection matrix with default near/far and angle values
- [`math\linear\glm_perspective_default_infinite`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27241) — set up infinite perspective projection matrix with default near and angle values
- [`math\linear\glm_perspective_default_infinite_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27254) — set up infinite perspective projection matrix with default near and angle values with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glm_perspective_default_infinite_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27267) — set up infinite perspective projection matrix with default near and angle values with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glm_perspective_default_infinite_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27280) — set up infinite perspective projection matrix with default near and angle values with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glm_perspective_default_infinite_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27293) — set up infinite perspective projection matrix with default near and angle values with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glm_perspective_default_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27306) — set up perspective projection matrix with default near/far and angle values with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glm_perspective_default_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27319) — set up perspective projection matrix with default near/far and angle values with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glm_perspective_default_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27332) — set up perspective projection matrix with default near/far and angle values with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glm_perspective_default_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27345) — set up perspective projection matrix with default near/far and angle values with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glm_perspective_infinite`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27358) — set up perspective projection matrix with infinite far plane
- [`math\linear\glm_perspective_infinite_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27373) — set up infinite perspective projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glm_perspective_infinite_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27388) — set up infinite perspective projection matrix with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glm_perspective_infinite_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27403) — set up infinite perspective projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glm_perspective_infinite_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27418) — set up infinite perspective projection matrix with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glm_perspective_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27433) — set up perspective projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glm_perspective_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27449) — set up perspective projection matrix with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glm_perspective_resize`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27465) — resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized
- [`math\linear\glm_perspective_resize_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27478) — resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport resized with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glm_perspective_resize_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27491) — resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized
- [`math\linear\glm_perspective_resize_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27504) — resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport resized with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glm_perspective_resize_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27517) — resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport resized with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glm_perspective_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27530) — set up perspective projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glm_perspective_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27546) — set up perspective projection matrix with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glmc_aabb_frustum`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32609)
- [`math\linear\glmc_frustum`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32962)
- [`math\linear\glmc_frustum_box`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32980)
- [`math\linear\glmc_frustum_center`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32994)
- [`math\linear\glmc_frustum_corners`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33007)
- [`math\linear\glmc_frustum_corners_at`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33020)
- [`math\linear\glmc_frustum_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33035)
- [`math\linear\glmc_frustum_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33053)
- [`math\linear\glmc_frustum_planes`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33071)
- [`math\linear\glmc_frustum_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33084)
- [`math\linear\glmc_frustum_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33102)
- [`math\linear\glmc_persp_move_far`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37398)
- [`math\linear\glmc_persp_move_far_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37411)
- [`math\linear\glmc_persp_move_far_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37424)
- [`math\linear\glmc_persp_move_far_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37437)
- [`math\linear\glmc_persp_move_far_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37450)
- [`math\linear\glmc_perspective`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37533)
- [`math\linear\glmc_perspective_default`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37549)
- [`math\linear\glmc_perspective_default_infinite`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37562)
- [`math\linear\glmc_perspective_infinite`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37575)
- [`math\linear\glmc_perspective_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37590)
- [`math\linear\glmc_perspective_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37606)
- [`math\linear\glmc_perspective_resize`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37622)
- [`math\linear\glmc_perspective_resize_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37635)
- [`math\linear\glmc_perspective_resize_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37648)
- [`math\linear\glmc_perspective_resize_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37661)
- [`math\linear\glmc_perspective_resize_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37674)
- [`math\linear\glmc_perspective_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37687)
- [`math\linear\glmc_perspective_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37703)
- [`math\linear\glms_aabb_frustum`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42242)
- [`math\linear\glms_frustum`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42751) — set up perspective peprojection matrix
- [`math\linear\glms_frustum_box`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42768) — finds bounding box of frustum relative to given matrix e.g. view mat
- [`math\linear\glms_frustum_center`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42782) — finds center of view frustum
- [`math\linear\glms_frustum_corners`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42794) — extracts view frustum corners using clip-space coordinates
- [`math\linear\glms_frustum_corners_at`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42807) — finds planes corners which is between near and far planes (parallel)
- [`math\linear\glms_frustum_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42822) — set up perspective peprojection matrix with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_frustum_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42839) — set up perspective peprojection matrix with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_frustum_planes`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42856) — extracts view frustum planes
- [`math\linear\glms_frustum_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42869) — set up perspective peprojection matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_frustum_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42886) — set up perspective peprojection matrix with a right-hand coordinate system and a clip-space of [0, 1].


<a id="family-view"></a>
### Camera placement and view matrix

| Arguments | Meaning and use |
| --- | --- |
| `eye`, `center` | Camera position and target point: two three-component vectors. |
| `dir`, `up` | Viewing direction instead of a target point, and the up direction. |
| `dest` | 4 × 4 view matrix; `glms_*` returns it by value. |

- [`math\linear\glm_look`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24127) — set up view matrix
- [`math\linear\glm_look_anyup`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24142) — set up view matrix
- [`math\linear\glm_look_anyup_lh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24156) — set up view matrix with left handed coordinate system
- [`math\linear\glm_look_anyup_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24170) — set up view matrix with left handed coordinate system.
- [`math\linear\glm_look_anyup_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24184) — set up view matrix with left handed coordinate system.
- [`math\linear\glm_look_anyup_rh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24198) — set up view matrix with right handed coordinate system.
- [`math\linear\glm_look_anyup_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24212) — set up view matrix with right handed coordinate system.
- [`math\linear\glm_look_anyup_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24226) — set up view matrix with right handed coordinate system.
- [`math\linear\glm_look_lh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24240) — set up view matrix with left handed coordinate system
- [`math\linear\glm_look_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24255) — set up view matrix with left handed coordinate system.
- [`math\linear\glm_look_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24270) — set up view matrix with left handed coordinate system.
- [`math\linear\glm_look_rh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24285) — set up view matrix with right handed coordinate system.
- [`math\linear\glm_look_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24300) — set up view matrix with right handed coordinate system.
- [`math\linear\glm_look_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24315) — set up view matrix with right handed coordinate system.
- [`math\linear\glm_lookat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24330) — set up view matrix
- [`math\linear\glm_lookat_lh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24345) — set up view matrix (LH)
- [`math\linear\glm_lookat_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24360) — set up view matrix with left handed coordinate system.
- [`math\linear\glm_lookat_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24375) — set up view matrix with left handed coordinate system.
- [`math\linear\glm_lookat_rh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24390) — set up view matrix with right handed coordinate system.
- [`math\linear\glm_lookat_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24405) — set up view matrix with right handed coordinate system.
- [`math\linear\glm_lookat_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24420) — set up view matrix with right handed coordinate system.
- [`math\linear\glmc_look`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34675)
- [`math\linear\glmc_look_anyup`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34690)
- [`math\linear\glmc_look_anyup_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34704)
- [`math\linear\glmc_look_anyup_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34718)
- [`math\linear\glmc_look_anyup_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34732)
- [`math\linear\glmc_look_anyup_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34746)
- [`math\linear\glmc_look_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34760)
- [`math\linear\glmc_look_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34775)
- [`math\linear\glmc_look_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34790)
- [`math\linear\glmc_look_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34805)
- [`math\linear\glmc_lookat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34820)
- [`math\linear\glmc_lookat_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34835)
- [`math\linear\glmc_lookat_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34850)
- [`math\linear\glmc_lookat_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34865)
- [`math\linear\glmc_lookat_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34880)
- [`math\linear\glms_look`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44534) — set up view matrix
- [`math\linear\glms_look_anyup`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44548) — set up view matrix
- [`math\linear\glms_look_anyup_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44561) — set up view matrix with a left-hand coordinate system and a clip-space of [-1, 1].


<a id="family-ortho"></a>
### Orthographic projection

| Arguments | Meaning and use |
| --- | --- |
| `left`, `right`, `bottom`, `top`, `nearZ`, `farZ` | Projection-volume bounds and distances to the near/far planes. |
| `aspect` | Vertical field of view in radians and width-to-height ratio. |
| `box`, `padding`, `size` | `box` contains the minimum and maximum AABB corners; `padding` expands its bounds. `size` sets volume size in `_default_s` forms. |
| `dest` | Result matrix or array; `glms_*` returns the corresponding structure by value. |

- [`math\linear\glm_ortho`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25968) — set up orthographic projection matrix
- [`math\linear\glm_ortho_aabb`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25986) — set up orthographic projection matrix using bounding box
- [`math\linear\glm_ortho_aabb_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25999) — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glm_ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26012) — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glm_ortho_aabb_p`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26025) — set up orthographic projection matrix using bounding box
- [`math\linear\glm_ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26039) — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glm_ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26053) — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glm_ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26067) — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glm_ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26081) — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space with depth values from zero to one.
- [`math\linear\glm_ortho_aabb_pz`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26095) — set up orthographic projection matrix using bounding box
- [`math\linear\glm_ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26109) — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glm_ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26123) — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glm_ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26137) — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glm_ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26151) — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space with depth values from zero to one.
- [`math\linear\glm_ortho_aabb_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26165) — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glm_ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26178) — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space with depth values from zero to one.
- [`math\linear\glm_ortho_default`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26191) — set up unit orthographic projection matrix
- [`math\linear\glm_ortho_default_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26204) — set up unit orthographic projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glm_ortho_default_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26217) — set up unit orthographic projection matrix with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glm_ortho_default_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26230) — set up unit orthographic projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glm_ortho_default_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26243) — set up unit orthographic projection matrix with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glm_ortho_default_s`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26256) — set up orthographic projection matrix with given CUBE size
- [`math\linear\glm_ortho_default_s_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26270) — set up orthographic projection matrix with given CUBE size with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glm_ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26284) — set up orthographic projection matrix with given CUBE size with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glm_ortho_default_s_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26298) — set up orthographic projection matrix with given CUBE size with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glm_ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26312) — set up orthographic projection matrix with given CUBE size with a right-hand coordinate system and a clip-space with depth values from zero to one.
- [`math\linear\glm_ortho_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26326) — set up orthographic projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glm_ortho_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26344) — set up orthographic projection matrix with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glm_ortho_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26362) — set up orthographic projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glm_ortho_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26380) — set up orthographic projection matrix with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glmc_ortho`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36317)
- [`math\linear\glmc_ortho_aabb`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36335)
- [`math\linear\glmc_ortho_aabb_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36348)
- [`math\linear\glmc_ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36361)
- [`math\linear\glmc_ortho_aabb_p`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36374)
- [`math\linear\glmc_ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36388)
- [`math\linear\glmc_ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36402)
- [`math\linear\glmc_ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36416)
- [`math\linear\glmc_ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36430)
- [`math\linear\glmc_ortho_aabb_pz`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36444)
- [`math\linear\glmc_ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36458)
- [`math\linear\glmc_ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36472)
- [`math\linear\glmc_ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36486)
- [`math\linear\glmc_ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36500)
- [`math\linear\glmc_ortho_aabb_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36514)
- [`math\linear\glmc_ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36527)
- [`math\linear\glmc_ortho_default`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36540)
- [`math\linear\glmc_ortho_default_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36553)
- [`math\linear\glmc_ortho_default_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36566)
- [`math\linear\glmc_ortho_default_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36579)
- [`math\linear\glmc_ortho_default_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36592)
- [`math\linear\glmc_ortho_default_s`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36605)
- [`math\linear\glmc_ortho_default_s_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36619)
- [`math\linear\glmc_ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36633)
- [`math\linear\glmc_ortho_default_s_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36647)
- [`math\linear\glmc_ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36661)
- [`math\linear\glmc_ortho_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36675)
- [`math\linear\glmc_ortho_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36693)
- [`math\linear\glmc_ortho_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36711)
- [`math\linear\glmc_ortho_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36729)


<a id="family-decompose"></a>
### Parameters of an existing transform

| Arguments | Meaning and use |
| --- | --- |
| `proj` | Existing 4 × 4 projection matrix whose parameters are extracted. |
| `nearZ`, `farZ`, `top`, `bottom`, `left`, `right`, `dest` | Output locations for plane distances or the decomposed parameter array. |
| `fovy` | Vertical field of view in radians when computing plane sizes. |

- [`math\linear\glm_persp_aspect`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26462) — returns aspect ratio of perspective projection
- [`math\linear\glm_persp_aspect_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26474) — returns aspect ratio of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glm_persp_aspect_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26486) — returns aspect ratio of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glm_persp_aspect_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26498) — returns aspect ratio of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glm_persp_aspect_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26510) — returns aspect ratio of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glm_persp_decomp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26522) — decomposes frustum values of perspective projection.
- [`math\linear\glm_persp_decomp_far`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26540) — decomposes far value of perspective projection.
- [`math\linear\glm_persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26553) — decomposes far value of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glm_persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26566) — decomposes far value of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glm_persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26579) — decomposes far value of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glm_persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26592) — decomposes far value of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glm_persp_decomp_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26605) — decomposes frustum values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glm_persp_decomp_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26623) — decomposes frustum values of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glm_persp_decomp_near`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26641) — decomposes near value of perspective projection.
- [`math\linear\glm_persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26654) — decomposes near value of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glm_persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26667) — decomposes near value of perspective projection with angle values with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glm_persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26680) — decomposes near value of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glm_persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26693) — decomposes near value of perspective projection with angle values with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glm_persp_decomp_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26706) — decomposes frustum values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glm_persp_decomp_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26724) — decomposes frustum values of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glm_persp_decomp_x`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26742) — decomposes left and right values of perspective projection. x stands for x axis (left / right axis)
- [`math\linear\glm_persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26756) — decomposes left and right values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. x stands for x axis (left / right axis)
- [`math\linear\glm_persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26770) — decomposes left and right values of perspective projection (ZO). x stands for x axis (left / right axis)
- [`math\linear\glm_persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26784) — decomposes left and right values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. x stands for x axis (left / right axis)
- [`math\linear\glm_persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26798) — decomposes left and right values of perspective projection (ZO). x stands for x axis (left / right axis)
- [`math\linear\glm_persp_decomp_y`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26812) — decomposes top and bottom values of perspective projection. y stands for y axis (top / bottom axis)
- [`math\linear\glm_persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26826) — decomposes top and bottom values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. y stands for y axis (top / bottom axis)
- [`math\linear\glm_persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26840) — decomposes top and bottom values of perspective projection with angle values with a left-hand coordinate system and a clip-space of [0, 1]. y stands for y axis (top / bottom axis)
- [`math\linear\glm_persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26854) — decomposes top and bottom values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. y stands for y axis (top / bottom axis)
- [`math\linear\glm_persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26868) — decomposes top and bottom values of perspective projection with angle values with a right-hand coordinate system and a clip-space of [0, 1]. y stands for y axis (top / bottom axis)
- [`math\linear\glm_persp_decomp_z`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26882) — decomposes near and far values of perspective projection. z stands for z axis (near / far axis)
- [`math\linear\glm_persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26896) — decomposes near and far values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. z stands for z axis (near / far axis)
- [`math\linear\glm_persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26910) — decomposes near and far values of perspective projection with angle values with a left-hand coordinate system and a clip-space of [0, 1]. z stands for z axis (near / far axis)
- [`math\linear\glm_persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26924) — decomposes near and far values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. z stands for z axis (near / far axis)
- [`math\linear\glm_persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26938) — decomposes near and far values of perspective projection with angle values with a right-hand coordinate system and a clip-space of [0, 1]. z stands for z axis (near / far axis)
- [`math\linear\glm_persp_decompv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26952) — decomposes frustum values of perspective projection. this makes easy to get all values at once
- [`math\linear\glm_persp_decompv_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26965) — decomposes frustum values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. this makes easy to get all values at once
- [`math\linear\glm_persp_decompv_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26978) — decomposes frustum values of perspective projection with a left-hand coordinate system and a clip-space of [0, 1]. this makes easy to get all values at once
- [`math\linear\glm_persp_decompv_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26991) — decomposes frustum values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. this makes easy to get all values at once
- [`math\linear\glm_persp_decompv_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27004) — decomposes frustum values of perspective projection with a right-hand coordinate system and a clip-space of [0, 1]. this makes easy to get all values at once
- [`math\linear\glm_persp_fovy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27017) — returns field of view angle along the Y-axis (in radians)
- [`math\linear\glm_persp_fovy_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27029) — returns field of view angle along the Y-axis (in radians) with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glm_persp_fovy_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27041) — returns field of view angle along the Y-axis (in radians) with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glm_persp_fovy_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27053) — returns field of view angle along the Y-axis (in radians) with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glm_persp_fovy_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27065) — returns field of view angle along the Y-axis (in radians) with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glm_persp_sizes`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27142) — returns sizes of near and far planes of perspective projection
- [`math\linear\glm_persp_sizes_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27156) — returns sizes of near and far planes of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glm_persp_sizes_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27170) — returns sizes of near and far planes of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glm_persp_sizes_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27184) — returns sizes of near and far planes of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glm_persp_sizes_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27198) — returns sizes of near and far planes of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glmc_persp_aspect`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36783)
- [`math\linear\glmc_persp_aspect_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36795)
- [`math\linear\glmc_persp_aspect_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36807)
- [`math\linear\glmc_persp_aspect_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36819)
- [`math\linear\glmc_persp_aspect_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36831)
- [`math\linear\glmc_persp_decomp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36843)
- [`math\linear\glmc_persp_decomp_far`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36861)
- [`math\linear\glmc_persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36874)
- [`math\linear\glmc_persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36887)
- [`math\linear\glmc_persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36900)
- [`math\linear\glmc_persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36913)
- [`math\linear\glmc_persp_decomp_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36926)
- [`math\linear\glmc_persp_decomp_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36944)
- [`math\linear\glmc_persp_decomp_near`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36962)
- [`math\linear\glmc_persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36975)
- [`math\linear\glmc_persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36988)
- [`math\linear\glmc_persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37001)
- [`math\linear\glmc_persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37014)
- [`math\linear\glmc_persp_decomp_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37027)
- [`math\linear\glmc_persp_decomp_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37045)
- [`math\linear\glmc_persp_decomp_x`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37063)
- [`math\linear\glmc_persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37077)
- [`math\linear\glmc_persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37091)
- [`math\linear\glmc_persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37105)
- [`math\linear\glmc_persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37119)
- [`math\linear\glmc_persp_decomp_y`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37133)
- [`math\linear\glmc_persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37147)
- [`math\linear\glmc_persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37161)
- [`math\linear\glmc_persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37175)
- [`math\linear\glmc_persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37189)
- [`math\linear\glmc_persp_decomp_z`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37203)
- [`math\linear\glmc_persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37217)
- [`math\linear\glmc_persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37231)
- [`math\linear\glmc_persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37245)
- [`math\linear\glmc_persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37259)
- [`math\linear\glmc_persp_decompv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37273)
- [`math\linear\glmc_persp_decompv_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37286)
- [`math\linear\glmc_persp_decompv_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37299)
- [`math\linear\glmc_persp_decompv_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37312)
- [`math\linear\glmc_persp_decompv_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37325)
- [`math\linear\glmc_persp_fovy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37338)
- [`math\linear\glmc_persp_fovy_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37350)
- [`math\linear\glmc_persp_fovy_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37362)
- [`math\linear\glmc_persp_fovy_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37374)
- [`math\linear\glmc_persp_fovy_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37386)
- [`math\linear\glmc_persp_sizes`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37463)
- [`math\linear\glmc_persp_sizes_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37477)
- [`math\linear\glmc_persp_sizes_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37491)
- [`math\linear\glmc_persp_sizes_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37505)
- [`math\linear\glmc_persp_sizes_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37519)


<a id="family-project"></a>
### Coordinate conversion

| Arguments | Meaning and use |
| --- | --- |
| `pos`, `v` | Three-component point: object coordinates for `project`, window coordinates for `unproject`. |
| `m`, `invMat` | 4 × 4 transform; `invMat` is already inverted. |
| `vp` | Viewport `[x, y, width, height]`. |
| `dest` | Transformed coordinates; `glms_*` returns them by value. |

- [`math\linear\glm_project`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27601) — map object coordinates to window coordinates
- [`math\linear\glm_project_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27616) — map object coordinates to window coordinates
- [`math\linear\glm_project_z`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27631) — map object's z coordinate to window coordinates
- [`math\linear\glm_project_z_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27644) — map object's z coordinate to window coordinates
- [`math\linear\glm_project_z_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27657) — map object's z coordinate to window coordinates
- [`math\linear\glm_project_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27670) — map object coordinates to window coordinates
- [`math\linear\glm_unproject`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29105) — Map the specified viewport coordinates into the specified space. The matrix must contain the projection matrix.
- [`math\linear\glm_unprojecti`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29120) — Map the specified viewport coordinates into the specified space. The matrix must contain the projection matrix.
- [`math\linear\glm_unprojecti_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29135) — Map the specified viewport coordinates into the specified space. The matrix must contain the projection matrix.
- [`math\linear\glm_unprojecti_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29150) — Map the specified viewport coordinates into the specified space. The matrix must contain the projection matrix.
- [`math\linear\glmc_project`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37746)
- [`math\linear\glmc_project_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37761)
- [`math\linear\glmc_project_z`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37776)
- [`math\linear\glmc_project_z_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37789)
- [`math\linear\glmc_project_z_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37802)
- [`math\linear\glmc_project_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37815)
- [`math\linear\glmc_unproject`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39056)
- [`math\linear\glmc_unprojecti`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39071)
- [`math\linear\glmc_unprojecti_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39086)
- [`math\linear\glmc_unprojecti_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39101)


[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
