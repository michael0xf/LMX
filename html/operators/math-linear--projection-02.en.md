# Cameras and projections — 2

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


<a id="family-view"></a>
### Camera placement and view matrix

| Arguments | Meaning and use |
| --- | --- |
| `eye`, `center` | Camera position and target point: two three-component vectors. |
| `dir`, `up` | Viewing direction instead of a target point, and the up direction. |

- [`math\linear\glms_look_anyup_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44574) — set up view matrix with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_look_anyup_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44587) — set up view matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_look_anyup_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44600) — set up view matrix with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_look_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44613) — set up view matrix with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_look_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44627) — set up view matrix with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_look_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44641) — set up view matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_look_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44655) — set up view matrix with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_lookat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44669) — set up view matrix
- [`math\linear\glms_lookat_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44683) — set up view matrix with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_lookat_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44697) — set up view matrix with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_lookat_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44711) — set up view matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_lookat_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44725) — set up view matrix with a right-hand coordinate system and a clip-space of [0, 1].


<a id="family-ortho"></a>
### Orthographic projection

| Arguments | Meaning and use |
| --- | --- |
| `left`, `right`, `bottom`, `top`, `nearZ`, `farZ` | Projection-volume bounds and distances to the near/far planes. |
| `aspect` | Vertical field of view in radians and width-to-height ratio. |
| `box`, `padding`, `size` | `box` contains the minimum and maximum AABB corners; `padding` expands its bounds. `size` sets volume size in `_default_s` forms. |

