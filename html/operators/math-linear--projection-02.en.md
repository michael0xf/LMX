# Cameras and projections — 2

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


<a id="family-view"></a>
### Camera placement and view matrix

| Arguments | Meaning and use |
| --- | --- |
| `eye`, `center` | Camera position and target point: two three-component vectors. |
| `dir`, `up` | Viewing direction instead of a target point, and the up direction. |

- [`math\linear\glms_look_anyup_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48828) — set up view matrix with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_look_anyup_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48829) — set up view matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_look_anyup_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48830) — set up view matrix with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_look_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48831) — set up view matrix with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_look_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48832) — set up view matrix with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_look_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48833) — set up view matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_look_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48834) — set up view matrix with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_lookat`](../../docs/core_catalog/bindings/math.lm2#L48835) — set up view matrix
- [`math\linear\glms_lookat_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48836) — set up view matrix with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_lookat_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48837) — set up view matrix with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_lookat_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48838) — set up view matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_lookat_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48839) — set up view matrix with a right-hand coordinate system and a clip-space of [0, 1].


<a id="family-ortho"></a>
### Orthographic projection

| Arguments | Meaning and use |
| --- | --- |
| `left`, `right`, `bottom`, `top`, `nearZ`, `farZ` | Projection-volume bounds and distances to the near/far planes. |
| `aspect` | Vertical field of view in radians and width-to-height ratio. |
| `box`, `padding`, `size` | `box` contains the minimum and maximum AABB corners; `padding` expands its bounds. `size` sets volume size in `_default_s` forms. |

- [`math\linear\glms_ortho`](../../docs/core_catalog/bindings/math.lm2#L48948) — set up orthographic projection matrix
- [`math\linear\glms_ortho_aabb`](../../docs/core_catalog/bindings/math.lm2#L48949) — set up orthographic projection matrix using bounding box
- [`math\linear\glms_ortho_aabb_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48950) — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48951) — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_ortho_aabb_p`](../../docs/core_catalog/bindings/math.lm2#L48952) — set up orthographic projection matrix using bounding box
- [`math\linear\glms_ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48953) — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48954) — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48955) — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48956) — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_ortho_aabb_pz`](../../docs/core_catalog/bindings/math.lm2#L48957) — set up orthographic projection matrix using bounding box
- [`math\linear\glms_ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48958) — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48959) — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48960) — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48961) — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_ortho_aabb_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48962) — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48963) — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_ortho_default`](../../docs/core_catalog/bindings/math.lm2#L48964) — set up unit orthographic projection matrix
- [`math\linear\glms_ortho_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48965) — set up unit orthographic projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_ortho_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48966) — set up unit orthographic projection matrix with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_ortho_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48967) — set up unit orthographic projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_ortho_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48968) — set up unit orthographic projection matrix with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_ortho_default_s`](../../docs/core_catalog/bindings/math.lm2#L48969) — set up orthographic projection matrix with given CUBE size
- [`math\linear\glms_ortho_default_s_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48970) — set up orthographic projection matrix with given CUBE size with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48971) — set up orthographic projection matrix with given CUBE size with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_ortho_default_s_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48972) — set up orthographic projection matrix with given CUBE size with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48973) — set up orthographic projection matrix with given CUBE size with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_ortho_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48974) — set up orthographic projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_ortho_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48975) — set up orthographic projection matrix with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_ortho_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48976) — set up orthographic projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_ortho_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48977) — set up orthographic projection matrix with a right-hand coordinate system and a clip-space of [0, 1].


<a id="family-decompose"></a>
### Parameters of an existing transform

| Arguments | Meaning and use |
| --- | --- |
| `proj` | Existing 4 × 4 projection matrix whose parameters are extracted. |
| `nearZ`, `farZ`, `top`, `bottom`, `left`, `right`, `dest` | Output locations for plane distances or the decomposed parameter array. |
| `fovy` | Vertical field of view in radians when computing plane sizes. |

