# Cameras and projections — 1

Cameras and projections — the cglm library.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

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

- `math\linear\glm_aabb_frustum` — check if AABB intersects with frustum planes
- `math\linear\glm_frustum` — set up perspective projection matrix
- `math\linear\glm_frustum_box` — finds bounding box of frustum relative to given matrix e.g. view mat
- `math\linear\glm_frustum_center` — finds center of view frustum
- `math\linear\glm_frustum_corners` — extracts view frustum corners using clip-space coordinates
- `math\linear\glm_frustum_corners_at` — finds planes corners which is between near and far planes (parallel)
- `math\linear\glm_frustum_lh_no` — set up perspective peprojection matrix with a left-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glm_frustum_lh_zo` — set up perspective peprojection matrix with a left-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glm_frustum_planes` — extracts view frustum planes
- `math\linear\glm_frustum_rh_no` — set up perspective peprojection matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glm_frustum_rh_zo` — set up perspective peprojection matrix with a right-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glm_persp_move_far` — extend perspective projection matrix's far distance
- `math\linear\glm_persp_move_far_lh_no` — extend perspective projection matrix's far distance with a left-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glm_persp_move_far_lh_zo` — extend perspective projection matrix's far distance with a left-hand coordinate system and a clip-space with depth values from zero to one.
- `math\linear\glm_persp_move_far_rh_no` — extend perspective projection matrix's far distance with a right-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glm_persp_move_far_rh_zo` — extend perspective projection matrix's far distance with a right-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glm_perspective` — set up perspective projection matrix
- `math\linear\glm_perspective_default` — set up perspective projection matrix with default near/far and angle values
- `math\linear\glm_perspective_default_infinite` — set up infinite perspective projection matrix with default near and angle values
- `math\linear\glm_perspective_default_infinite_lh_no` — set up infinite perspective projection matrix with default near and angle values with a left-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glm_perspective_default_infinite_lh_zo` — set up infinite perspective projection matrix with default near and angle values with a left-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glm_perspective_default_infinite_rh_no` — set up infinite perspective projection matrix with default near and angle values with a right-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glm_perspective_default_infinite_rh_zo` — set up infinite perspective projection matrix with default near and angle values with a right-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glm_perspective_default_lh_no` — set up perspective projection matrix with default near/far and angle values with a left-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glm_perspective_default_lh_zo` — set up perspective projection matrix with default near/far and angle values with a left-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glm_perspective_default_rh_no` — set up perspective projection matrix with default near/far and angle values with a right-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glm_perspective_default_rh_zo` — set up perspective projection matrix with default near/far and angle values with a right-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glm_perspective_infinite` — set up perspective projection matrix with infinite far plane
- `math\linear\glm_perspective_infinite_lh_no` — set up infinite perspective projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glm_perspective_infinite_lh_zo` — set up infinite perspective projection matrix with a left-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glm_perspective_infinite_rh_no` — set up infinite perspective projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glm_perspective_infinite_rh_zo` — set up infinite perspective projection matrix with a right-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glm_perspective_lh_no` — set up perspective projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glm_perspective_lh_zo` — set up perspective projection matrix with a left-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glm_perspective_resize` — resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized
- `math\linear\glm_perspective_resize_lh_no` — resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport resized with a left-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glm_perspective_resize_lh_zo` — resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized
- `math\linear\glm_perspective_resize_rh_no` — resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport resized with a right-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glm_perspective_resize_rh_zo` — resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport resized with a right-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glm_perspective_rh_no` — set up perspective projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glm_perspective_rh_zo` — set up perspective projection matrix with a right-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glmc_aabb_frustum`
- `math\linear\glmc_frustum`
- `math\linear\glmc_frustum_box`
- `math\linear\glmc_frustum_center`
- `math\linear\glmc_frustum_corners`
- `math\linear\glmc_frustum_corners_at`
- `math\linear\glmc_frustum_lh_no`
- `math\linear\glmc_frustum_lh_zo`
- `math\linear\glmc_frustum_planes`
- `math\linear\glmc_frustum_rh_no`
- `math\linear\glmc_frustum_rh_zo`
- `math\linear\glmc_persp_move_far`
- `math\linear\glmc_persp_move_far_lh_no`
- `math\linear\glmc_persp_move_far_lh_zo`
- `math\linear\glmc_persp_move_far_rh_no`
- `math\linear\glmc_persp_move_far_rh_zo`
- `math\linear\glmc_perspective`
- `math\linear\glmc_perspective_default`
- `math\linear\glmc_perspective_default_infinite`
- `math\linear\glmc_perspective_infinite`
- `math\linear\glmc_perspective_lh_no`
- `math\linear\glmc_perspective_lh_zo`
- `math\linear\glmc_perspective_resize`
- `math\linear\glmc_perspective_resize_lh_no`
- `math\linear\glmc_perspective_resize_lh_zo`
- `math\linear\glmc_perspective_resize_rh_no`
- `math\linear\glmc_perspective_resize_rh_zo`
- `math\linear\glmc_perspective_rh_no`
- `math\linear\glmc_perspective_rh_zo`
- `math\linear\glms_aabb_frustum`
- `math\linear\glms_frustum` — set up perspective peprojection matrix
- `math\linear\glms_frustum_box` — finds bounding box of frustum relative to given matrix e.g. view mat
- `math\linear\glms_frustum_center` — finds center of view frustum
- `math\linear\glms_frustum_corners` — extracts view frustum corners using clip-space coordinates
- `math\linear\glms_frustum_corners_at` — finds planes corners which is between near and far planes (parallel)
- `math\linear\glms_frustum_lh_no` — set up perspective peprojection matrix with a left-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glms_frustum_lh_zo` — set up perspective peprojection matrix with a left-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glms_frustum_planes` — extracts view frustum planes
- `math\linear\glms_frustum_rh_no` — set up perspective peprojection matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glms_frustum_rh_zo` — set up perspective peprojection matrix with a right-hand coordinate system and a clip-space of [0, 1].


<a id="family-view"></a>
### Camera placement and view matrix

- `math\linear\glm_look` — set up view matrix
- `math\linear\glm_look_anyup` — set up view matrix
- `math\linear\glm_look_anyup_lh` — set up view matrix with left handed coordinate system
- `math\linear\glm_look_anyup_lh_no` — set up view matrix with left handed coordinate system.
- `math\linear\glm_look_anyup_lh_zo` — set up view matrix with left handed coordinate system.
- `math\linear\glm_look_anyup_rh` — set up view matrix with right handed coordinate system.
- `math\linear\glm_look_anyup_rh_no` — set up view matrix with right handed coordinate system.
- `math\linear\glm_look_anyup_rh_zo` — set up view matrix with right handed coordinate system.
- `math\linear\glm_look_lh` — set up view matrix with left handed coordinate system
- `math\linear\glm_look_lh_no` — set up view matrix with left handed coordinate system.
- `math\linear\glm_look_lh_zo` — set up view matrix with left handed coordinate system.
- `math\linear\glm_look_rh` — set up view matrix with right handed coordinate system.
- `math\linear\glm_look_rh_no` — set up view matrix with right handed coordinate system.
- `math\linear\glm_look_rh_zo` — set up view matrix with right handed coordinate system.
- `math\linear\glm_lookat` — set up view matrix
- `math\linear\glm_lookat_lh` — set up view matrix (LH)
- `math\linear\glm_lookat_lh_no` — set up view matrix with left handed coordinate system.
- `math\linear\glm_lookat_lh_zo` — set up view matrix with left handed coordinate system.
- `math\linear\glm_lookat_rh` — set up view matrix with right handed coordinate system.
- `math\linear\glm_lookat_rh_no` — set up view matrix with right handed coordinate system.
- `math\linear\glm_lookat_rh_zo` — set up view matrix with right handed coordinate system.
- `math\linear\glmc_look`
- `math\linear\glmc_look_anyup`
- `math\linear\glmc_look_anyup_lh_no`
- `math\linear\glmc_look_anyup_lh_zo`
- `math\linear\glmc_look_anyup_rh_no`
- `math\linear\glmc_look_anyup_rh_zo`
- `math\linear\glmc_look_lh_no`
- `math\linear\glmc_look_lh_zo`
- `math\linear\glmc_look_rh_no`
- `math\linear\glmc_look_rh_zo`
- `math\linear\glmc_lookat`
- `math\linear\glmc_lookat_lh_no`
- `math\linear\glmc_lookat_lh_zo`
- `math\linear\glmc_lookat_rh_no`
- `math\linear\glmc_lookat_rh_zo`
- `math\linear\glms_look` — set up view matrix
- `math\linear\glms_look_anyup` — set up view matrix
- `math\linear\glms_look_anyup_lh_no` — set up view matrix with a left-hand coordinate system and a clip-space of [-1, 1].


<a id="family-ortho"></a>
### Orthographic projection

- `math\linear\glm_ortho` — set up orthographic projection matrix
- `math\linear\glm_ortho_aabb` — set up orthographic projection matrix using bounding box
- `math\linear\glm_ortho_aabb_lh_no` — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glm_ortho_aabb_lh_zo` — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glm_ortho_aabb_p` — set up orthographic projection matrix using bounding box
- `math\linear\glm_ortho_aabb_p_lh_no` — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glm_ortho_aabb_p_lh_zo` — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glm_ortho_aabb_p_rh_no` — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glm_ortho_aabb_p_rh_zo` — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space with depth values from zero to one.
- `math\linear\glm_ortho_aabb_pz` — set up orthographic projection matrix using bounding box
- `math\linear\glm_ortho_aabb_pz_lh_no` — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glm_ortho_aabb_pz_lh_zo` — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glm_ortho_aabb_pz_rh_no` — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glm_ortho_aabb_pz_rh_zo` — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space with depth values from zero to one.
- `math\linear\glm_ortho_aabb_rh_no` — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glm_ortho_aabb_rh_zo` — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space with depth values from zero to one.
- `math\linear\glm_ortho_default` — set up unit orthographic projection matrix
- `math\linear\glm_ortho_default_lh_no` — set up unit orthographic projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glm_ortho_default_lh_zo` — set up unit orthographic projection matrix with a left-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glm_ortho_default_rh_no` — set up unit orthographic projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glm_ortho_default_rh_zo` — set up unit orthographic projection matrix with a right-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glm_ortho_default_s` — set up orthographic projection matrix with given CUBE size
- `math\linear\glm_ortho_default_s_lh_no` — set up orthographic projection matrix with given CUBE size with a left-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glm_ortho_default_s_lh_zo` — set up orthographic projection matrix with given CUBE size with a left-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glm_ortho_default_s_rh_no` — set up orthographic projection matrix with given CUBE size with a right-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glm_ortho_default_s_rh_zo` — set up orthographic projection matrix with given CUBE size with a right-hand coordinate system and a clip-space with depth values from zero to one.
- `math\linear\glm_ortho_lh_no` — set up orthographic projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glm_ortho_lh_zo` — set up orthographic projection matrix with a left-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glm_ortho_rh_no` — set up orthographic projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glm_ortho_rh_zo` — set up orthographic projection matrix with a right-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glmc_ortho`
- `math\linear\glmc_ortho_aabb`
- `math\linear\glmc_ortho_aabb_lh_no`
- `math\linear\glmc_ortho_aabb_lh_zo`
- `math\linear\glmc_ortho_aabb_p`
- `math\linear\glmc_ortho_aabb_p_lh_no`
- `math\linear\glmc_ortho_aabb_p_lh_zo`
- `math\linear\glmc_ortho_aabb_p_rh_no`
- `math\linear\glmc_ortho_aabb_p_rh_zo`
- `math\linear\glmc_ortho_aabb_pz`
- `math\linear\glmc_ortho_aabb_pz_lh_no`
- `math\linear\glmc_ortho_aabb_pz_lh_zo`
- `math\linear\glmc_ortho_aabb_pz_rh_no`
- `math\linear\glmc_ortho_aabb_pz_rh_zo`
- `math\linear\glmc_ortho_aabb_rh_no`
- `math\linear\glmc_ortho_aabb_rh_zo`
- `math\linear\glmc_ortho_default`
- `math\linear\glmc_ortho_default_lh_no`
- `math\linear\glmc_ortho_default_lh_zo`
- `math\linear\glmc_ortho_default_rh_no`
- `math\linear\glmc_ortho_default_rh_zo`
- `math\linear\glmc_ortho_default_s`
- `math\linear\glmc_ortho_default_s_lh_no`
- `math\linear\glmc_ortho_default_s_lh_zo`
- `math\linear\glmc_ortho_default_s_rh_no`
- `math\linear\glmc_ortho_default_s_rh_zo`
- `math\linear\glmc_ortho_lh_no`
- `math\linear\glmc_ortho_lh_zo`
- `math\linear\glmc_ortho_rh_no`
- `math\linear\glmc_ortho_rh_zo`


<a id="family-decompose"></a>
### Parameters of an existing transform

- `math\linear\glm_persp_aspect` — returns aspect ratio of perspective projection
- `math\linear\glm_persp_aspect_lh_no` — returns aspect ratio of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glm_persp_aspect_lh_zo` — returns aspect ratio of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glm_persp_aspect_rh_no` — returns aspect ratio of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glm_persp_aspect_rh_zo` — returns aspect ratio of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glm_persp_decomp` — decomposes frustum values of perspective projection.
- `math\linear\glm_persp_decomp_far` — decomposes far value of perspective projection.
- `math\linear\glm_persp_decomp_far_lh_no` — decomposes far value of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glm_persp_decomp_far_lh_zo` — decomposes far value of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glm_persp_decomp_far_rh_no` — decomposes far value of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glm_persp_decomp_far_rh_zo` — decomposes far value of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glm_persp_decomp_lh_no` — decomposes frustum values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glm_persp_decomp_lh_zo` — decomposes frustum values of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glm_persp_decomp_near` — decomposes near value of perspective projection.
- `math\linear\glm_persp_decomp_near_lh_no` — decomposes near value of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glm_persp_decomp_near_lh_zo` — decomposes near value of perspective projection with angle values with a left-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glm_persp_decomp_near_rh_no` — decomposes near value of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glm_persp_decomp_near_rh_zo` — decomposes near value of perspective projection with angle values with a right-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glm_persp_decomp_rh_no` — decomposes frustum values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glm_persp_decomp_rh_zo` — decomposes frustum values of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glm_persp_decomp_x` — decomposes left and right values of perspective projection. x stands for x axis (left / right axis)
- `math\linear\glm_persp_decomp_x_lh_no` — decomposes left and right values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. x stands for x axis (left / right axis)
- `math\linear\glm_persp_decomp_x_lh_zo` — decomposes left and right values of perspective projection (ZO). x stands for x axis (left / right axis)
- `math\linear\glm_persp_decomp_x_rh_no` — decomposes left and right values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. x stands for x axis (left / right axis)
- `math\linear\glm_persp_decomp_x_rh_zo` — decomposes left and right values of perspective projection (ZO). x stands for x axis (left / right axis)
- `math\linear\glm_persp_decomp_y` — decomposes top and bottom values of perspective projection. y stands for y axis (top / bottom axis)
- `math\linear\glm_persp_decomp_y_lh_no` — decomposes top and bottom values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. y stands for y axis (top / bottom axis)
- `math\linear\glm_persp_decomp_y_lh_zo` — decomposes top and bottom values of perspective projection with angle values with a left-hand coordinate system and a clip-space of [0, 1]. y stands for y axis (top / bottom axis)
- `math\linear\glm_persp_decomp_y_rh_no` — decomposes top and bottom values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. y stands for y axis (top / bottom axis)
- `math\linear\glm_persp_decomp_y_rh_zo` — decomposes top and bottom values of perspective projection with angle values with a right-hand coordinate system and a clip-space of [0, 1]. y stands for y axis (top / bottom axis)
- `math\linear\glm_persp_decomp_z` — decomposes near and far values of perspective projection. z stands for z axis (near / far axis)
- `math\linear\glm_persp_decomp_z_lh_no` — decomposes near and far values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. z stands for z axis (near / far axis)
- `math\linear\glm_persp_decomp_z_lh_zo` — decomposes near and far values of perspective projection with angle values with a left-hand coordinate system and a clip-space of [0, 1]. z stands for z axis (near / far axis)
- `math\linear\glm_persp_decomp_z_rh_no` — decomposes near and far values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. z stands for z axis (near / far axis)
- `math\linear\glm_persp_decomp_z_rh_zo` — decomposes near and far values of perspective projection with angle values with a right-hand coordinate system and a clip-space of [0, 1]. z stands for z axis (near / far axis)
- `math\linear\glm_persp_decompv` — decomposes frustum values of perspective projection. this makes easy to get all values at once
- `math\linear\glm_persp_decompv_lh_no` — decomposes frustum values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. this makes easy to get all values at once
- `math\linear\glm_persp_decompv_lh_zo` — decomposes frustum values of perspective projection with a left-hand coordinate system and a clip-space of [0, 1]. this makes easy to get all values at once
- `math\linear\glm_persp_decompv_rh_no` — decomposes frustum values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. this makes easy to get all values at once
- `math\linear\glm_persp_decompv_rh_zo` — decomposes frustum values of perspective projection with a right-hand coordinate system and a clip-space of [0, 1]. this makes easy to get all values at once
- `math\linear\glm_persp_fovy` — returns field of view angle along the Y-axis (in radians)
- `math\linear\glm_persp_fovy_lh_no` — returns field of view angle along the Y-axis (in radians) with a left-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glm_persp_fovy_lh_zo` — returns field of view angle along the Y-axis (in radians) with a left-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glm_persp_fovy_rh_no` — returns field of view angle along the Y-axis (in radians) with a right-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glm_persp_fovy_rh_zo` — returns field of view angle along the Y-axis (in radians) with a right-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glm_persp_sizes` — returns sizes of near and far planes of perspective projection
- `math\linear\glm_persp_sizes_lh_no` — returns sizes of near and far planes of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glm_persp_sizes_lh_zo` — returns sizes of near and far planes of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glm_persp_sizes_rh_no` — returns sizes of near and far planes of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glm_persp_sizes_rh_zo` — returns sizes of near and far planes of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glmc_persp_aspect`
- `math\linear\glmc_persp_aspect_lh_no`
- `math\linear\glmc_persp_aspect_lh_zo`
- `math\linear\glmc_persp_aspect_rh_no`
- `math\linear\glmc_persp_aspect_rh_zo`
- `math\linear\glmc_persp_decomp`
- `math\linear\glmc_persp_decomp_far`
- `math\linear\glmc_persp_decomp_far_lh_no`
- `math\linear\glmc_persp_decomp_far_lh_zo`
- `math\linear\glmc_persp_decomp_far_rh_no`
- `math\linear\glmc_persp_decomp_far_rh_zo`
- `math\linear\glmc_persp_decomp_lh_no`
- `math\linear\glmc_persp_decomp_lh_zo`
- `math\linear\glmc_persp_decomp_near`
- `math\linear\glmc_persp_decomp_near_lh_no`
- `math\linear\glmc_persp_decomp_near_lh_zo`
- `math\linear\glmc_persp_decomp_near_rh_no`
- `math\linear\glmc_persp_decomp_near_rh_zo`
- `math\linear\glmc_persp_decomp_rh_no`
- `math\linear\glmc_persp_decomp_rh_zo`
- `math\linear\glmc_persp_decomp_x`
- `math\linear\glmc_persp_decomp_x_lh_no`
- `math\linear\glmc_persp_decomp_x_lh_zo`
- `math\linear\glmc_persp_decomp_x_rh_no`
- `math\linear\glmc_persp_decomp_x_rh_zo`
- `math\linear\glmc_persp_decomp_y`
- `math\linear\glmc_persp_decomp_y_lh_no`
- `math\linear\glmc_persp_decomp_y_lh_zo`
- `math\linear\glmc_persp_decomp_y_rh_no`
- `math\linear\glmc_persp_decomp_y_rh_zo`
- `math\linear\glmc_persp_decomp_z`
- `math\linear\glmc_persp_decomp_z_lh_no`
- `math\linear\glmc_persp_decomp_z_lh_zo`
- `math\linear\glmc_persp_decomp_z_rh_no`
- `math\linear\glmc_persp_decomp_z_rh_zo`
- `math\linear\glmc_persp_decompv`
- `math\linear\glmc_persp_decompv_lh_no`
- `math\linear\glmc_persp_decompv_lh_zo`
- `math\linear\glmc_persp_decompv_rh_no`
- `math\linear\glmc_persp_decompv_rh_zo`
- `math\linear\glmc_persp_fovy`
- `math\linear\glmc_persp_fovy_lh_no`
- `math\linear\glmc_persp_fovy_lh_zo`
- `math\linear\glmc_persp_fovy_rh_no`
- `math\linear\glmc_persp_fovy_rh_zo`
- `math\linear\glmc_persp_sizes`
- `math\linear\glmc_persp_sizes_lh_no`
- `math\linear\glmc_persp_sizes_lh_zo`
- `math\linear\glmc_persp_sizes_rh_no`
- `math\linear\glmc_persp_sizes_rh_zo`


<a id="family-project"></a>
### Coordinate conversion

- `math\linear\glm_project` — map object coordinates to window coordinates
- `math\linear\glm_project_no` — map object coordinates to window coordinates
- `math\linear\glm_project_z` — map object's z coordinate to window coordinates
- `math\linear\glm_project_z_no` — map object's z coordinate to window coordinates
- `math\linear\glm_project_z_zo` — map object's z coordinate to window coordinates
- `math\linear\glm_project_zo` — map object coordinates to window coordinates
- `math\linear\glm_unproject` — Map the specified viewport coordinates into the specified space. The matrix must contain the projection matrix.
- `math\linear\glm_unprojecti` — Map the specified viewport coordinates into the specified space. The matrix must contain the projection matrix.
- `math\linear\glm_unprojecti_no` — Map the specified viewport coordinates into the specified space. The matrix must contain the projection matrix.
- `math\linear\glm_unprojecti_zo` — Map the specified viewport coordinates into the specified space. The matrix must contain the projection matrix.
- `math\linear\glmc_project`
- `math\linear\glmc_project_no`
- `math\linear\glmc_project_z`
- `math\linear\glmc_project_z_no`
- `math\linear\glmc_project_z_zo`
- `math\linear\glmc_project_zo`
- `math\linear\glmc_unproject`
- `math\linear\glmc_unprojecti`
- `math\linear\glmc_unprojecti_no`
- `math\linear\glmc_unprojecti_zo`


[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
