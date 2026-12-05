# Cameras and projections — 1

Cameras and projections — the cglm library.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\linear`.

A view matrix defines the camera placement; a projection matrix maps camera space to clip space. The `lh` and `rh` suffixes select left- and right-handed coordinates; `zo` and `no` select depth ranges `[0, 1]` and `[-1, 1]`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8117) | Vectors, matrices, quaternions and graphics transforms. |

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

- [`math\linear\aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L14321) — check if AABB intersects with frustum planes
- [`math\linear\frustum`](../../docs/core_catalog/bindings/math.lm2#L8788) — set up perspective projection matrix
- [`math\linear\frustum_box`](../../docs/core_catalog/bindings/math.lm2#L9936) — finds bounding box of frustum relative to given matrix e.g. view mat
- [`math\linear\frustum_center`](../../docs/core_catalog/bindings/math.lm2#L9879) — finds center of view frustum
- [`math\linear\frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L12307) — extracts view frustum corners using clip-space coordinates
- [`math\linear\frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L9509) — finds planes corners which is between near and far planes (parallel)
- [`math\linear\frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L8793) — set up perspective peprojection matrix with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L8798) — set up perspective peprojection matrix with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L12328) — extracts view frustum planes
- [`math\linear\frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L8803) — set up perspective peprojection matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L8808) — set up perspective peprojection matrix with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\persp_move_far`](../../docs/core_catalog/bindings/math.lm2#L10560) — extend perspective projection matrix's far distance
- [`math\linear\persp_move_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L10565) — extend perspective projection matrix's far distance with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\persp_move_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L10570) — extend perspective projection matrix's far distance with a left-hand coordinate system and a clip-space with depth values from zero to one.
- [`math\linear\persp_move_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L10575) — extend perspective projection matrix's far distance with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\persp_move_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L10580) — extend perspective projection matrix's far distance with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\perspective`](../../docs/core_catalog/bindings/math.lm2#L8963) — set up perspective projection matrix
- [`math\linear\perspective_default`](../../docs/core_catalog/bindings/math.lm2#L9214) — set up perspective projection matrix with default near/far and angle values
- [`math\linear\perspective_default_infinite`](../../docs/core_catalog/bindings/math.lm2#L9219) — set up infinite perspective projection matrix with default near and angle values
- [`math\linear\perspective_default_infinite_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9224) — set up infinite perspective projection matrix with default near and angle values with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\perspective_default_infinite_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9229) — set up infinite perspective projection matrix with default near and angle values with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\perspective_default_infinite_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9234) — set up infinite perspective projection matrix with default near and angle values with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\perspective_default_infinite_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9239) — set up infinite perspective projection matrix with default near and angle values with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\perspective_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9244) — set up perspective projection matrix with default near/far and angle values with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\perspective_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9249) — set up perspective projection matrix with default near/far and angle values with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\perspective_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9254) — set up perspective projection matrix with default near/far and angle values with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\perspective_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9259) — set up perspective projection matrix with default near/far and angle values with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\perspective_infinite`](../../docs/core_catalog/bindings/math.lm2#L9002) — set up perspective projection matrix with infinite far plane
- [`math\linear\perspective_infinite_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9007) — set up infinite perspective projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\perspective_infinite_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9012) — set up infinite perspective projection matrix with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\perspective_infinite_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9017) — set up infinite perspective projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\perspective_infinite_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9022) — set up infinite perspective projection matrix with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\perspective_lh_no`](../../docs/core_catalog/bindings/math.lm2#L8968) — set up perspective projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\perspective_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L8973) — set up perspective projection matrix with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\perspective_resize`](../../docs/core_catalog/bindings/math.lm2#L9295) — resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized
- [`math\linear\perspective_resize_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9300) — resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport resized with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\perspective_resize_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9305) — resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized
- [`math\linear\perspective_resize_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9310) — resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport resized with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\perspective_resize_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9315) — resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport resized with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\perspective_rh_no`](../../docs/core_catalog/bindings/math.lm2#L8978) — set up perspective projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\perspective_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L8983) — set up perspective projection matrix with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glmc_aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L14326)
- [`math\linear\glmc_frustum`](../../docs/core_catalog/bindings/math.lm2#L8813)
- [`math\linear\glmc_frustum_box`](../../docs/core_catalog/bindings/math.lm2#L9941)
- [`math\linear\glmc_frustum_center`](../../docs/core_catalog/bindings/math.lm2#L9884)
- [`math\linear\glmc_frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L12312)
- [`math\linear\glmc_frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L9514)
- [`math\linear\glmc_frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L8818)
- [`math\linear\glmc_frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L8823)
- [`math\linear\glmc_frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L12333)
- [`math\linear\glmc_frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L8828)
- [`math\linear\glmc_frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L8833)
- [`math\linear\glmc_persp_move_far`](../../docs/core_catalog/bindings/math.lm2#L10510)
- [`math\linear\glmc_persp_move_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L10515)
- [`math\linear\glmc_persp_move_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L10520)
- [`math\linear\glmc_persp_move_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L10525)
- [`math\linear\glmc_persp_move_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L10530)
- [`math\linear\glmc_perspective`](../../docs/core_catalog/bindings/math.lm2#L8958)
- [`math\linear\glmc_perspective_default`](../../docs/core_catalog/bindings/math.lm2#L9179)
- [`math\linear\glmc_perspective_default_infinite`](../../docs/core_catalog/bindings/math.lm2#L9184)
- [`math\linear\glmc_perspective_infinite`](../../docs/core_catalog/bindings/math.lm2#L8997)
- [`math\linear\glmc_perspective_lh_no`](../../docs/core_catalog/bindings/math.lm2#L8929)
- [`math\linear\glmc_perspective_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L8934)
- [`math\linear\glmc_perspective_resize`](../../docs/core_catalog/bindings/math.lm2#L9270)
- [`math\linear\glmc_perspective_resize_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9275)
- [`math\linear\glmc_perspective_resize_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9280)
- [`math\linear\glmc_perspective_resize_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9285)
- [`math\linear\glmc_perspective_resize_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9290)
- [`math\linear\glmc_perspective_rh_no`](../../docs/core_catalog/bindings/math.lm2#L8939)
- [`math\linear\glmc_perspective_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L8944)
- [`math\linear\glms_aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L14331)
- [`math\linear\glms_frustum`](../../docs/core_catalog/bindings/math.lm2#L8368) — set up perspective peprojection matrix
- [`math\linear\glms_frustum_box`](../../docs/core_catalog/bindings/math.lm2#L9946) — finds bounding box of frustum relative to given matrix e.g. view mat
- [`math\linear\glms_frustum_center`](../../docs/core_catalog/bindings/math.lm2#L14341) — finds center of view frustum
- [`math\linear\glms_frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L12317) — extracts view frustum corners using clip-space coordinates
- [`math\linear\glms_frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L9519) — finds planes corners which is between near and far planes (parallel)
- [`math\linear\glms_frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L8373) — set up perspective peprojection matrix with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L8378) — set up perspective peprojection matrix with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L12338) — extracts view frustum planes
- [`math\linear\glms_frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L8383) — set up perspective peprojection matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L8388) — set up perspective peprojection matrix with a right-hand coordinate system and a clip-space of [0, 1].


<a id="family-view"></a>
### Camera placement and view matrix

| Arguments | Meaning and use |
| --- | --- |
| `eye`, `center` | Camera position and target point: two three-component vectors. |
| `dir`, `up` | Viewing direction instead of a target point, and the up direction. |
| `dest` | 4 × 4 view matrix; `glms_*` returns it by value. |

- [`math\linear\look`](../../docs/core_catalog/bindings/math.lm2#L17383) — set up view matrix
- [`math\linear\look_anyup`](../../docs/core_catalog/bindings/math.lm2#L17283) — set up view matrix
- [`math\linear\look_anyup_lh`](../../docs/core_catalog/bindings/math.lm2#L17288) — set up view matrix with left handed coordinate system
- [`math\linear\look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17293) — set up view matrix with left handed coordinate system.
- [`math\linear\look_anyup_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17298) — set up view matrix with left handed coordinate system.
- [`math\linear\look_anyup_rh`](../../docs/core_catalog/bindings/math.lm2#L17303) — set up view matrix with right handed coordinate system.
- [`math\linear\look_anyup_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17308) — set up view matrix with right handed coordinate system.
- [`math\linear\look_anyup_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17313) — set up view matrix with right handed coordinate system.
- [`math\linear\look_lh`](../../docs/core_catalog/bindings/math.lm2#L17388) — set up view matrix with left handed coordinate system
- [`math\linear\look_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17393) — set up view matrix with left handed coordinate system.
- [`math\linear\look_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17398) — set up view matrix with left handed coordinate system.
- [`math\linear\look_rh`](../../docs/core_catalog/bindings/math.lm2#L17403) — set up view matrix with right handed coordinate system.
- [`math\linear\look_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17408) — set up view matrix with right handed coordinate system.
- [`math\linear\look_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17413) — set up view matrix with right handed coordinate system.
- [`math\linear\lookat`](../../docs/core_catalog/bindings/math.lm2#L17185) — set up view matrix
- [`math\linear\lookat_lh`](../../docs/core_catalog/bindings/math.lm2#L17190) — set up view matrix (LH)
- [`math\linear\lookat_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17195) — set up view matrix with left handed coordinate system.
- [`math\linear\lookat_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17200) — set up view matrix with left handed coordinate system.
- [`math\linear\lookat_rh`](../../docs/core_catalog/bindings/math.lm2#L17205) — set up view matrix with right handed coordinate system.
- [`math\linear\lookat_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17210) — set up view matrix with right handed coordinate system.
- [`math\linear\lookat_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17215) — set up view matrix with right handed coordinate system.
- [`math\linear\glmc_look`](../../docs/core_catalog/bindings/math.lm2#L17358)
- [`math\linear\glmc_look_anyup`](../../docs/core_catalog/bindings/math.lm2#L17258)
- [`math\linear\glmc_look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17263)
- [`math\linear\glmc_look_anyup_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17268)
- [`math\linear\glmc_look_anyup_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17273)
- [`math\linear\glmc_look_anyup_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17278)
- [`math\linear\glmc_look_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17363)
- [`math\linear\glmc_look_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17368)
- [`math\linear\glmc_look_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17373)
- [`math\linear\glmc_look_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17378)
- [`math\linear\glmc_lookat`](../../docs/core_catalog/bindings/math.lm2#L17160)
- [`math\linear\glmc_lookat_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17165)
- [`math\linear\glmc_lookat_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17170)
- [`math\linear\glmc_lookat_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17175)
- [`math\linear\glmc_lookat_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17180)
- [`math\linear\glms_look`](../../docs/core_catalog/bindings/math.lm2#L17325) — set up view matrix
- [`math\linear\glms_look_anyup`](../../docs/core_catalog/bindings/math.lm2#L17226) — set up view matrix
- [`math\linear\glms_look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17231) — set up view matrix with a left-hand coordinate system and a clip-space of [-1, 1].


<a id="family-ortho"></a>
### Orthographic projection

| Arguments | Meaning and use |
| --- | --- |
| `left`, `right`, `bottom`, `top`, `nearZ`, `farZ` | Projection-volume bounds and distances to the near/far planes. |
| `aspect` | Vertical field of view in radians and width-to-height ratio. |
| `box`, `padding`, `size` | `box` contains the minimum and maximum AABB corners; `padding` expands its bounds. `size` sets volume size in `_default_s` forms. |
| `dest` | Result matrix or array; `glms_*` returns the corresponding structure by value. |

- [`math\linear\ortho`](../../docs/core_catalog/bindings/math.lm2#L8863) — set up orthographic projection matrix
- [`math\linear\ortho_aabb`](../../docs/core_catalog/bindings/math.lm2#L9806) — set up orthographic projection matrix using bounding box
- [`math\linear\ortho_aabb_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9811) — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9816) — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\ortho_aabb_p`](../../docs/core_catalog/bindings/math.lm2#L9582) — set up orthographic projection matrix using bounding box
- [`math\linear\ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9587) — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9592) — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9597) — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9602) — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space with depth values from zero to one.
- [`math\linear\ortho_aabb_pz`](../../docs/core_catalog/bindings/math.lm2#L9607) — set up orthographic projection matrix using bounding box
- [`math\linear\ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9612) — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9617) — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9622) — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9627) — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space with depth values from zero to one.
- [`math\linear\ortho_aabb_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9821) — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9826) — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space with depth values from zero to one.
- [`math\linear\ortho_default`](../../docs/core_catalog/bindings/math.lm2#L9189) — set up unit orthographic projection matrix
- [`math\linear\ortho_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9194) — set up unit orthographic projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\ortho_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9199) — set up unit orthographic projection matrix with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\ortho_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9204) — set up unit orthographic projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\ortho_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9209) — set up unit orthographic projection matrix with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\ortho_default_s`](../../docs/core_catalog/bindings/math.lm2#L9060) — set up orthographic projection matrix with given CUBE size
- [`math\linear\ortho_default_s_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9065) — set up orthographic projection matrix with given CUBE size with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9070) — set up orthographic projection matrix with given CUBE size with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\ortho_default_s_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9075) — set up orthographic projection matrix with given CUBE size with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9080) — set up orthographic projection matrix with given CUBE size with a right-hand coordinate system and a clip-space with depth values from zero to one.
- [`math\linear\ortho_lh_no`](../../docs/core_catalog/bindings/math.lm2#L8868) — set up orthographic projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\ortho_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L8873) — set up orthographic projection matrix with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\ortho_rh_no`](../../docs/core_catalog/bindings/math.lm2#L8878) — set up orthographic projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\ortho_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L8883) — set up orthographic projection matrix with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glmc_ortho`](../../docs/core_catalog/bindings/math.lm2#L8838)
- [`math\linear\glmc_ortho_aabb`](../../docs/core_catalog/bindings/math.lm2#L9781)
- [`math\linear\glmc_ortho_aabb_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9786)
- [`math\linear\glmc_ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9791)
- [`math\linear\glmc_ortho_aabb_p`](../../docs/core_catalog/bindings/math.lm2#L9532)
- [`math\linear\glmc_ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9537)
- [`math\linear\glmc_ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9542)
- [`math\linear\glmc_ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9547)
- [`math\linear\glmc_ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9552)
- [`math\linear\glmc_ortho_aabb_pz`](../../docs/core_catalog/bindings/math.lm2#L9557)
- [`math\linear\glmc_ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9562)
- [`math\linear\glmc_ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9567)
- [`math\linear\glmc_ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9572)
- [`math\linear\glmc_ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9577)
- [`math\linear\glmc_ortho_aabb_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9796)
- [`math\linear\glmc_ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9801)
- [`math\linear\glmc_ortho_default`](../../docs/core_catalog/bindings/math.lm2#L9154)
- [`math\linear\glmc_ortho_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9159)
- [`math\linear\glmc_ortho_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9164)
- [`math\linear\glmc_ortho_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9169)
- [`math\linear\glmc_ortho_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9174)
- [`math\linear\glmc_ortho_default_s`](../../docs/core_catalog/bindings/math.lm2#L9035)
- [`math\linear\glmc_ortho_default_s_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9040)
- [`math\linear\glmc_ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9045)
- [`math\linear\glmc_ortho_default_s_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9050)
- [`math\linear\glmc_ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9055)
- [`math\linear\glmc_ortho_lh_no`](../../docs/core_catalog/bindings/math.lm2#L8843)
- [`math\linear\glmc_ortho_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L8848)
- [`math\linear\glmc_ortho_rh_no`](../../docs/core_catalog/bindings/math.lm2#L8853)
- [`math\linear\glmc_ortho_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L8858)


<a id="family-decompose"></a>
### Parameters of an existing transform

| Arguments | Meaning and use |
| --- | --- |
| `proj` | Existing 4 × 4 projection matrix whose parameters are extracted. |
| `nearZ`, `farZ`, `top`, `bottom`, `left`, `right`, `dest` | Output locations for plane distances or the decomposed parameter array. |
| `fovy` | Vertical field of view in radians when computing plane sizes. |

- [`math\linear\persp_aspect`](../../docs/core_catalog/bindings/math.lm2#L19183) — returns aspect ratio of perspective projection
- [`math\linear\persp_aspect_lh_no`](../../docs/core_catalog/bindings/math.lm2#L19188) — returns aspect ratio of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\persp_aspect_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L19193) — returns aspect ratio of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\persp_aspect_rh_no`](../../docs/core_catalog/bindings/math.lm2#L19198) — returns aspect ratio of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\persp_aspect_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L19203) — returns aspect ratio of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\persp_decomp`](../../docs/core_catalog/bindings/math.lm2#L13297) — decomposes frustum values of perspective projection.
- [`math\linear\persp_decomp_far`](../../docs/core_catalog/bindings/math.lm2#L13038) — decomposes far value of perspective projection.
- [`math\linear\persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13043) — decomposes far value of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13048) — decomposes far value of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13053) — decomposes far value of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13058) — decomposes far value of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\persp_decomp_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13302) — decomposes frustum values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\persp_decomp_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13307) — decomposes frustum values of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\persp_decomp_near`](../../docs/core_catalog/bindings/math.lm2#L13119) — decomposes near value of perspective projection.
- [`math\linear\persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13124) — decomposes near value of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13129) — decomposes near value of perspective projection with angle values with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13134) — decomposes near value of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13139) — decomposes near value of perspective projection with angle values with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\persp_decomp_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13312) — decomposes frustum values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\persp_decomp_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13317) — decomposes frustum values of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\persp_decomp_x`](../../docs/core_catalog/bindings/math.lm2#L13406) — decomposes left and right values of perspective projection. x stands for x axis (left / right axis)
- [`math\linear\persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13411) — decomposes left and right values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. x stands for x axis (left / right axis)
- [`math\linear\persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13416) — decomposes left and right values of perspective projection (ZO). x stands for x axis (left / right axis)
- [`math\linear\persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13421) — decomposes left and right values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. x stands for x axis (left / right axis)
- [`math\linear\persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13426) — decomposes left and right values of perspective projection (ZO). x stands for x axis (left / right axis)
- [`math\linear\persp_decomp_y`](../../docs/core_catalog/bindings/math.lm2#L13570) — decomposes top and bottom values of perspective projection. y stands for y axis (top / bottom axis)
- [`math\linear\persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13575) — decomposes top and bottom values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. y stands for y axis (top / bottom axis)
- [`math\linear\persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13580) — decomposes top and bottom values of perspective projection with angle values with a left-hand coordinate system and a clip-space of [0, 1]. y stands for y axis (top / bottom axis)
- [`math\linear\persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13585) — decomposes top and bottom values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. y stands for y axis (top / bottom axis)
- [`math\linear\persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13590) — decomposes top and bottom values of perspective projection with angle values with a right-hand coordinate system and a clip-space of [0, 1]. y stands for y axis (top / bottom axis)
- [`math\linear\persp_decomp_z`](../../docs/core_catalog/bindings/math.lm2#L13488) — decomposes near and far values of perspective projection. z stands for z axis (near / far axis)
- [`math\linear\persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13493) — decomposes near and far values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. z stands for z axis (near / far axis)
- [`math\linear\persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13498) — decomposes near and far values of perspective projection with angle values with a left-hand coordinate system and a clip-space of [0, 1]. z stands for z axis (near / far axis)
- [`math\linear\persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13503) — decomposes near and far values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. z stands for z axis (near / far axis)
- [`math\linear\persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13508) — decomposes near and far values of perspective projection with angle values with a right-hand coordinate system and a clip-space of [0, 1]. z stands for z axis (near / far axis)
- [`math\linear\persp_decompv`](../../docs/core_catalog/bindings/math.lm2#L12399) — decomposes frustum values of perspective projection. this makes easy to get all values at once
- [`math\linear\persp_decompv_lh_no`](../../docs/core_catalog/bindings/math.lm2#L12404) — decomposes frustum values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. this makes easy to get all values at once
- [`math\linear\persp_decompv_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L12409) — decomposes frustum values of perspective projection with a left-hand coordinate system and a clip-space of [0, 1]. this makes easy to get all values at once
- [`math\linear\persp_decompv_rh_no`](../../docs/core_catalog/bindings/math.lm2#L12414) — decomposes frustum values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. this makes easy to get all values at once
- [`math\linear\persp_decompv_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L12419) — decomposes frustum values of perspective projection with a right-hand coordinate system and a clip-space of [0, 1]. this makes easy to get all values at once
- [`math\linear\persp_fovy`](../../docs/core_catalog/bindings/math.lm2#L19208) — returns field of view angle along the Y-axis (in radians)
- [`math\linear\persp_fovy_lh_no`](../../docs/core_catalog/bindings/math.lm2#L19213) — returns field of view angle along the Y-axis (in radians) with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\persp_fovy_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L19218) — returns field of view angle along the Y-axis (in radians) with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\persp_fovy_rh_no`](../../docs/core_catalog/bindings/math.lm2#L19223) — returns field of view angle along the Y-axis (in radians) with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\persp_fovy_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L19228) — returns field of view angle along the Y-axis (in radians) with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\persp_sizes`](../../docs/core_catalog/bindings/math.lm2#L11269) — returns sizes of near and far planes of perspective projection
- [`math\linear\persp_sizes_lh_no`](../../docs/core_catalog/bindings/math.lm2#L11274) — returns sizes of near and far planes of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\persp_sizes_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L11279) — returns sizes of near and far planes of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\persp_sizes_rh_no`](../../docs/core_catalog/bindings/math.lm2#L11284) — returns sizes of near and far planes of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\persp_sizes_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L11289) — returns sizes of near and far planes of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glmc_persp_aspect`](../../docs/core_catalog/bindings/math.lm2#L19083)
- [`math\linear\glmc_persp_aspect_lh_no`](../../docs/core_catalog/bindings/math.lm2#L19088)
- [`math\linear\glmc_persp_aspect_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L19093)
- [`math\linear\glmc_persp_aspect_rh_no`](../../docs/core_catalog/bindings/math.lm2#L19098)
- [`math\linear\glmc_persp_aspect_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L19103)
- [`math\linear\glmc_persp_decomp`](../../docs/core_catalog/bindings/math.lm2#L13247)
- [`math\linear\glmc_persp_decomp_far`](../../docs/core_catalog/bindings/math.lm2#L12988)
- [`math\linear\glmc_persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L12993)
- [`math\linear\glmc_persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L12998)
- [`math\linear\glmc_persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13003)
- [`math\linear\glmc_persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13008)
- [`math\linear\glmc_persp_decomp_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13252)
- [`math\linear\glmc_persp_decomp_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13257)
- [`math\linear\glmc_persp_decomp_near`](../../docs/core_catalog/bindings/math.lm2#L13069)
- [`math\linear\glmc_persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13074)
- [`math\linear\glmc_persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13079)
- [`math\linear\glmc_persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13084)
- [`math\linear\glmc_persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13089)
- [`math\linear\glmc_persp_decomp_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13262)
- [`math\linear\glmc_persp_decomp_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13267)
- [`math\linear\glmc_persp_decomp_x`](../../docs/core_catalog/bindings/math.lm2#L13356)
- [`math\linear\glmc_persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13361)
- [`math\linear\glmc_persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13366)
- [`math\linear\glmc_persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13371)
- [`math\linear\glmc_persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13376)
- [`math\linear\glmc_persp_decomp_y`](../../docs/core_catalog/bindings/math.lm2#L13520)
- [`math\linear\glmc_persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13525)
- [`math\linear\glmc_persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13530)
- [`math\linear\glmc_persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13535)
- [`math\linear\glmc_persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13540)
- [`math\linear\glmc_persp_decomp_z`](../../docs/core_catalog/bindings/math.lm2#L13438)
- [`math\linear\glmc_persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13443)
- [`math\linear\glmc_persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13448)
- [`math\linear\glmc_persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13453)
- [`math\linear\glmc_persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13458)
- [`math\linear\glmc_persp_decompv`](../../docs/core_catalog/bindings/math.lm2#L12349)
- [`math\linear\glmc_persp_decompv_lh_no`](../../docs/core_catalog/bindings/math.lm2#L12354)
- [`math\linear\glmc_persp_decompv_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L12359)
- [`math\linear\glmc_persp_decompv_rh_no`](../../docs/core_catalog/bindings/math.lm2#L12364)
- [`math\linear\glmc_persp_decompv_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L12369)
- [`math\linear\glmc_persp_fovy`](../../docs/core_catalog/bindings/math.lm2#L19108)
- [`math\linear\glmc_persp_fovy_lh_no`](../../docs/core_catalog/bindings/math.lm2#L19113)
- [`math\linear\glmc_persp_fovy_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L19118)
- [`math\linear\glmc_persp_fovy_rh_no`](../../docs/core_catalog/bindings/math.lm2#L19123)
- [`math\linear\glmc_persp_fovy_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L19128)
- [`math\linear\glmc_persp_sizes`](../../docs/core_catalog/bindings/math.lm2#L11244)
- [`math\linear\glmc_persp_sizes_lh_no`](../../docs/core_catalog/bindings/math.lm2#L11249)
- [`math\linear\glmc_persp_sizes_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L11254)
- [`math\linear\glmc_persp_sizes_rh_no`](../../docs/core_catalog/bindings/math.lm2#L11259)
- [`math\linear\glmc_persp_sizes_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L11264)


<a id="family-project"></a>
### Coordinate conversion

| Arguments | Meaning and use |
| --- | --- |
| `pos`, `v` | Three-component point: object coordinates for `project`, window coordinates for `unproject`. |
| `m`, `invMat` | 4 × 4 transform; `invMat` is already inverted. |
| `vp` | Viewport `[x, y, width, height]`. |
| `dest` | Transformed coordinates; `glms_*` returns them by value. |

- [`math\linear\project`](../../docs/core_catalog/bindings/math.lm2#L19058) — map object coordinates to window coordinates
- [`math\linear\project_no`](../../docs/core_catalog/bindings/math.lm2#L19063) — map object coordinates to window coordinates
- [`math\linear\project_z`](../../docs/core_catalog/bindings/math.lm2#L20971) — map object's z coordinate to window coordinates
- [`math\linear\project_z_no`](../../docs/core_catalog/bindings/math.lm2#L20976) — map object's z coordinate to window coordinates
- [`math\linear\project_z_zo`](../../docs/core_catalog/bindings/math.lm2#L20981) — map object's z coordinate to window coordinates
- [`math\linear\project_zo`](../../docs/core_catalog/bindings/math.lm2#L19068) — map object coordinates to window coordinates
- [`math\linear\unproject`](../../docs/core_catalog/bindings/math.lm2#L19073) — Map the specified viewport coordinates into the specified space. The matrix must contain the projection matrix.
- [`math\linear\unprojecti`](../../docs/core_catalog/bindings/math.lm2#L18967) — Map the specified viewport coordinates into the specified space. The matrix must contain the projection matrix.
- [`math\linear\unprojecti_no`](../../docs/core_catalog/bindings/math.lm2#L18972) — Map the specified viewport coordinates into the specified space. The matrix must contain the projection matrix.
- [`math\linear\unprojecti_zo`](../../docs/core_catalog/bindings/math.lm2#L18977) — Map the specified viewport coordinates into the specified space. The matrix must contain the projection matrix.
- [`math\linear\glmc_project`](../../docs/core_catalog/bindings/math.lm2#L19038)
- [`math\linear\glmc_project_no`](../../docs/core_catalog/bindings/math.lm2#L19043)
- [`math\linear\glmc_project_z`](../../docs/core_catalog/bindings/math.lm2#L18988)
- [`math\linear\glmc_project_z_no`](../../docs/core_catalog/bindings/math.lm2#L18993)
- [`math\linear\glmc_project_z_zo`](../../docs/core_catalog/bindings/math.lm2#L18998)
- [`math\linear\glmc_project_zo`](../../docs/core_catalog/bindings/math.lm2#L19048)
- [`math\linear\glmc_unproject`](../../docs/core_catalog/bindings/math.lm2#L19053)
- [`math\linear\glmc_unprojecti`](../../docs/core_catalog/bindings/math.lm2#L18952)
- [`math\linear\glmc_unprojecti_no`](../../docs/core_catalog/bindings/math.lm2#L18957)
- [`math\linear\glmc_unprojecti_zo`](../../docs/core_catalog/bindings/math.lm2#L18962)


[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
