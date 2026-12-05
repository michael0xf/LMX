# Cameras and projections — 1

Cameras and projections — the cglm library.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\linear`.

A view matrix defines the camera placement; a projection matrix maps camera space to clip space. The `lh` and `rh` suffixes select left- and right-handed coordinates; `zo` and `no` select depth ranges `[0, 1]` and `[-1, 1]`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L9029) | Vectors, matrices, quaternions and graphics transforms. |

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

- [`math\linear\aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L47792) — check if AABB intersects with frustum planes
- [`math\linear\frustum`](../../docs/core_catalog/bindings/math.lm2#L47877) — set up perspective projection matrix
- [`math\linear\frustum_box`](../../docs/core_catalog/bindings/math.lm2#L47878) — finds bounding box of frustum relative to given matrix e.g. view mat
- [`math\linear\frustum_center`](../../docs/core_catalog/bindings/math.lm2#L47879) — finds center of view frustum
- [`math\linear\frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L47880) — extracts view frustum corners using clip-space coordinates
- [`math\linear\frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L47881) — finds planes corners which is between near and far planes (parallel)
- [`math\linear\frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L47882) — set up perspective peprojection matrix with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L47883) — set up perspective peprojection matrix with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L47884) — extracts view frustum planes
- [`math\linear\frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L47885) — set up perspective peprojection matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L47886) — set up perspective peprojection matrix with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\persp_move_far`](../../docs/core_catalog/bindings/math.lm2#L49759) — extend perspective projection matrix's far distance
- [`math\linear\persp_move_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49760) — extend perspective projection matrix's far distance with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\persp_move_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49761) — extend perspective projection matrix's far distance with a left-hand coordinate system and a clip-space with depth values from zero to one.
- [`math\linear\persp_move_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49762) — extend perspective projection matrix's far distance with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\persp_move_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49763) — extend perspective projection matrix's far distance with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\perspective`](../../docs/core_catalog/bindings/math.lm2#L49769) — set up perspective projection matrix
- [`math\linear\perspective_default`](../../docs/core_catalog/bindings/math.lm2#L49770) — set up perspective projection matrix with default near/far and angle values
- [`math\linear\perspective_default_infinite`](../../docs/core_catalog/bindings/math.lm2#L49771) — set up infinite perspective projection matrix with default near and angle values
- [`math\linear\perspective_default_infinite_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49772) — set up infinite perspective projection matrix with default near and angle values with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\perspective_default_infinite_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49773) — set up infinite perspective projection matrix with default near and angle values with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\perspective_default_infinite_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49774) — set up infinite perspective projection matrix with default near and angle values with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\perspective_default_infinite_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49775) — set up infinite perspective projection matrix with default near and angle values with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\perspective_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49776) — set up perspective projection matrix with default near/far and angle values with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\perspective_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49777) — set up perspective projection matrix with default near/far and angle values with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\perspective_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49778) — set up perspective projection matrix with default near/far and angle values with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\perspective_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49779) — set up perspective projection matrix with default near/far and angle values with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\perspective_infinite`](../../docs/core_catalog/bindings/math.lm2#L49780) — set up perspective projection matrix with infinite far plane
- [`math\linear\perspective_infinite_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49781) — set up infinite perspective projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\perspective_infinite_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49782) — set up infinite perspective projection matrix with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\perspective_infinite_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49783) — set up infinite perspective projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\perspective_infinite_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49784) — set up infinite perspective projection matrix with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\perspective_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49785) — set up perspective projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\perspective_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49786) — set up perspective projection matrix with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\perspective_resize`](../../docs/core_catalog/bindings/math.lm2#L49787) — resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized
- [`math\linear\perspective_resize_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49788) — resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport resized with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\perspective_resize_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49789) — resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized
- [`math\linear\perspective_resize_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49790) — resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport resized with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\perspective_resize_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49791) — resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport resized with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\perspective_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49792) — set up perspective projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\perspective_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49793) — set up perspective projection matrix with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glmc_aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L47908)
- [`math\linear\glmc_frustum`](../../docs/core_catalog/bindings/math.lm2#L47968)
- [`math\linear\glmc_frustum_box`](../../docs/core_catalog/bindings/math.lm2#L47969)
- [`math\linear\glmc_frustum_center`](../../docs/core_catalog/bindings/math.lm2#L47970)
- [`math\linear\glmc_frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L47971)
- [`math\linear\glmc_frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L47972)
- [`math\linear\glmc_frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L47973)
- [`math\linear\glmc_frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L47974)
- [`math\linear\glmc_frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L47975)
- [`math\linear\glmc_frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L47976)
- [`math\linear\glmc_frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L47977)
- [`math\linear\glmc_persp_move_far`](../../docs/core_catalog/bindings/math.lm2#L48294)
- [`math\linear\glmc_persp_move_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48295)
- [`math\linear\glmc_persp_move_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48296)
- [`math\linear\glmc_persp_move_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48297)
- [`math\linear\glmc_persp_move_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48298)
- [`math\linear\glmc_perspective`](../../docs/core_catalog/bindings/math.lm2#L48304)
- [`math\linear\glmc_perspective_default`](../../docs/core_catalog/bindings/math.lm2#L48305)
- [`math\linear\glmc_perspective_default_infinite`](../../docs/core_catalog/bindings/math.lm2#L48306)
- [`math\linear\glmc_perspective_infinite`](../../docs/core_catalog/bindings/math.lm2#L48307)
- [`math\linear\glmc_perspective_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48308)
- [`math\linear\glmc_perspective_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48309)
- [`math\linear\glmc_perspective_resize`](../../docs/core_catalog/bindings/math.lm2#L48310)
- [`math\linear\glmc_perspective_resize_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48311)
- [`math\linear\glmc_perspective_resize_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48312)
- [`math\linear\glmc_perspective_resize_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48313)
- [`math\linear\glmc_perspective_resize_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48314)
- [`math\linear\glmc_perspective_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48315)
- [`math\linear\glmc_perspective_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48316)
- [`math\linear\glms_aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L48651)
- [`math\linear\glms_frustum`](../../docs/core_catalog/bindings/math.lm2#L48692) — set up perspective peprojection matrix
- [`math\linear\glms_frustum_box`](../../docs/core_catalog/bindings/math.lm2#L48693) — finds bounding box of frustum relative to given matrix e.g. view mat
- [`math\linear\glms_frustum_center`](../../docs/core_catalog/bindings/math.lm2#L48694) — finds center of view frustum
- [`math\linear\glms_frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L48695) — extracts view frustum corners using clip-space coordinates
- [`math\linear\glms_frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L48696) — finds planes corners which is between near and far planes (parallel)
- [`math\linear\glms_frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48697) — set up perspective peprojection matrix with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48698) — set up perspective peprojection matrix with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L48699) — extracts view frustum planes
- [`math\linear\glms_frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48700) — set up perspective peprojection matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48701) — set up perspective peprojection matrix with a right-hand coordinate system and a clip-space of [0, 1].


<a id="family-view"></a>
### Camera placement and view matrix

| Arguments | Meaning and use |
| --- | --- |
| `eye`, `center` | Camera position and target point: two three-component vectors. |
| `dir`, `up` | Viewing direction instead of a target point, and the up direction. |
| `dest` | 4 × 4 view matrix; `glms_*` returns it by value. |

- [`math\linear\look`](../../docs/core_catalog/bindings/math.lm2#L49500) — set up view matrix
- [`math\linear\look_anyup`](../../docs/core_catalog/bindings/math.lm2#L49501) — set up view matrix
- [`math\linear\look_anyup_lh`](../../docs/core_catalog/bindings/math.lm2#L49502) — set up view matrix with left handed coordinate system
- [`math\linear\look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49503) — set up view matrix with left handed coordinate system.
- [`math\linear\look_anyup_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49504) — set up view matrix with left handed coordinate system.
- [`math\linear\look_anyup_rh`](../../docs/core_catalog/bindings/math.lm2#L49505) — set up view matrix with right handed coordinate system.
- [`math\linear\look_anyup_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49506) — set up view matrix with right handed coordinate system.
- [`math\linear\look_anyup_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49507) — set up view matrix with right handed coordinate system.
- [`math\linear\look_lh`](../../docs/core_catalog/bindings/math.lm2#L49508) — set up view matrix with left handed coordinate system
- [`math\linear\look_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49509) — set up view matrix with left handed coordinate system.
- [`math\linear\look_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49510) — set up view matrix with left handed coordinate system.
- [`math\linear\look_rh`](../../docs/core_catalog/bindings/math.lm2#L49511) — set up view matrix with right handed coordinate system.
- [`math\linear\look_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49512) — set up view matrix with right handed coordinate system.
- [`math\linear\look_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49513) — set up view matrix with right handed coordinate system.
- [`math\linear\lookat`](../../docs/core_catalog/bindings/math.lm2#L49514) — set up view matrix
- [`math\linear\lookat_lh`](../../docs/core_catalog/bindings/math.lm2#L49515) — set up view matrix (LH)
- [`math\linear\lookat_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49516) — set up view matrix with left handed coordinate system.
- [`math\linear\lookat_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49517) — set up view matrix with left handed coordinate system.
- [`math\linear\lookat_rh`](../../docs/core_catalog/bindings/math.lm2#L49518) — set up view matrix with right handed coordinate system.
- [`math\linear\lookat_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49519) — set up view matrix with right handed coordinate system.
- [`math\linear\lookat_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49520) — set up view matrix with right handed coordinate system.
- [`math\linear\glmc_look`](../../docs/core_catalog/bindings/math.lm2#L48093)
- [`math\linear\glmc_look_anyup`](../../docs/core_catalog/bindings/math.lm2#L48094)
- [`math\linear\glmc_look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48095)
- [`math\linear\glmc_look_anyup_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48096)
- [`math\linear\glmc_look_anyup_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48097)
- [`math\linear\glmc_look_anyup_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48098)
- [`math\linear\glmc_look_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48099)
- [`math\linear\glmc_look_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48100)
- [`math\linear\glmc_look_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48101)
- [`math\linear\glmc_look_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48102)
- [`math\linear\glmc_lookat`](../../docs/core_catalog/bindings/math.lm2#L48103)
- [`math\linear\glmc_lookat_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48104)
- [`math\linear\glmc_lookat_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48105)
- [`math\linear\glmc_lookat_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48106)
- [`math\linear\glmc_lookat_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48107)
- [`math\linear\glms_look`](../../docs/core_catalog/bindings/math.lm2#L48825) — set up view matrix
- [`math\linear\glms_look_anyup`](../../docs/core_catalog/bindings/math.lm2#L48826) — set up view matrix
- [`math\linear\glms_look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48827) — set up view matrix with a left-hand coordinate system and a clip-space of [-1, 1].


<a id="family-ortho"></a>
### Orthographic projection

| Arguments | Meaning and use |
| --- | --- |
| `left`, `right`, `bottom`, `top`, `nearZ`, `farZ` | Projection-volume bounds and distances to the near/far planes. |
| `aspect` | Vertical field of view in radians and width-to-height ratio. |
| `box`, `padding`, `size` | `box` contains the minimum and maximum AABB corners; `padding` expands its bounds. `size` sets volume size in `_default_s` forms. |
| `dest` | Result matrix or array; `glms_*` returns the corresponding structure by value. |

- [`math\linear\ortho`](../../docs/core_catalog/bindings/math.lm2#L49679) — set up orthographic projection matrix
- [`math\linear\ortho_aabb`](../../docs/core_catalog/bindings/math.lm2#L49680) — set up orthographic projection matrix using bounding box
- [`math\linear\ortho_aabb_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49681) — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49682) — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\ortho_aabb_p`](../../docs/core_catalog/bindings/math.lm2#L49683) — set up orthographic projection matrix using bounding box
- [`math\linear\ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49684) — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49685) — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49686) — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49687) — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space with depth values from zero to one.
- [`math\linear\ortho_aabb_pz`](../../docs/core_catalog/bindings/math.lm2#L49688) — set up orthographic projection matrix using bounding box
- [`math\linear\ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49689) — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49690) — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49691) — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49692) — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space with depth values from zero to one.
- [`math\linear\ortho_aabb_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49693) — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49694) — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space with depth values from zero to one.
- [`math\linear\ortho_default`](../../docs/core_catalog/bindings/math.lm2#L49695) — set up unit orthographic projection matrix
- [`math\linear\ortho_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49696) — set up unit orthographic projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\ortho_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49697) — set up unit orthographic projection matrix with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\ortho_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49698) — set up unit orthographic projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\ortho_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49699) — set up unit orthographic projection matrix with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\ortho_default_s`](../../docs/core_catalog/bindings/math.lm2#L49700) — set up orthographic projection matrix with given CUBE size
- [`math\linear\ortho_default_s_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49701) — set up orthographic projection matrix with given CUBE size with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49702) — set up orthographic projection matrix with given CUBE size with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\ortho_default_s_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49703) — set up orthographic projection matrix with given CUBE size with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49704) — set up orthographic projection matrix with given CUBE size with a right-hand coordinate system and a clip-space with depth values from zero to one.
- [`math\linear\ortho_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49705) — set up orthographic projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\ortho_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49706) — set up orthographic projection matrix with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\ortho_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49707) — set up orthographic projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\ortho_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49708) — set up orthographic projection matrix with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glmc_ortho`](../../docs/core_catalog/bindings/math.lm2#L48216)
- [`math\linear\glmc_ortho_aabb`](../../docs/core_catalog/bindings/math.lm2#L48217)
- [`math\linear\glmc_ortho_aabb_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48218)
- [`math\linear\glmc_ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48219)
- [`math\linear\glmc_ortho_aabb_p`](../../docs/core_catalog/bindings/math.lm2#L48220)
- [`math\linear\glmc_ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48221)
- [`math\linear\glmc_ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48222)
- [`math\linear\glmc_ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48223)
- [`math\linear\glmc_ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48224)
- [`math\linear\glmc_ortho_aabb_pz`](../../docs/core_catalog/bindings/math.lm2#L48225)
- [`math\linear\glmc_ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48226)
- [`math\linear\glmc_ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48227)
- [`math\linear\glmc_ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48228)
- [`math\linear\glmc_ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48229)
- [`math\linear\glmc_ortho_aabb_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48230)
- [`math\linear\glmc_ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48231)
- [`math\linear\glmc_ortho_default`](../../docs/core_catalog/bindings/math.lm2#L48232)
- [`math\linear\glmc_ortho_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48233)
- [`math\linear\glmc_ortho_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48234)
- [`math\linear\glmc_ortho_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48235)
- [`math\linear\glmc_ortho_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48236)
- [`math\linear\glmc_ortho_default_s`](../../docs/core_catalog/bindings/math.lm2#L48237)
- [`math\linear\glmc_ortho_default_s_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48238)
- [`math\linear\glmc_ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48239)
- [`math\linear\glmc_ortho_default_s_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48240)
- [`math\linear\glmc_ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48241)
- [`math\linear\glmc_ortho_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48242)
- [`math\linear\glmc_ortho_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48243)
- [`math\linear\glmc_ortho_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48244)
- [`math\linear\glmc_ortho_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48245)


<a id="family-decompose"></a>
### Parameters of an existing transform

| Arguments | Meaning and use |
| --- | --- |
| `proj` | Existing 4 × 4 projection matrix whose parameters are extracted. |
| `nearZ`, `farZ`, `top`, `bottom`, `left`, `right`, `dest` | Output locations for plane distances or the decomposed parameter array. |
| `fovy` | Vertical field of view in radians when computing plane sizes. |

- [`math\linear\persp_aspect`](../../docs/core_catalog/bindings/math.lm2#L49714) — returns aspect ratio of perspective projection
- [`math\linear\persp_aspect_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49715) — returns aspect ratio of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\persp_aspect_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49716) — returns aspect ratio of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\persp_aspect_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49717) — returns aspect ratio of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\persp_aspect_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49718) — returns aspect ratio of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\persp_decomp`](../../docs/core_catalog/bindings/math.lm2#L49719) — decomposes frustum values of perspective projection.
- [`math\linear\persp_decomp_far`](../../docs/core_catalog/bindings/math.lm2#L49720) — decomposes far value of perspective projection.
- [`math\linear\persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49721) — decomposes far value of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49722) — decomposes far value of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49723) — decomposes far value of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49724) — decomposes far value of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\persp_decomp_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49725) — decomposes frustum values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\persp_decomp_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49726) — decomposes frustum values of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\persp_decomp_near`](../../docs/core_catalog/bindings/math.lm2#L49727) — decomposes near value of perspective projection.
- [`math\linear\persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49728) — decomposes near value of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49729) — decomposes near value of perspective projection with angle values with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49730) — decomposes near value of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49731) — decomposes near value of perspective projection with angle values with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\persp_decomp_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49732) — decomposes frustum values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\persp_decomp_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49733) — decomposes frustum values of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\persp_decomp_x`](../../docs/core_catalog/bindings/math.lm2#L49734) — decomposes left and right values of perspective projection. x stands for x axis (left / right axis)
- [`math\linear\persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49735) — decomposes left and right values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. x stands for x axis (left / right axis)
- [`math\linear\persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49736) — decomposes left and right values of perspective projection (ZO). x stands for x axis (left / right axis)
- [`math\linear\persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49737) — decomposes left and right values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. x stands for x axis (left / right axis)
- [`math\linear\persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49738) — decomposes left and right values of perspective projection (ZO). x stands for x axis (left / right axis)
- [`math\linear\persp_decomp_y`](../../docs/core_catalog/bindings/math.lm2#L49739) — decomposes top and bottom values of perspective projection. y stands for y axis (top / bottom axis)
- [`math\linear\persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49740) — decomposes top and bottom values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. y stands for y axis (top / bottom axis)
- [`math\linear\persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49741) — decomposes top and bottom values of perspective projection with angle values with a left-hand coordinate system and a clip-space of [0, 1]. y stands for y axis (top / bottom axis)
- [`math\linear\persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49742) — decomposes top and bottom values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. y stands for y axis (top / bottom axis)
- [`math\linear\persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49743) — decomposes top and bottom values of perspective projection with angle values with a right-hand coordinate system and a clip-space of [0, 1]. y stands for y axis (top / bottom axis)
- [`math\linear\persp_decomp_z`](../../docs/core_catalog/bindings/math.lm2#L49744) — decomposes near and far values of perspective projection. z stands for z axis (near / far axis)
- [`math\linear\persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49745) — decomposes near and far values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. z stands for z axis (near / far axis)
- [`math\linear\persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49746) — decomposes near and far values of perspective projection with angle values with a left-hand coordinate system and a clip-space of [0, 1]. z stands for z axis (near / far axis)
- [`math\linear\persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49747) — decomposes near and far values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. z stands for z axis (near / far axis)
- [`math\linear\persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49748) — decomposes near and far values of perspective projection with angle values with a right-hand coordinate system and a clip-space of [0, 1]. z stands for z axis (near / far axis)
- [`math\linear\persp_decompv`](../../docs/core_catalog/bindings/math.lm2#L49749) — decomposes frustum values of perspective projection. this makes easy to get all values at once
- [`math\linear\persp_decompv_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49750) — decomposes frustum values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. this makes easy to get all values at once
- [`math\linear\persp_decompv_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49751) — decomposes frustum values of perspective projection with a left-hand coordinate system and a clip-space of [0, 1]. this makes easy to get all values at once
- [`math\linear\persp_decompv_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49752) — decomposes frustum values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. this makes easy to get all values at once
- [`math\linear\persp_decompv_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49753) — decomposes frustum values of perspective projection with a right-hand coordinate system and a clip-space of [0, 1]. this makes easy to get all values at once
- [`math\linear\persp_fovy`](../../docs/core_catalog/bindings/math.lm2#L49754) — returns field of view angle along the Y-axis (in radians)
- [`math\linear\persp_fovy_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49755) — returns field of view angle along the Y-axis (in radians) with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\persp_fovy_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49756) — returns field of view angle along the Y-axis (in radians) with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\persp_fovy_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49757) — returns field of view angle along the Y-axis (in radians) with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\persp_fovy_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49758) — returns field of view angle along the Y-axis (in radians) with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\persp_sizes`](../../docs/core_catalog/bindings/math.lm2#L49764) — returns sizes of near and far planes of perspective projection
- [`math\linear\persp_sizes_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49765) — returns sizes of near and far planes of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\persp_sizes_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49766) — returns sizes of near and far planes of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\persp_sizes_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49767) — returns sizes of near and far planes of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\persp_sizes_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49768) — returns sizes of near and far planes of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glmc_persp_aspect`](../../docs/core_catalog/bindings/math.lm2#L48249)
- [`math\linear\glmc_persp_aspect_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48250)
- [`math\linear\glmc_persp_aspect_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48251)
- [`math\linear\glmc_persp_aspect_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48252)
- [`math\linear\glmc_persp_aspect_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48253)
- [`math\linear\glmc_persp_decomp`](../../docs/core_catalog/bindings/math.lm2#L48254)
- [`math\linear\glmc_persp_decomp_far`](../../docs/core_catalog/bindings/math.lm2#L48255)
- [`math\linear\glmc_persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48256)
- [`math\linear\glmc_persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48257)
- [`math\linear\glmc_persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48258)
- [`math\linear\glmc_persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48259)
- [`math\linear\glmc_persp_decomp_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48260)
- [`math\linear\glmc_persp_decomp_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48261)
- [`math\linear\glmc_persp_decomp_near`](../../docs/core_catalog/bindings/math.lm2#L48262)
- [`math\linear\glmc_persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48263)
- [`math\linear\glmc_persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48264)
- [`math\linear\glmc_persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48265)
- [`math\linear\glmc_persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48266)
- [`math\linear\glmc_persp_decomp_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48267)
- [`math\linear\glmc_persp_decomp_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48268)
- [`math\linear\glmc_persp_decomp_x`](../../docs/core_catalog/bindings/math.lm2#L48269)
- [`math\linear\glmc_persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48270)
- [`math\linear\glmc_persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48271)
- [`math\linear\glmc_persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48272)
- [`math\linear\glmc_persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48273)
- [`math\linear\glmc_persp_decomp_y`](../../docs/core_catalog/bindings/math.lm2#L48274)
- [`math\linear\glmc_persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48275)
- [`math\linear\glmc_persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48276)
- [`math\linear\glmc_persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48277)
- [`math\linear\glmc_persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48278)
- [`math\linear\glmc_persp_decomp_z`](../../docs/core_catalog/bindings/math.lm2#L48279)
- [`math\linear\glmc_persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48280)
- [`math\linear\glmc_persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48281)
- [`math\linear\glmc_persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48282)
- [`math\linear\glmc_persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48283)
- [`math\linear\glmc_persp_decompv`](../../docs/core_catalog/bindings/math.lm2#L48284)
- [`math\linear\glmc_persp_decompv_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48285)
- [`math\linear\glmc_persp_decompv_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48286)
- [`math\linear\glmc_persp_decompv_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48287)
- [`math\linear\glmc_persp_decompv_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48288)
- [`math\linear\glmc_persp_fovy`](../../docs/core_catalog/bindings/math.lm2#L48289)
- [`math\linear\glmc_persp_fovy_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48290)
- [`math\linear\glmc_persp_fovy_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48291)
- [`math\linear\glmc_persp_fovy_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48292)
- [`math\linear\glmc_persp_fovy_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48293)
- [`math\linear\glmc_persp_sizes`](../../docs/core_catalog/bindings/math.lm2#L48299)
- [`math\linear\glmc_persp_sizes_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48300)
- [`math\linear\glmc_persp_sizes_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48301)
- [`math\linear\glmc_persp_sizes_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48302)
- [`math\linear\glmc_persp_sizes_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48303)


<a id="family-project"></a>
### Coordinate conversion

| Arguments | Meaning and use |
| --- | --- |
| `pos`, `v` | Three-component point: object coordinates for `project`, window coordinates for `unproject`. |
| `m`, `invMat` | 4 × 4 transform; `invMat` is already inverted. |
| `vp` | Viewport `[x, y, width, height]`. |
| `dest` | Transformed coordinates; `glms_*` returns them by value. |

- [`math\linear\project`](../../docs/core_catalog/bindings/math.lm2#L49802) — map object coordinates to window coordinates
- [`math\linear\project_no`](../../docs/core_catalog/bindings/math.lm2#L49803) — map object coordinates to window coordinates
- [`math\linear\project_z`](../../docs/core_catalog/bindings/math.lm2#L49804) — map object's z coordinate to window coordinates
- [`math\linear\project_z_no`](../../docs/core_catalog/bindings/math.lm2#L49805) — map object's z coordinate to window coordinates
- [`math\linear\project_z_zo`](../../docs/core_catalog/bindings/math.lm2#L49806) — map object's z coordinate to window coordinates
- [`math\linear\project_zo`](../../docs/core_catalog/bindings/math.lm2#L49807) — map object coordinates to window coordinates
- [`math\linear\unproject`](../../docs/core_catalog/bindings/math.lm2#L49931) — Map the specified viewport coordinates into the specified space. The matrix must contain the projection matrix.
- [`math\linear\unprojecti`](../../docs/core_catalog/bindings/math.lm2#L49932) — Map the specified viewport coordinates into the specified space. The matrix must contain the projection matrix.
- [`math\linear\unprojecti_no`](../../docs/core_catalog/bindings/math.lm2#L49933) — Map the specified viewport coordinates into the specified space. The matrix must contain the projection matrix.
- [`math\linear\unprojecti_zo`](../../docs/core_catalog/bindings/math.lm2#L49934) — Map the specified viewport coordinates into the specified space. The matrix must contain the projection matrix.
- [`math\linear\glmc_project`](../../docs/core_catalog/bindings/math.lm2#L48319)
- [`math\linear\glmc_project_no`](../../docs/core_catalog/bindings/math.lm2#L48320)
- [`math\linear\glmc_project_z`](../../docs/core_catalog/bindings/math.lm2#L48321)
- [`math\linear\glmc_project_z_no`](../../docs/core_catalog/bindings/math.lm2#L48322)
- [`math\linear\glmc_project_z_zo`](../../docs/core_catalog/bindings/math.lm2#L48323)
- [`math\linear\glmc_project_zo`](../../docs/core_catalog/bindings/math.lm2#L48324)
- [`math\linear\glmc_unproject`](../../docs/core_catalog/bindings/math.lm2#L48415)
- [`math\linear\glmc_unprojecti`](../../docs/core_catalog/bindings/math.lm2#L48416)
- [`math\linear\glmc_unprojecti_no`](../../docs/core_catalog/bindings/math.lm2#L48417)
- [`math\linear\glmc_unprojecti_zo`](../../docs/core_catalog/bindings/math.lm2#L48418)


[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
