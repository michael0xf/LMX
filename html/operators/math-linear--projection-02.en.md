# Cameras and projections — 2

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


<a id="family-view"></a>
### Camera placement and view matrix

- `math\linear\glms_look_anyup_lh_zo` — set up view matrix with a left-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glms_look_anyup_rh_no` — set up view matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glms_look_anyup_rh_zo` — set up view matrix with a right-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glms_look_lh_no` — set up view matrix with a left-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glms_look_lh_zo` — set up view matrix with a left-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glms_look_rh_no` — set up view matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glms_look_rh_zo` — set up view matrix with a right-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glms_lookat` — set up view matrix
- `math\linear\glms_lookat_lh_no` — set up view matrix with a left-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glms_lookat_lh_zo` — set up view matrix with a left-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glms_lookat_rh_no` — set up view matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glms_lookat_rh_zo` — set up view matrix with a right-hand coordinate system and a clip-space of [0, 1].


<a id="family-ortho"></a>
### Orthographic projection

- `math\linear\glms_ortho` — set up orthographic projection matrix
- `math\linear\glms_ortho_aabb` — set up orthographic projection matrix using bounding box
- `math\linear\glms_ortho_aabb_lh_no` — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glms_ortho_aabb_lh_zo` — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glms_ortho_aabb_p` — set up orthographic projection matrix using bounding box
- `math\linear\glms_ortho_aabb_p_lh_no` — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glms_ortho_aabb_p_lh_zo` — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glms_ortho_aabb_p_rh_no` — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glms_ortho_aabb_p_rh_zo` — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glms_ortho_aabb_pz` — set up orthographic projection matrix using bounding box
- `math\linear\glms_ortho_aabb_pz_lh_no` — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glms_ortho_aabb_pz_lh_zo` — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glms_ortho_aabb_pz_rh_no` — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glms_ortho_aabb_pz_rh_zo` — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glms_ortho_aabb_rh_no` — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glms_ortho_aabb_rh_zo` — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glms_ortho_default` — set up unit orthographic projection matrix
- `math\linear\glms_ortho_default_lh_no` — set up unit orthographic projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glms_ortho_default_lh_zo` — set up unit orthographic projection matrix with a left-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glms_ortho_default_rh_no` — set up unit orthographic projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glms_ortho_default_rh_zo` — set up unit orthographic projection matrix with a right-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glms_ortho_default_s` — set up orthographic projection matrix with given CUBE size
- `math\linear\glms_ortho_default_s_lh_no` — set up orthographic projection matrix with given CUBE size with a left-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glms_ortho_default_s_lh_zo` — set up orthographic projection matrix with given CUBE size with a left-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glms_ortho_default_s_rh_no` — set up orthographic projection matrix with given CUBE size with a right-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glms_ortho_default_s_rh_zo` — set up orthographic projection matrix with given CUBE size with a right-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glms_ortho_lh_no` — set up orthographic projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glms_ortho_lh_zo` — set up orthographic projection matrix with a left-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glms_ortho_rh_no` — set up orthographic projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glms_ortho_rh_zo` — set up orthographic projection matrix with a right-hand coordinate system and a clip-space of [0, 1].


<a id="family-decompose"></a>
### Parameters of an existing transform

- `math\linear\glms_persp_aspect` — returns aspect ratio of perspective projection
- `math\linear\glms_persp_aspect_lh_no` — returns aspect ratio of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glms_persp_aspect_lh_zo` — returns aspect ratio of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glms_persp_aspect_rh_no` — returns aspect ratio of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glms_persp_aspect_rh_zo` — returns aspect ratio of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glms_persp_decomp` — decomposes frustum values of perspective projection.
- `math\linear\glms_persp_decomp_far` — decomposes far value of perspective projection.
- `math\linear\glms_persp_decomp_far_lh_no` — decomposes far value of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glms_persp_decomp_far_lh_zo` — decomposes far value of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glms_persp_decomp_far_rh_no` — decomposes far value of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glms_persp_decomp_far_rh_zo` — decomposes far value of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glms_persp_decomp_lh_no` — decomposes frustum values of perspective projection. with a left-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glms_persp_decomp_lh_zo` — decomposes frustum values of perspective projection. with a left-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glms_persp_decomp_near` — decomposes near value of perspective projection.
- `math\linear\glms_persp_decomp_near_lh_no` — decomposes near value of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glms_persp_decomp_near_lh_zo` — decomposes near value of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glms_persp_decomp_near_rh_no` — decomposes near value of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glms_persp_decomp_near_rh_zo` — decomposes near value of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glms_persp_decomp_rh_no` — decomposes frustum values of perspective projection. with a right-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glms_persp_decomp_rh_zo` — decomposes frustum values of perspective projection. with a right-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glms_persp_decomp_x` — decomposes left and right values of perspective projection. x stands for x axis (left / right axis)
- `math\linear\glms_persp_decomp_x_lh_no` — decomposes left and right values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. x stands for x axis (left / right axis)
- `math\linear\glms_persp_decomp_x_lh_zo` — decomposes left and right values of perspective projection with a left-hand coordinate system and a clip-space of [0, 1]. x stands for x axis (left / right axis)
- `math\linear\glms_persp_decomp_x_rh_no` — decomposes left and right values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. x stands for x axis (left / right axis)
- `math\linear\glms_persp_decomp_x_rh_zo` — decomposes left and right values of perspective projection with a right-hand coordinate system and a clip-space of [0, 1]. x stands for x axis (left / right axis)
- `math\linear\glms_persp_decomp_y` — decomposes top and bottom values of perspective projection. y stands for y axis (top / bottom axis)
- `math\linear\glms_persp_decomp_y_lh_no` — decomposes top and bottom values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. y stands for y axis (top / bottom axis)
- `math\linear\glms_persp_decomp_y_lh_zo` — decomposes top and bottom values of perspective projection with a left-hand coordinate system and a clip-space of [0, 1]. y stands for y axis (top / bottom axis)
- `math\linear\glms_persp_decomp_y_rh_no` — decomposes top and bottom values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. y stands for y axis (top / bottom axis)
- `math\linear\glms_persp_decomp_y_rh_zo` — decomposes top and bottom values of perspective projection with a right-hand coordinate system and a clip-space of [0, 1]. y stands for y axis (top / bottom axis)
- `math\linear\glms_persp_decomp_z` — decomposes near and far values of perspective projection. z stands for z axis (near / far axis)
- `math\linear\glms_persp_decomp_z_lh_no` — decomposes near and far values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. z stands for z axis (near / far axis)
- `math\linear\glms_persp_decomp_z_lh_zo` — decomposes near and far values of perspective projection with a left-hand coordinate system and a clip-space of [0, 1]. z stands for z axis (near / far axis)
- `math\linear\glms_persp_decomp_z_rh_no` — decomposes near and far values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. z stands for z axis (near / far axis)
- `math\linear\glms_persp_decomp_z_rh_zo` — decomposes near and far values of perspective projection with a right-hand coordinate system and a clip-space of [0, 1]. z stands for z axis (near / far axis)
- `math\linear\glms_persp_decompv` — decomposes frustum values of perspective projection. this makes easy to get all values at once
- `math\linear\glms_persp_decompv_lh_no` — decomposes frustum values of perspective projection. this makes easy to get all values at once with a left-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glms_persp_decompv_lh_zo` — decomposes frustum values of perspective projection. this makes easy to get all values at once with a left-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glms_persp_decompv_rh_no` — decomposes frustum values of perspective projection. this makes easy to get all values at once with a right-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glms_persp_decompv_rh_zo` — decomposes frustum values of perspective projection. this makes easy to get all values at once with a right-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glms_persp_fovy` — returns field of view angle along the Y-axis (in radians)
- `math\linear\glms_persp_fovy_lh_no` — returns field of view angle along the Y-axis (in radians) with a left-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glms_persp_fovy_lh_zo` — returns field of view angle along the Y-axis (in radians) with a left-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glms_persp_fovy_rh_no` — returns field of view angle along the Y-axis (in radians) with a right-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glms_persp_fovy_rh_zo` — returns field of view angle along the Y-axis (in radians) with a right-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glms_persp_sizes` — returns sizes of near and far planes of perspective projection
- `math\linear\glms_persp_sizes_lh_no` — returns sizes of near and far planes of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glms_persp_sizes_lh_zo` — returns sizes of near and far planes of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glms_persp_sizes_rh_no` — returns sizes of near and far planes of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glms_persp_sizes_rh_zo` — returns sizes of near and far planes of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].


