# Bounds, intersections and visibility

Bounds, intersections and visibility — the cglm and libfixmatrix libraries.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\linear`.

Bounding volumes simplify object selection: an AABB specifies axis intervals, a sphere a center and radius, and a frustum the camera's visible region. Choose intersection or full containment according to the task.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Adapters](../../docs/core_catalog/bindings/extras_cglm.lm3) | Vectors, matrices, quaternions and graphics transforms. |
| libfixmatrix | [Help](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lmx) | [Adapters](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3) | Small matrices, vectors and quaternions built on libfixmath Q16.16 values. |

<a id="purpose-bounds"></a>
## Bounds, intersections and visibility


<a id="family-fixed"></a>
### Q16.16 calculations

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `n` | Q16.16 arrays and the number of elements used. |
| `a_stride`, `b_stride` | Distance between elements, measured in `fix16_t` elements. |
| `dest`, `tmp`, `size` | For `fa16_unalias`: destination, temporary buffer and region size in bytes. |

- [`math\linear\fa16_dot`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L486)
- [`math\linear\fa16_norm`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L502)
- [`math\linear\fa16_unalias`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L516)


<a id="family-boxes"></a>
### Axis-aligned bounds

| Arguments | Meaning and use |
| --- | --- |
| `box`, `aabb`, `other`, `box1`, `box2`, `aabb1`, `aabb2` | An AABB is specified by two corners: minimum and maximum, each with two or three coordinates. |
| `cropBox`, `cropAabb`, `clampBox`, `clampAabb` | Bounds used to intersect or clamp the resulting AABB. |
| `point`, `m` | Point to test, or the bounds transformation matrix. |
| `dest` | Storage for the two resulting corners; `glms_*` returns a structure by value. |

- [`math\linear\glm_aabb2d_aabb`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20988) — check if two AABB intersects
- [`math\linear\glm_aabb2d_center`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21001) — computes center point of AABB
- [`math\linear\glm_aabb2d_circle`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21014) — check if AABB intersects with a circle
- [`math\linear\glm_aabb2d_contains`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21027) — check if AABB contains other AABB
- [`math\linear\glm_aabb2d_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21040) — copy all members of [aabb] to [dest]
- [`math\linear\glm_aabb2d_crop`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21053) — crops a bounding aabb with another one.
- [`math\linear\glm_aabb2d_crop_until`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21067) — crops a bounding aabb with another one.
- [`math\linear\glm_aabb2d_diag`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21082) — distance between of min and max
- [`math\linear\glm_aabb2d_invalidate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21094) — invalidate AABB min and max values
- [`math\linear\glm_aabb2d_isvalid`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21106) — check if AABB is valid or not
- [`math\linear\glm_aabb2d_merge`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21118) — merges two AABB bounding aabb and creates new one
- [`math\linear\glm_aabb2d_point`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21132) — check if point is inside of AABB
- [`math\linear\glm_aabb2d_radius`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21145) — radius of sphere which surrounds AABB
- [`math\linear\glm_aabb2d_sizev`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21157)
- [`math\linear\glm_aabb2d_transform`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21170) — apply transform to Axis-Aligned Bounding aabb
- [`math\linear\glm_aabb2d_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21184) — make [aabb] zero
- [`math\linear\glm_aabb_aabb`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21196) — check if two AABB intersects
- [`math\linear\glm_aabb_center`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21209) — computes center point of AABB
- [`math\linear\glm_aabb_contains`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21222) — check if AABB contains other AABB
- [`math\linear\glm_aabb_crop`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21235) — crops a bounding box with another one.
- [`math\linear\glm_aabb_crop_until`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21249) — crops a bounding box with another one.
- [`math\linear\glm_aabb_invalidate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21277) — invalidate AABB min and max values
- [`math\linear\glm_aabb_isvalid`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21289) — check if AABB is valid or not
- [`math\linear\glm_aabb_merge`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21301) — merges two AABB bounding box and creates new one
- [`math\linear\glm_aabb_point`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21315) — check if point is inside of AABB
- [`math\linear\glm_aabb_print`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21328)
- [`math\linear\glm_aabb_radius`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21342) — radius of sphere which surrounds AABB
- [`math\linear\glm_aabb_size`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21354) — distance between of min and max
- [`math\linear\glm_aabb_sphere`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21366) — check if AABB intersects with sphere
- [`math\linear\glm_aabb_transform`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21379) — apply transform to Axis-Aligned Bounding Box
- [`math\linear\glmc_aabb2d_aabb`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32333)
- [`math\linear\glmc_aabb2d_center`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32346)
- [`math\linear\glmc_aabb2d_circle`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32359)
- [`math\linear\glmc_aabb2d_contains`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32372)
- [`math\linear\glmc_aabb2d_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32385)
- [`math\linear\glmc_aabb2d_crop`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32398)
- [`math\linear\glmc_aabb2d_crop_until`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32412)
- [`math\linear\glmc_aabb2d_diag`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32427)
- [`math\linear\glmc_aabb2d_invalidate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32439)
- [`math\linear\glmc_aabb2d_isvalid`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32451)
- [`math\linear\glmc_aabb2d_merge`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32463)
- [`math\linear\glmc_aabb2d_point`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32477)
- [`math\linear\glmc_aabb2d_radius`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32490)
- [`math\linear\glmc_aabb2d_sizev`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32502)
- [`math\linear\glmc_aabb2d_transform`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32515)
- [`math\linear\glmc_aabb2d_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32529)
- [`math\linear\glmc_aabb_aabb`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32541)
- [`math\linear\glmc_aabb_center`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32554)
- [`math\linear\glmc_aabb_contains`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32567)
- [`math\linear\glmc_aabb_crop`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32580)
- [`math\linear\glmc_aabb_crop_until`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32594)
- [`math\linear\glmc_aabb_invalidate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32622)
- [`math\linear\glmc_aabb_isvalid`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32634)
- [`math\linear\glmc_aabb_merge`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32646)
- [`math\linear\glmc_aabb_point`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32660)
- [`math\linear\glmc_aabb_radius`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32673)
- [`math\linear\glmc_aabb_size`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32685)
- [`math\linear\glmc_aabb_sphere`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32697)
- [`math\linear\glmc_aabb_transform`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32710)
- [`math\linear\glms_aabb2d_`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42151)
- [`math\linear\glms_aabb_`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42163)
- [`math\linear\glms_aabb_aabb`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42175)
- [`math\linear\glms_aabb_center`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42188)
- [`math\linear\glms_aabb_contains`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42200)
- [`math\linear\glms_aabb_crop`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42213)
- [`math\linear\glms_aabb_crop_until`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42227)
- [`math\linear\glms_aabb_invalidate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42255)
- [`math\linear\glms_aabb_isvalid`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42267)
- [`math\linear\glms_aabb_merge`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42279)
- [`math\linear\glms_aabb_point`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42293)
- [`math\linear\glms_aabb_print`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42306)
- [`math\linear\glms_aabb_radius`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42320)
- [`math\linear\glms_aabb_size`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42332)
- [`math\linear\glms_aabb_sphere`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42344)
- [`math\linear\glms_aabb_transform`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42357)


