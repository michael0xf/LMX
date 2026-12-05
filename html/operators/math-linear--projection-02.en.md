# Cameras and projections — 2

Cameras and projections — the cglm library.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Group: `math\linear`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Adapters](../../docs/core_catalog/bindings/extras_cglm.lm3) | [Catalog](../../docs/core_catalog/catalog/extras_cglm.lmx) |

<a id="purpose-projection"></a>
## Cameras and projections

View and projection matrices and conversion between screen and spatial coordinates.

- [`math\linear\glms_look_anyup_lh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2238) — set up view matrix with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_look_anyup_rh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2239) — set up view matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_look_anyup_rh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2240) — set up view matrix with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_look_lh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2241) — set up view matrix with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_look_lh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2242) — set up view matrix with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_look_rh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2243) — set up view matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_look_rh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2244) — set up view matrix with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_lookat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2245) — set up view matrix
- [`math\linear\glms_lookat_lh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2246) — set up view matrix with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_lookat_lh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2247) — set up view matrix with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_lookat_rh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2248) — set up view matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_lookat_rh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2249) — set up view matrix with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_ortho`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2367) — set up orthographic projection matrix
- [`math\linear\glms_ortho_aabb`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2368) — set up orthographic projection matrix using bounding box
- [`math\linear\glms_ortho_aabb_lh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2369) — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_ortho_aabb_lh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2370) — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_ortho_aabb_p`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2371) — set up orthographic projection matrix using bounding box
- [`math\linear\glms_ortho_aabb_p_lh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2372) — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_ortho_aabb_p_lh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2373) — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_ortho_aabb_p_rh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2374) — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_ortho_aabb_p_rh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2375) — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_ortho_aabb_pz`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2376) — set up orthographic projection matrix using bounding box
- [`math\linear\glms_ortho_aabb_pz_lh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2377) — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_ortho_aabb_pz_lh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2378) — set up orthographic projection matrix using bounding box with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_ortho_aabb_pz_rh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2379) — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_ortho_aabb_pz_rh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2380) — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_ortho_aabb_rh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2381) — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_ortho_aabb_rh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2382) — set up orthographic projection matrix using bounding box with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_ortho_default`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2383) — set up unit orthographic projection matrix
- [`math\linear\glms_ortho_default_lh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2384) — set up unit orthographic projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_ortho_default_lh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2385) — set up unit orthographic projection matrix with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_ortho_default_rh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2386) — set up unit orthographic projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_ortho_default_rh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2387) — set up unit orthographic projection matrix with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_ortho_default_s`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2388) — set up orthographic projection matrix with given CUBE size
- [`math\linear\glms_ortho_default_s_lh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2389) — set up orthographic projection matrix with given CUBE size with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_ortho_default_s_lh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2390) — set up orthographic projection matrix with given CUBE size with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_ortho_default_s_rh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2391) — set up orthographic projection matrix with given CUBE size with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_ortho_default_s_rh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2392) — set up orthographic projection matrix with given CUBE size with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_ortho_lh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2393) — set up orthographic projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_ortho_lh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2394) — set up orthographic projection matrix with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_ortho_rh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2395) — set up orthographic projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_ortho_rh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2396) — set up orthographic projection matrix with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_persp_aspect`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2400) — returns aspect ratio of perspective projection
- [`math\linear\glms_persp_aspect_lh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2401) — returns aspect ratio of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_aspect_lh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2402) — returns aspect ratio of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_persp_aspect_rh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2403) — returns aspect ratio of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_aspect_rh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2404) — returns aspect ratio of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_persp_decomp`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2405) — decomposes frustum values of perspective projection.
- [`math\linear\glms_persp_decomp_far`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2406) — decomposes far value of perspective projection.
- [`math\linear\glms_persp_decomp_far_lh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2407) — decomposes far value of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_decomp_far_lh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2408) — decomposes far value of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_persp_decomp_far_rh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2409) — decomposes far value of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_decomp_far_rh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2410) — decomposes far value of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_persp_decomp_lh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2411) — decomposes frustum values of perspective projection. with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_decomp_lh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2412) — decomposes frustum values of perspective projection. with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_persp_decomp_near`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2413) — decomposes near value of perspective projection.
- [`math\linear\glms_persp_decomp_near_lh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2414) — decomposes near value of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_decomp_near_lh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2415) — decomposes near value of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_persp_decomp_near_rh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2416) — decomposes near value of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_decomp_near_rh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2417) — decomposes near value of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_persp_decomp_rh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2418) — decomposes frustum values of perspective projection. with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_decomp_rh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2419) — decomposes frustum values of perspective projection. with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_persp_decomp_x`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2420) — decomposes left and right values of perspective projection. x stands for x axis (left / right axis)
- [`math\linear\glms_persp_decomp_x_lh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2421) — decomposes left and right values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. x stands for x axis (left / right axis)
- [`math\linear\glms_persp_decomp_x_lh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2422) — decomposes left and right values of perspective projection with a left-hand coordinate system and a clip-space of [0, 1]. x stands for x axis (left / right axis)
- [`math\linear\glms_persp_decomp_x_rh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2423) — decomposes left and right values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. x stands for x axis (left / right axis)
- [`math\linear\glms_persp_decomp_x_rh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2424) — decomposes left and right values of perspective projection with a right-hand coordinate system and a clip-space of [0, 1]. x stands for x axis (left / right axis)
- [`math\linear\glms_persp_decomp_y`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2425) — decomposes top and bottom values of perspective projection. y stands for y axis (top / bottom axis)
- [`math\linear\glms_persp_decomp_y_lh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2426) — decomposes top and bottom values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. y stands for y axis (top / bottom axis)
- [`math\linear\glms_persp_decomp_y_lh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2427) — decomposes top and bottom values of perspective projection with a left-hand coordinate system and a clip-space of [0, 1]. y stands for y axis (top / bottom axis)
- [`math\linear\glms_persp_decomp_y_rh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2428) — decomposes top and bottom values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. y stands for y axis (top / bottom axis)
- [`math\linear\glms_persp_decomp_y_rh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2429) — decomposes top and bottom values of perspective projection with a right-hand coordinate system and a clip-space of [0, 1]. y stands for y axis (top / bottom axis)
- [`math\linear\glms_persp_decomp_z`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2430) — decomposes near and far values of perspective projection. z stands for z axis (near / far axis)
- [`math\linear\glms_persp_decomp_z_lh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2431) — decomposes near and far values of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1]. z stands for z axis (near / far axis)
- [`math\linear\glms_persp_decomp_z_lh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2432) — decomposes near and far values of perspective projection with a left-hand coordinate system and a clip-space of [0, 1]. z stands for z axis (near / far axis)
- [`math\linear\glms_persp_decomp_z_rh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2433) — decomposes near and far values of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1]. z stands for z axis (near / far axis)
- [`math\linear\glms_persp_decomp_z_rh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2434) — decomposes near and far values of perspective projection with a right-hand coordinate system and a clip-space of [0, 1]. z stands for z axis (near / far axis)
- [`math\linear\glms_persp_decompv`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2435) — decomposes frustum values of perspective projection. this makes easy to get all values at once
- [`math\linear\glms_persp_decompv_lh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2436) — decomposes frustum values of perspective projection. this makes easy to get all values at once with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_decompv_lh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2437) — decomposes frustum values of perspective projection. this makes easy to get all values at once with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_persp_decompv_rh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2438) — decomposes frustum values of perspective projection. this makes easy to get all values at once with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_decompv_rh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2439) — decomposes frustum values of perspective projection. this makes easy to get all values at once with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_persp_fovy`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2440) — returns field of view angle along the Y-axis (in radians)
- [`math\linear\glms_persp_fovy_lh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2441) — returns field of view angle along the Y-axis (in radians) with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_fovy_lh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2442) — returns field of view angle along the Y-axis (in radians) with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_persp_fovy_rh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2443) — returns field of view angle along the Y-axis (in radians) with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_fovy_rh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2444) — returns field of view angle along the Y-axis (in radians) with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_persp_move_far`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2445) — extend perspective projection matrix's far distance
- [`math\linear\glms_persp_move_far_lh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2446) — extend perspective projection matrix's far distance with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_move_far_lh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2447) — extend perspective projection matrix's far distance with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_persp_move_far_rh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2448) — extend perspective projection matrix's far distance with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_move_far_rh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2449) — extend perspective projection matrix's far distance with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_persp_sizes`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2450) — returns sizes of near and far planes of perspective projection
- [`math\linear\glms_persp_sizes_lh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2451) — returns sizes of near and far planes of perspective projection with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_sizes_lh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2452) — returns sizes of near and far planes of perspective projection with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_persp_sizes_rh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2453) — returns sizes of near and far planes of perspective projection with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_persp_sizes_rh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2454) — returns sizes of near and far planes of perspective projection with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_perspective`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2455) — set up perspective projection matrix
- [`math\linear\glms_perspective_default`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2456) — set up perspective projection matrix with default near/far and angle values
- [`math\linear\glms_perspective_default_lh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2457) — set up perspective projection matrix with default near/far and angle values with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_perspective_default_lh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2458) — set up perspective projection matrix with default near/far and angle values with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_perspective_default_rh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2459) — set up perspective projection matrix with default near/far and angle values with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_perspective_default_rh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2460) — set up perspective projection matrix with default near/far and angle values with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_perspective_lh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2461) — set up perspective projection matrix with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_perspective_lh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2462) — set up perspective projection matrix with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_perspective_resize`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2463) — resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized
- [`math\linear\glms_perspective_resize_lh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2464) — resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized with a left-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_perspective_resize_lh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2465) — resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized with a left-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_perspective_resize_rh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2466) — resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_perspective_resize_rh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2467) — resize perspective matrix by aspect ratio ( width / height ) this makes very easy to resize proj matrix when window /viewport reized with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_perspective_rh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2468) — set up perspective projection matrix with a right-hand coordinate system and a clip-space of [-1, 1].
- [`math\linear\glms_perspective_rh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2469) — set up perspective projection matrix with a right-hand coordinate system and a clip-space of [0, 1].
- [`math\linear\glms_project`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2472) — map object coordinates to window coordinates
- [`math\linear\glms_project_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2473) — map object coordinates to window coordinates
- [`math\linear\glms_project_z`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2474) — map object's z coordinate to window coordinates
- [`math\linear\glms_project_z_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2475) — map object's z coordinate to window coordinates
- [`math\linear\glms_project_z_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2476) — map object's z coordinate to window coordinates
- [`math\linear\glms_project_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2477) — map object coordinates to window coordinates
- [`math\linear\glms_unproject`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2563) — Map the specified viewport coordinates into the specified space. The matrix must contain the projection matrix.
- [`math\linear\glms_unprojecti`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2564) — Map the specified viewport coordinates into the specified space. The matrix must contain the projection matrix.
- [`math\linear\glms_unprojecti_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2565) — Map the specified viewport coordinates into the specified space. The matrix must contain the projection matrix.
- [`math\linear\glms_unprojecti_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2566) — Map the specified viewport coordinates into the specified space. The matrix must contain the projection matrix.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