- [`math\linear\glms_ortho`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46088) — set up orthographic projection matrix
- [`math\linear\glms_ortho_aabb`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46105) — set up orthographic projection matrix using bounding box
- [`math\linear\glms_ortho_aabb_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46117) — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46129) — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_ortho_aabb_p`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46141) — set up orthographic projection matrix using bounding box
- [`math\linear\glms_ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46154) — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46167) — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46180) — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46193) — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_ortho_aabb_pz`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46206) — set up orthographic projection matrix using bounding box
- [`math\linear\glms_ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46219) — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46232) — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46245) — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46258) — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_ortho_aabb_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46271) — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46283) — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_ortho_default`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46295) — set up unit orthographic projection matrix
- [`math\linear\glms_ortho_default_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46307) — set up unit orthographic projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_ortho_default_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46319) — set up unit orthographic projection matrix with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_ortho_default_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46331) — set up unit orthographic projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_ortho_default_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46343) — set up unit orthographic projection matrix with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_ortho_default_s`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46355) — set up orthographic projection matrix with given CUBE size
- [`math\linear\glms_ortho_default_s_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46368) — set up orthographic projection matrix with given CUBE size with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46381) — set up orthographic projection matrix with given CUBE size with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_ortho_default_s_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46394) — set up orthographic projection matrix with given CUBE size with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46407) — set up orthographic projection matrix with given CUBE size with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_ortho_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46420) — set up orthographic projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_ortho_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46437) — set up orthographic projection matrix with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_ortho_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46454) — set up orthographic projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_ortho_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46471) — set up orthographic projection matrix with a right-hand coordinate system and a clip-space of [0, 1].


<a id="family-decompose"></a>
### Parameters of an existing transform

| Arguments | Meaning and use |
| --- | --- |
| `proj` | Existing 4 × 4 projection matrix whose parameters are extracted. |
| `nearZ`, `farZ`, `top`, `bottom`, `left`, `right`, `dest` | Output locations for plane distances or the decomposed parameter array. |
| `fovy` | Vertical field of view in radians when computing plane sizes. |

- [`math\linear\glms_persp_aspect`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46524) — returns aspect ratio of perspective projection
- [`math\linear\glms_persp_aspect_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46536) — returns aspect ratio of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_aspect_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46548) — returns aspect ratio of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_persp_aspect_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46560) — returns aspect ratio of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_aspect_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46572) — returns aspect ratio of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_persp_decomp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46584) — decomposes frustum values of perspective projection.
- [`math\linear\glms_persp_decomp_far`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46602) — decomposes far value of perspective projection.
- [`math\linear\glms_persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46615) — decomposes far value of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46628) — decomposes far value of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46641) — decomposes far value of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46654) — decomposes far value of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_persp_decomp_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46667) — decomposes frustum values of perspective projection. with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_decomp_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46685) — decomposes frustum values of perspective projection. with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_persp_decomp_near`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46703) — decomposes near value of perspective projection.
- [`math\linear\glms_persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46716) — decomposes near value of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46729) — decomposes near value of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46742) — decomposes near value of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46755) — decomposes near value of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_persp_decomp_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46768) — decomposes frustum values of perspective projection. with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_decomp_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46786) — decomposes frustum values of perspective projection. with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_persp_decomp_x`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46804) — decomposes left and right values of perspective projection. x stands for x axis (left / right axis)
- [`math\linear\glms_persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46818) — decomposes left and right values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. x stands for x axis (left / right axis)
- [`math\linear\glms_persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46832) — decomposes left and right values of perspective projection with a left-hand coordinate system and a clip-space of [0, 1]. x stands for x axis (left / right axis)
- [`math\linear\glms_persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46846) — decomposes left and right values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. x stands for x axis (left / right axis)
- [`math\linear\glms_persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46860) — decomposes left and right values of perspective projection with a right-hand coordinate system and a clip-space of [0, 1]. x stands for x axis (left / right axis)
- [`math\linear\glms_persp_decomp_y`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46874) — decomposes top and bottom values of perspective projection. y stands for y axis (top / bottom axis)
- [`math\linear\glms_persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46888) — decomposes top and bottom values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. y stands for y axis (top / bottom axis)
- [`math\linear\glms_persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46902) — decomposes top and bottom values of perspective projection with a left-hand coordinate system and a clip-space of [0, 1]. y stands for y axis (top / bottom axis)
- [`math\linear\glms_persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46916) — decomposes top and bottom values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. y stands for y axis (top / bottom axis)
- [`math\linear\glms_persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46930) — decomposes top and bottom values of perspective projection with a right-hand coordinate system and a clip-space of [0, 1]. y stands for y axis (top / bottom axis)
- [`math\linear\glms_persp_decomp_z`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46944) — decomposes near and far values of perspective projection. z stands for z axis (near / far axis)
- [`math\linear\glms_persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46958) — decomposes near and far values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. z stands for z axis (near / far axis)
- [`math\linear\glms_persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46972) — decomposes near and far values of perspective projection with a left-hand coordinate system and a clip-space of [0, 1]. z stands for z axis (near / far axis)
- [`math\linear\glms_persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46986) — decomposes near and far values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. z stands for z axis (near / far axis)
- [`math\linear\glms_persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47000) — decomposes near and far values of perspective projection with a right-hand coordinate system and a clip-space of [0, 1]. z stands for z axis (near / far axis)
- [`math\linear\glms_persp_decompv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47014) — decomposes frustum values of perspective projection. this makes easy to get all values at once
- [`math\linear\glms_persp_decompv_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47027) — decomposes frustum values of perspective projection. this makes easy to get all values at once with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_decompv_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47040) — decomposes frustum values of perspective projection. this makes easy to get all values at once with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_persp_decompv_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47053) — decomposes frustum values of perspective projection. this makes easy to get all values at once with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_decompv_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47066) — decomposes frustum values of perspective projection. this makes easy to get all values at once with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_persp_fovy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47079) — returns field of view angle along the Y-axis (in radians)
- [`math\linear\glms_persp_fovy_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47091) — returns field of view angle along the Y-axis (in radians) with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_fovy_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47103) — returns field of view angle along the Y-axis (in radians) with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_persp_fovy_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47115) — returns field of view angle along the Y-axis (in radians) with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_fovy_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47127) — returns field of view angle along the Y-axis (in radians) with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_persp_sizes`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47204) — returns sizes of near and far planes of perspective projection
- [`math\linear\glms_persp_sizes_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47217) — returns sizes of near and far planes of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_sizes_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47230) — returns sizes of near and far planes of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_persp_sizes_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47243) — returns sizes of near and far planes of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_sizes_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47256) — returns sizes of near and far planes of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].


<a id="family-perspective"></a>
### Perspective projection

| Arguments | Meaning and use |
| --- | --- |
| `nearZ`, `farZ` | Projection-volume bounds and distances to the near/far planes. |
| `fovy`, `aspect` | Vertical field of view in radians and width-to-height ratio. |
| `proj`, `deltaFar` | Existing projection matrix and the change to the far-plane distance in `persp_move_far`. |

- [`math\linear\glms_persp_move_far`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47139) — extend perspective projection matrix's far distance
- [`math\linear\glms_persp_move_far_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47152) — extend perspective projection matrix's far distance with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_move_far_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47165) — extend perspective projection matrix's far distance with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_persp_move_far_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47178) — extend perspective projection matrix's far distance with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_move_far_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47191) — extend perspective projection matrix's far distance with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_perspective`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47269) — set up perspective projection matrix
- [`math\linear\glms_perspective_default`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47284) — set up perspective projection matrix with default near/far and angle values
- [`math\linear\glms_perspective_default_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47296) — set up perspective projection matrix with default near/far and angle values with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_perspective_default_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47308) — set up perspective projection matrix with default near/far and angle values with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_perspective_default_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47320) — set up perspective projection matrix with default near/far and angle values with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_perspective_default_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47332) — set up perspective projection matrix with default near/far and angle values with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_perspective_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47344) — set up perspective projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_perspective_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47359) — set up perspective projection matrix with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_perspective_resize`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47374) — resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized
- [`math\linear\glms_perspective_resize_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47387) — resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_perspective_resize_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47400) — resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_perspective_resize_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47413) — resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_perspective_resize_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47426) — resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_perspective_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47439) — set up perspective projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_perspective_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47454) — set up perspective projection matrix with a right-hand coordinate system and a clip-space of [0, 1].


<a id="family-project"></a>
### Coordinate conversion

| Arguments | Meaning and use |
| --- | --- |
| `pos`, `v` | Three-component point: object coordinates for `project`, window coordinates for `unproject`. |
| `m`, `invMat` | 4 × 4 transform; `invMat` is already inverted. |
| `vp` | Viewport `[x, y, width, height]`. |

- [`math\linear\glms_project`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47495) — map object coordinates to window coordinates
- [`math\linear\glms_project_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47509) — map object coordinates to window coordinates
- [`math\linear\glms_project_z`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47523) — map object's z coordinate to window coordinates
- [`math\linear\glms_project_z_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47536) — map object's z coordinate to window coordinates
- [`math\linear\glms_project_z_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47549) — map object's z coordinate to window coordinates
- [`math\linear\glms_project_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47562) — map object coordinates to window coordinates
- [`math\linear\glms_unproject`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48660) — Map the specified viewport coordinates into the specified space. The matrix must contain the projection matrix.
- [`math\linear\glms_unprojecti`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48674) — Map the specified viewport coordinates into the specified space. The matrix must contain the projection matrix.
- [`math\linear\glms_unprojecti_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48688) — Map the specified viewport coordinates into the specified space. The matrix must contain the projection matrix.
- [`math\linear\glms_unprojecti_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48702) — Map the specified viewport coordinates into the specified space. The matrix must contain the projection matrix.


[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