<a id="family-perspective"></a>
### Perspective projection

- `math\linear\glms_persp_move_far` — extend perspective projection matrix's far distance
- `math\linear\glms_persp_move_far_lh_no` — extend perspective projection matrix's far distance with a left-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glms_persp_move_far_lh_zo` — extend perspective projection matrix's far distance with a left-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glms_persp_move_far_rh_no` — extend perspective projection matrix's far distance with a right-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glms_persp_move_far_rh_zo` — extend perspective projection matrix's far distance with a right-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glms_perspective` — set up perspective projection matrix
- `math\linear\glms_perspective_default` — set up perspective projection matrix with default near/far and angle values
- `math\linear\glms_perspective_default_lh_no` — set up perspective projection matrix with default near/far and angle values with a left-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glms_perspective_default_lh_zo` — set up perspective projection matrix with default near/far and angle values with a left-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glms_perspective_default_rh_no` — set up perspective projection matrix with default near/far and angle values with a right-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glms_perspective_default_rh_zo` — set up perspective projection matrix with default near/far and angle values with a right-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glms_perspective_lh_no` — set up perspective projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glms_perspective_lh_zo` — set up perspective projection matrix with a left-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glms_perspective_resize` — resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized
- `math\linear\glms_perspective_resize_lh_no` — resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized with a left-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glms_perspective_resize_lh_zo` — resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized with a left-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glms_perspective_resize_rh_no` — resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized with a right-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glms_perspective_resize_rh_zo` — resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized with a right-hand coordinate system and a clip-space of [0, 1].
- `math\linear\glms_perspective_rh_no` — set up perspective projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- `math\linear\glms_perspective_rh_zo` — set up perspective projection matrix with a right-hand coordinate system and a clip-space of [0, 1].


<a id="family-project"></a>
### Coordinate conversion

- `math\linear\glms_project` — map object coordinates to window coordinates
- `math\linear\glms_project_no` — map object coordinates to window coordinates
- `math\linear\glms_project_z` — map object's z coordinate to window coordinates
- `math\linear\glms_project_z_no` — map object's z coordinate to window coordinates
- `math\linear\glms_project_z_zo` — map object's z coordinate to window coordinates
- `math\linear\glms_project_zo` — map object coordinates to window coordinates
- `math\linear\glms_unproject` — Map the specified viewport coordinates into the specified space. The matrix must contain the projection matrix.
- `math\linear\glms_unprojecti` — Map the specified viewport coordinates into the specified space. The matrix must contain the projection matrix.
- `math\linear\glms_unprojecti_no` — Map the specified viewport coordinates into the specified space. The matrix must contain the projection matrix.
- `math\linear\glms_unprojecti_zo` — Map the specified viewport coordinates into the specified space. The matrix must contain the projection matrix.


[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