- [`math\linear\glms_persp_aspect`](../../docs/core_catalog/bindings/math.lm2#L48981) — returns aspect ratio of perspective projection
- [`math\linear\glms_persp_aspect_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48982) — returns aspect ratio of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_aspect_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48983) — returns aspect ratio of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_persp_aspect_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48984) — returns aspect ratio of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_aspect_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48985) — returns aspect ratio of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_persp_decomp`](../../docs/core_catalog/bindings/math.lm2#L48986) — decomposes frustum values of perspective projection.
- [`math\linear\glms_persp_decomp_far`](../../docs/core_catalog/bindings/math.lm2#L48987) — decomposes far value of perspective projection.
- [`math\linear\glms_persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48988) — decomposes far value of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48989) — decomposes far value of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48990) — decomposes far value of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48991) — decomposes far value of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_persp_decomp_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48992) — decomposes frustum values of perspective projection. with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_decomp_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48993) — decomposes frustum values of perspective projection. with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_persp_decomp_near`](../../docs/core_catalog/bindings/math.lm2#L48994) — decomposes near value of perspective projection.
- [`math\linear\glms_persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48995) — decomposes near value of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48996) — decomposes near value of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48997) — decomposes near value of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48998) — decomposes near value of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_persp_decomp_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48999) — decomposes frustum values of perspective projection. with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_decomp_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49000) — decomposes frustum values of perspective projection. with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_persp_decomp_x`](../../docs/core_catalog/bindings/math.lm2#L49001) — decomposes left and right values of perspective projection. x stands for x axis (left / right axis)
- [`math\linear\glms_persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49002) — decomposes left and right values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. x stands for x axis (left / right axis)
- [`math\linear\glms_persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49003) — decomposes left and right values of perspective projection with a left-hand coordinate system and a clip-space of [0, 1]. x stands for x axis (left / right axis)
- [`math\linear\glms_persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49004) — decomposes left and right values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. x stands for x axis (left / right axis)
- [`math\linear\glms_persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49005) — decomposes left and right values of perspective projection with a right-hand coordinate system and a clip-space of [0, 1]. x stands for x axis (left / right axis)
- [`math\linear\glms_persp_decomp_y`](../../docs/core_catalog/bindings/math.lm2#L49006) — decomposes top and bottom values of perspective projection. y stands for y axis (top / bottom axis)
- [`math\linear\glms_persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49007) — decomposes top and bottom values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. y stands for y axis (top / bottom axis)
- [`math\linear\glms_persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49008) — decomposes top and bottom values of perspective projection with a left-hand coordinate system and a clip-space of [0, 1]. y stands for y axis (top / bottom axis)
- [`math\linear\glms_persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49009) — decomposes top and bottom values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. y stands for y axis (top / bottom axis)
- [`math\linear\glms_persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49010) — decomposes top and bottom values of perspective projection with a right-hand coordinate system and a clip-space of [0, 1]. y stands for y axis (top / bottom axis)
- [`math\linear\glms_persp_decomp_z`](../../docs/core_catalog/bindings/math.lm2#L49011) — decomposes near and far values of perspective projection. z stands for z axis (near / far axis)
- [`math\linear\glms_persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49012) — decomposes near and far values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. z stands for z axis (near / far axis)
- [`math\linear\glms_persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49013) — decomposes near and far values of perspective projection with a left-hand coordinate system and a clip-space of [0, 1]. z stands for z axis (near / far axis)
- [`math\linear\glms_persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49014) — decomposes near and far values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. z stands for z axis (near / far axis)
- [`math\linear\glms_persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49015) — decomposes near and far values of perspective projection with a right-hand coordinate system and a clip-space of [0, 1]. z stands for z axis (near / far axis)
- [`math\linear\glms_persp_decompv`](../../docs/core_catalog/bindings/math.lm2#L49016) — decomposes frustum values of perspective projection. this makes easy to get all values at once
- [`math\linear\glms_persp_decompv_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49017) — decomposes frustum values of perspective projection. this makes easy to get all values at once with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_decompv_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49018) — decomposes frustum values of perspective projection. this makes easy to get all values at once with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_persp_decompv_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49019) — decomposes frustum values of perspective projection. this makes easy to get all values at once with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_decompv_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49020) — decomposes frustum values of perspective projection. this makes easy to get all values at once with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_persp_fovy`](../../docs/core_catalog/bindings/math.lm2#L49021) — returns field of view angle along the Y-axis (in radians)
- [`math\linear\glms_persp_fovy_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49022) — returns field of view angle along the Y-axis (in radians) with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_fovy_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49023) — returns field of view angle along the Y-axis (in radians) with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_persp_fovy_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49024) — returns field of view angle along the Y-axis (in radians) with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_fovy_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49025) — returns field of view angle along the Y-axis (in radians) with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_persp_sizes`](../../docs/core_catalog/bindings/math.lm2#L49031) — returns sizes of near and far planes of perspective projection
- [`math\linear\glms_persp_sizes_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49032) — returns sizes of near and far planes of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_sizes_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49033) — returns sizes of near and far planes of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_persp_sizes_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49034) — returns sizes of near and far planes of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_sizes_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49035) — returns sizes of near and far planes of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].


<a id="family-perspective"></a>
### Perspective projection

| Arguments | Meaning and use |
| --- | --- |
| `nearZ`, `farZ` | Projection-volume bounds and distances to the near/far planes. |
| `fovy`, `aspect` | Vertical field of view in radians and width-to-height ratio. |
| `proj`, `deltaFar` | Existing projection matrix and the change to the far-plane distance in `persp_move_far`. |

- [`math\linear\glms_persp_move_far`](../../docs/core_catalog/bindings/math.lm2#L49026) — extend perspective projection matrix's far distance
- [`math\linear\glms_persp_move_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49027) — extend perspective projection matrix's far distance with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_move_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49028) — extend perspective projection matrix's far distance with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_persp_move_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49029) — extend perspective projection matrix's far distance with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_move_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49030) — extend perspective projection matrix's far distance with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_perspective`](../../docs/core_catalog/bindings/math.lm2#L49036) — set up perspective projection matrix
- [`math\linear\glms_perspective_default`](../../docs/core_catalog/bindings/math.lm2#L49037) — set up perspective projection matrix with default near/far and angle values
- [`math\linear\glms_perspective_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49038) — set up perspective projection matrix with default near/far and angle values with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_perspective_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49039) — set up perspective projection matrix with default near/far and angle values with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_perspective_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49040) — set up perspective projection matrix with default near/far and angle values with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_perspective_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49041) — set up perspective projection matrix with default near/far and angle values with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_perspective_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49042) — set up perspective projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_perspective_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49043) — set up perspective projection matrix with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_perspective_resize`](../../docs/core_catalog/bindings/math.lm2#L49044) — resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized
- [`math\linear\glms_perspective_resize_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49045) — resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_perspective_resize_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49046) — resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_perspective_resize_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49047) — resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_perspective_resize_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49048) — resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_perspective_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49049) — set up perspective projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_perspective_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49050) — set up perspective projection matrix with a right-hand coordinate system and a clip-space of [0, 1].