<a id="family-ray"></a>
### Rays and intersections

| Arguments | Meaning and use |
| --- | --- |
| `orig`, `origin`, `dir`, `direction` | Ray origin and direction are three-component vectors. |
| `v0`, `v1`, `v2` | The three triangle vertices. |
| `t`, `point` | `ray_at` computes `point = orig + t × dir`; `t` is the ray parameter. |
| `d` | Output ray–triangle intersection parameter. With a unit direction, it equals distance. |

- [`math\linear\glm_ray_at`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28227) — point using t by 𝐏(𝑡)=𝐀+𝑡𝐛
- [`math\linear\glm_ray_triangle`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28258) — Möller–Trumbore ray-triangle intersection algorithm
- [`math\linear\glmc_ray_at`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38360)
- [`math\linear\glmc_ray_triangle`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38391)
- [`math\linear\glms_ray_`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48039)
- [`math\linear\glms_ray_at`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48051)
- [`math\linear\glms_ray_triangle`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48081)


<a id="family-spheres"></a>
### Spheres and circles

| Arguments | Meaning and use |
| --- | --- |
| `s`, `s1`, `s2` | A sphere is stored as `[center.x, center.y, center.z, radius]`. |
| `origin`, `dir`, `point` | Ray origin, unit direction or point to test: three-component vectors. |
| `t1`, `t2` | Output parameters for the nearer and farther ray–sphere intersections. |
| `m`, `dest` | Transformation matrix and destination for the resulting sphere. |

- [`math\linear\glm_ray_sphere`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28242)
- [`math\linear\glm_sphere_merge`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28723) — merges two spheres and creates a new one
- [`math\linear\glm_sphere_point`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28737) — check if sphere intersects with point
- [`math\linear\glm_sphere_radii`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28750) — helper for getting sphere radius
- [`math\linear\glm_sphere_sphere`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28762) — check if two sphere intersects
- [`math\linear\glm_sphere_transform`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28775) — apply transform to sphere, it is just wrapper for glm_mat4_mulv3
- [`math\linear\glmc_ray_sphere`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38375)
- [`math\linear\glmc_sphere_merge`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38739)
- [`math\linear\glmc_sphere_point`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38753)
- [`math\linear\glmc_sphere_radii`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38766)
- [`math\linear\glmc_sphere_sphere`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38778)
- [`math\linear\glmc_sphere_transform`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38791)
- [`math\linear\glms_ray_sphere`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48065)
- [`math\linear\glms_sphere_merge`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48389) — merges two spheres and creates a new one
- [`math\linear\glms_sphere_point`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48402) — check if sphere intersects with point
- [`math\linear\glms_sphere_radii`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48415) — helper for getting sphere radius
- [`math\linear\glms_sphere_sphere`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48427) — check if two sphere intersects
- [`math\linear\glms_sphere_transform`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48440) — apply transform to sphere, it is just wrapper for glm_mat4_mulv3


[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
