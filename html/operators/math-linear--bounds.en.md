# Bounds, intersections and visibility

Bounds, intersections and visibility — the cglm and libfixmatrix libraries.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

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

- `math\linear\fa16_dot`
- `math\linear\fa16_norm`
- `math\linear\fa16_unalias`


<a id="family-boxes"></a>
### Axis-aligned bounds

- `math\linear\glm_aabb2d_aabb` — check if two AABB intersects
- `math\linear\glm_aabb2d_center` — computes center point of AABB
- `math\linear\glm_aabb2d_circle` — check if AABB intersects with a circle
- `math\linear\glm_aabb2d_contains` — check if AABB contains other AABB
- `math\linear\glm_aabb2d_copy` — copy all members of [aabb] to [dest]
- `math\linear\glm_aabb2d_crop` — crops a bounding aabb with another one.
- `math\linear\glm_aabb2d_crop_until` — crops a bounding aabb with another one.
- `math\linear\glm_aabb2d_diag` — distance between of min and max
- `math\linear\glm_aabb2d_invalidate` — invalidate AABB min and max values
- `math\linear\glm_aabb2d_isvalid` — check if AABB is valid or not
- `math\linear\glm_aabb2d_merge` — merges two AABB bounding aabb and creates new one
- `math\linear\glm_aabb2d_point` — check if point is inside of AABB
- `math\linear\glm_aabb2d_radius` — radius of sphere which surrounds AABB
- `math\linear\glm_aabb2d_sizev`
- `math\linear\glm_aabb2d_transform` — apply transform to Axis-Aligned Bounding aabb
- `math\linear\glm_aabb2d_zero` — make [aabb] zero
- `math\linear\glm_aabb_aabb` — check if two AABB intersects
- `math\linear\glm_aabb_center` — computes center point of AABB
- `math\linear\glm_aabb_contains` — check if AABB contains other AABB
- `math\linear\glm_aabb_crop` — crops a bounding box with another one.
- `math\linear\glm_aabb_crop_until` — crops a bounding box with another one.
- `math\linear\glm_aabb_invalidate` — invalidate AABB min and max values
- `math\linear\glm_aabb_isvalid` — check if AABB is valid or not
- `math\linear\glm_aabb_merge` — merges two AABB bounding box and creates new one
- `math\linear\glm_aabb_point` — check if point is inside of AABB
- `math\linear\glm_aabb_print`
- `math\linear\glm_aabb_radius` — radius of sphere which surrounds AABB
- `math\linear\glm_aabb_size` — distance between of min and max
- `math\linear\glm_aabb_sphere` — check if AABB intersects with sphere
- `math\linear\glm_aabb_transform` — apply transform to Axis-Aligned Bounding Box
- `math\linear\glmc_aabb2d_aabb`
- `math\linear\glmc_aabb2d_center`
- `math\linear\glmc_aabb2d_circle`
- `math\linear\glmc_aabb2d_contains`
- `math\linear\glmc_aabb2d_copy`
- `math\linear\glmc_aabb2d_crop`
- `math\linear\glmc_aabb2d_crop_until`
- `math\linear\glmc_aabb2d_diag`
- `math\linear\glmc_aabb2d_invalidate`
- `math\linear\glmc_aabb2d_isvalid`
- `math\linear\glmc_aabb2d_merge`
- `math\linear\glmc_aabb2d_point`
- `math\linear\glmc_aabb2d_radius`
- `math\linear\glmc_aabb2d_sizev`
- `math\linear\glmc_aabb2d_transform`
- `math\linear\glmc_aabb2d_zero`
- `math\linear\glmc_aabb_aabb`
- `math\linear\glmc_aabb_center`
- `math\linear\glmc_aabb_contains`
- `math\linear\glmc_aabb_crop`
- `math\linear\glmc_aabb_crop_until`
- `math\linear\glmc_aabb_invalidate`
- `math\linear\glmc_aabb_isvalid`
- `math\linear\glmc_aabb_merge`
- `math\linear\glmc_aabb_point`
- `math\linear\glmc_aabb_radius`
- `math\linear\glmc_aabb_size`
- `math\linear\glmc_aabb_sphere`
- `math\linear\glmc_aabb_transform`
- `math\linear\glms_aabb2d_`
- `math\linear\glms_aabb_`
- `math\linear\glms_aabb_aabb`
- `math\linear\glms_aabb_center`
- `math\linear\glms_aabb_contains`
- `math\linear\glms_aabb_crop`
- `math\linear\glms_aabb_crop_until`
- `math\linear\glms_aabb_invalidate`
- `math\linear\glms_aabb_isvalid`
- `math\linear\glms_aabb_merge`
- `math\linear\glms_aabb_point`
- `math\linear\glms_aabb_print`
- `math\linear\glms_aabb_radius`
- `math\linear\glms_aabb_size`
- `math\linear\glms_aabb_sphere`
- `math\linear\glms_aabb_transform`


<a id="family-ray"></a>
### Rays and intersections

- `math\linear\glm_ray_at` — point using t by 𝐏(𝑡)=𝐀+𝑡𝐛
- `math\linear\glm_ray_triangle` — Möller–Trumbore ray-triangle intersection algorithm
- `math\linear\glmc_ray_at`
- `math\linear\glmc_ray_triangle`
- `math\linear\glms_ray_`
- `math\linear\glms_ray_at`
- `math\linear\glms_ray_triangle`


<a id="family-spheres"></a>
### Spheres and circles

- `math\linear\glm_ray_sphere`
- `math\linear\glm_sphere_merge` — merges two spheres and creates a new one
- `math\linear\glm_sphere_point` — check if sphere intersects with point
- `math\linear\glm_sphere_radii` — helper for getting sphere radius
- `math\linear\glm_sphere_sphere` — check if two sphere intersects
- `math\linear\glm_sphere_transform` — apply transform to sphere, it is just wrapper for glm_mat4_mulv3
- `math\linear\glmc_ray_sphere`
- `math\linear\glmc_sphere_merge`
- `math\linear\glmc_sphere_point`
- `math\linear\glmc_sphere_radii`
- `math\linear\glmc_sphere_sphere`
- `math\linear\glmc_sphere_transform`
- `math\linear\glms_ray_sphere`
- `math\linear\glms_sphere_merge` — merges two spheres and creates a new one
- `math\linear\glms_sphere_point` — check if sphere intersects with point
- `math\linear\glms_sphere_radii` — helper for getting sphere radius
- `math\linear\glms_sphere_sphere` — check if two sphere intersects
- `math\linear\glms_sphere_transform` — apply transform to sphere, it is just wrapper for glm_mat4_mulv3


[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