<a id="family-project"></a>
### Coordinate conversion

| Arguments | Meaning and use |
| --- | --- |
| `pos`, `v` | Three-component point: object coordinates for `project`, window coordinates for `unproject`. |
| `m`, `invMat` | 4 × 4 transform; `invMat` is already inverted. |
| `vp` | Viewport `[x, y, width, height]`. |

- [`math\linear\glms_project`](../../docs/core_catalog/bindings/math.lm2#L49053) — map object coordinates to window coordinates
- [`math\linear\glms_project_no`](../../docs/core_catalog/bindings/math.lm2#L49054) — map object coordinates to window coordinates
- [`math\linear\glms_project_z`](../../docs/core_catalog/bindings/math.lm2#L49055) — map object's z coordinate to window coordinates
- [`math\linear\glms_project_z_no`](../../docs/core_catalog/bindings/math.lm2#L49056) — map object's z coordinate to window coordinates
- [`math\linear\glms_project_z_zo`](../../docs/core_catalog/bindings/math.lm2#L49057) — map object's z coordinate to window coordinates
- [`math\linear\glms_project_zo`](../../docs/core_catalog/bindings/math.lm2#L49058) — map object coordinates to window coordinates
- [`math\linear\glms_unproject`](../../docs/core_catalog/bindings/math.lm2#L49142) — Map the specified viewport coordinates into the specified space. The matrix must contain the projection matrix.
- [`math\linear\glms_unprojecti`](../../docs/core_catalog/bindings/math.lm2#L49143) — Map the specified viewport coordinates into the specified space. The matrix must contain the projection matrix.
- [`math\linear\glms_unprojecti_no`](../../docs/core_catalog/bindings/math.lm2#L49144) — Map the specified viewport coordinates into the specified space. The matrix must contain the projection matrix.
- [`math\linear\glms_unprojecti_zo`](../../docs/core_catalog/bindings/math.lm2#L49145) — Map the specified viewport coordinates into the specified space. The matrix must contain the projection matrix.


[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
