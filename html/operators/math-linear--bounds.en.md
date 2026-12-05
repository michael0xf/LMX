# Bounds, intersections and visibility

Bounds, intersections and visibility — the cglm and libfixmatrix libraries.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\linear`.

Bounding volumes simplify object selection: an AABB specifies axis intervals, a sphere a center and radius, and a frustum the camera's visible region. Choose intersection or full containment according to the task.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8117) | Vectors, matrices, quaternions and graphics transforms. |
| libfixmatrix | [Help](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lmx) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L39944) | Small matrices, vectors and quaternions built on libfixmath Q16.16 values. |

<a id="purpose-bounds"></a>
## Bounds, intersections and visibility


<a id="family-fixed"></a>
### Q16.16 calculations

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `n` | Q16.16 arrays and the number of elements used. |
| `a_stride`, `b_stride` | Distance between elements, measured in `fix16_t` elements. |
| `dest`, `tmp`, `size` | For `fa16_unalias`: destination, temporary buffer and region size in bytes. |

- [`math\linear\fa16_dot`](../../docs/core_catalog/bindings/math.lm2#L39967)
- [`math\linear\fa16_norm`](../../docs/core_catalog/bindings/math.lm2#L39952)
- [`math\linear\fa16_unalias`](../../docs/core_catalog/bindings/math.lm2#L40151)


<a id="family-boxes"></a>
### Axis-aligned bounds

| Arguments | Meaning and use |
| --- | --- |
| `box`, `aabb`, `other`, `box1`, `box2`, `aabb1`, `aabb2` | An AABB is specified by two corners: minimum and maximum, each with two or three coordinates. |
| `cropBox`, `cropAabb`, `clampBox`, `clampAabb` | Bounds used to intersect or clamp the resulting AABB. |
| `point`, `m` | Point to test, or the bounds transformation matrix. |
| `dest` | Storage for the two resulting corners; `glms_*` returns a structure by value. |

- [`math\linear\aabb2d_aabb`](../../docs/core_catalog/bindings/math.lm2#L14097) — check if two AABB intersects
- [`math\linear\aabb2d_center`](../../docs/core_catalog/bindings/math.lm2#L9718) — computes center point of AABB
- [`math\linear\aabb2d_circle`](../../docs/core_catalog/bindings/math.lm2#L9707) — check if AABB intersects with a circle
- [`math\linear\aabb2d_contains`](../../docs/core_catalog/bindings/math.lm2#L14102) — check if AABB contains other AABB
- [`math\linear\aabb2d_copy`](../../docs/core_catalog/bindings/math.lm2#L14081) — copy all members of [aabb] to [dest]
- [`math\linear\aabb2d_crop`](../../docs/core_catalog/bindings/math.lm2#L14065) — crops a bounding aabb with another one.
- [`math\linear\aabb2d_crop_until`](../../docs/core_catalog/bindings/math.lm2#L14048) — crops a bounding aabb with another one.
- [`math\linear\aabb2d_diag`](../../docs/core_catalog/bindings/math.lm2#L13973) — distance between of min and max
- [`math\linear\aabb2d_invalidate`](../../docs/core_catalog/bindings/math.lm2#L13978) — invalidate AABB min and max values
- [`math\linear\aabb2d_isvalid`](../../docs/core_catalog/bindings/math.lm2#L13983) — check if AABB is valid or not
- [`math\linear\aabb2d_merge`](../../docs/core_catalog/bindings/math.lm2#L14030) — merges two AABB bounding aabb and creates new one
- [`math\linear\aabb2d_point`](../../docs/core_catalog/bindings/math.lm2#L9744) — check if point is inside of AABB
- [`math\linear\aabb2d_radius`](../../docs/core_catalog/bindings/math.lm2#L13988) — radius of sphere which surrounds AABB
- [`math\linear\aabb2d_sizev`](../../docs/core_catalog/bindings/math.lm2#L9723)
- [`math\linear\aabb2d_transform`](../../docs/core_catalog/bindings/math.lm2#L9897) — apply transform to Axis-Aligned Bounding aabb
- [`math\linear\aabb2d_zero`](../../docs/core_catalog/bindings/math.lm2#L13993) — make [aabb] zero
- [`math\linear\aabb_aabb`](../../docs/core_catalog/bindings/math.lm2#L14285) — check if two AABB intersects
- [`math\linear\aabb_center`](../../docs/core_catalog/bindings/math.lm2#L9771) — computes center point of AABB
- [`math\linear\aabb_contains`](../../docs/core_catalog/bindings/math.lm2#L14290) — check if AABB contains other AABB
- [`math\linear\aabb_crop`](../../docs/core_catalog/bindings/math.lm2#L14264) — crops a bounding box with another one.
- [`math\linear\aabb_crop_until`](../../docs/core_catalog/bindings/math.lm2#L14242) — crops a bounding box with another one.
- [`math\linear\aabb_invalidate`](../../docs/core_catalog/bindings/math.lm2#L14122) — invalidate AABB min and max values
- [`math\linear\aabb_isvalid`](../../docs/core_catalog/bindings/math.lm2#L14127) — check if AABB is valid or not
- [`math\linear\aabb_merge`](../../docs/core_catalog/bindings/math.lm2#L14219) — merges two AABB bounding box and creates new one
- [`math\linear\aabb_point`](../../docs/core_catalog/bindings/math.lm2#L9837) — check if point is inside of AABB
- [`math\linear\aabb_print`](../../docs/core_catalog/bindings/math.lm2#L9959)
- [`math\linear\aabb_radius`](../../docs/core_catalog/bindings/math.lm2#L14132) — radius of sphere which surrounds AABB
- [`math\linear\aabb_size`](../../docs/core_catalog/bindings/math.lm2#L14137) — distance between of min and max
- [`math\linear\aabb_sphere`](../../docs/core_catalog/bindings/math.lm2#L9858) — check if AABB intersects with sphere
- [`math\linear\aabb_transform`](../../docs/core_catalog/bindings/math.lm2#L9914) — apply transform to Axis-Aligned Bounding Box
- [`math\linear\glmc_aabb2d_aabb`](../../docs/core_catalog/bindings/math.lm2#L14107)
- [`math\linear\glmc_aabb2d_center`](../../docs/core_catalog/bindings/math.lm2#L9728)
- [`math\linear\glmc_aabb2d_circle`](../../docs/core_catalog/bindings/math.lm2#L9760)
- [`math\linear\glmc_aabb2d_contains`](../../docs/core_catalog/bindings/math.lm2#L14112)
- [`math\linear\glmc_aabb2d_copy`](../../docs/core_catalog/bindings/math.lm2#L14086)
- [`math\linear\glmc_aabb2d_crop`](../../docs/core_catalog/bindings/math.lm2#L14070)
- [`math\linear\glmc_aabb2d_crop_until`](../../docs/core_catalog/bindings/math.lm2#L14053)
- [`math\linear\glmc_aabb2d_diag`](../../docs/core_catalog/bindings/math.lm2#L13998)
- [`math\linear\glmc_aabb2d_invalidate`](../../docs/core_catalog/bindings/math.lm2#L14003)
- [`math\linear\glmc_aabb2d_isvalid`](../../docs/core_catalog/bindings/math.lm2#L14008)
- [`math\linear\glmc_aabb2d_merge`](../../docs/core_catalog/bindings/math.lm2#L14035)
- [`math\linear\glmc_aabb2d_point`](../../docs/core_catalog/bindings/math.lm2#L9749)
- [`math\linear\glmc_aabb2d_radius`](../../docs/core_catalog/bindings/math.lm2#L14013)
- [`math\linear\glmc_aabb2d_sizev`](../../docs/core_catalog/bindings/math.lm2#L9733)
- [`math\linear\glmc_aabb2d_transform`](../../docs/core_catalog/bindings/math.lm2#L9902)
- [`math\linear\glmc_aabb2d_zero`](../../docs/core_catalog/bindings/math.lm2#L14018)
- [`math\linear\glmc_aabb_aabb`](../../docs/core_catalog/bindings/math.lm2#L14295)
- [`math\linear\glmc_aabb_center`](../../docs/core_catalog/bindings/math.lm2#L9776)
- [`math\linear\glmc_aabb_contains`](../../docs/core_catalog/bindings/math.lm2#L14300)
- [`math\linear\glmc_aabb_crop`](../../docs/core_catalog/bindings/math.lm2#L14269)
- [`math\linear\glmc_aabb_crop_until`](../../docs/core_catalog/bindings/math.lm2#L14247)
- [`math\linear\glmc_aabb_invalidate`](../../docs/core_catalog/bindings/math.lm2#L14142)
- [`math\linear\glmc_aabb_isvalid`](../../docs/core_catalog/bindings/math.lm2#L14147)
- [`math\linear\glmc_aabb_merge`](../../docs/core_catalog/bindings/math.lm2#L14224)
- [`math\linear\glmc_aabb_point`](../../docs/core_catalog/bindings/math.lm2#L9842)
- [`math\linear\glmc_aabb_radius`](../../docs/core_catalog/bindings/math.lm2#L14152)
- [`math\linear\glmc_aabb_size`](../../docs/core_catalog/bindings/math.lm2#L14157)
- [`math\linear\glmc_aabb_sphere`](../../docs/core_catalog/bindings/math.lm2#L9863)
- [`math\linear\glmc_aabb_transform`](../../docs/core_catalog/bindings/math.lm2#L9919)
- [`math\linear\glms_aabb2d_`](../../docs/core_catalog/bindings/math.lm2#L16864)
- [`math\linear\glms_aabb_`](../../docs/core_catalog/bindings/math.lm2#L16869)
- [`math\linear\glms_aabb_aabb`](../../docs/core_catalog/bindings/math.lm2#L14305)
- [`math\linear\glms_aabb_center`](../../docs/core_catalog/bindings/math.lm2#L14162)
- [`math\linear\glms_aabb_contains`](../../docs/core_catalog/bindings/math.lm2#L14310)
- [`math\linear\glms_aabb_crop`](../../docs/core_catalog/bindings/math.lm2#L14274)
- [`math\linear\glms_aabb_crop_until`](../../docs/core_catalog/bindings/math.lm2#L14252)
- [`math\linear\glms_aabb_invalidate`](../../docs/core_catalog/bindings/math.lm2#L14167)
- [`math\linear\glms_aabb_isvalid`](../../docs/core_catalog/bindings/math.lm2#L14172)
- [`math\linear\glms_aabb_merge`](../../docs/core_catalog/bindings/math.lm2#L14229)
- [`math\linear\glms_aabb_point`](../../docs/core_catalog/bindings/math.lm2#L9847)
- [`math\linear\glms_aabb_print`](../../docs/core_catalog/bindings/math.lm2#L9964)
- [`math\linear\glms_aabb_radius`](../../docs/core_catalog/bindings/math.lm2#L14177)
- [`math\linear\glms_aabb_size`](../../docs/core_catalog/bindings/math.lm2#L14182)
- [`math\linear\glms_aabb_sphere`](../../docs/core_catalog/bindings/math.lm2#L9868)
- [`math\linear\glms_aabb_transform`](../../docs/core_catalog/bindings/math.lm2#L9924)


<a id="family-ray"></a>
### Rays and intersections

| Arguments | Meaning and use |
| --- | --- |
| `orig`, `origin`, `dir`, `direction` | Ray origin and direction are three-component vectors. |
| `v0`, `v1`, `v2` | The three triangle vertices. |
| `t`, `point` | `ray_at` computes `point = orig + t × dir`; `t` is the ray parameter. |
| `d` | Output ray–triangle intersection parameter. With a unit direction, it equals distance. |

- [`math\linear\ray_at`](../../docs/core_catalog/bindings/math.lm2#L12677) — point using t by 𝐏(𝑡)=𝐀+𝑡𝐛
- [`math\linear\ray_triangle`](../../docs/core_catalog/bindings/math.lm2#L12910) — Möller–Trumbore ray-triangle intersection algorithm
- [`math\linear\glmc_ray_at`](../../docs/core_catalog/bindings/math.lm2#L12672)
- [`math\linear\glmc_ray_triangle`](../../docs/core_catalog/bindings/math.lm2#L12900)
- [`math\linear\glms_ray_`](../../docs/core_catalog/bindings/math.lm2#L16939)
- [`math\linear\glms_ray_at`](../../docs/core_catalog/bindings/math.lm2#L12884)
- [`math\linear\glms_ray_triangle`](../../docs/core_catalog/bindings/math.lm2#L12905)


<a id="family-spheres"></a>
### Spheres and circles

| Arguments | Meaning and use |
| --- | --- |
| `s`, `s1`, `s2` | A sphere is stored as `[center.x, center.y, center.z, radius]`. |
| `origin`, `dir`, `point` | Ray origin, unit direction or point to test: three-component vectors. |
| `t1`, `t2` | Output parameters for the nearer and farther ray–sphere intersections. |
| `m`, `dest` | Transformation matrix and destination for the resulting sphere. |

- [`math\linear\ray_sphere`](../../docs/core_catalog/bindings/math.lm2#L12935)
- [`math\linear\sphere_merge`](../../docs/core_catalog/bindings/math.lm2#L19633) — merges two spheres and creates a new one
- [`math\linear\sphere_point`](../../docs/core_catalog/bindings/math.lm2#L19682) — check if sphere intersects with point
- [`math\linear\sphere_radii`](../../docs/core_catalog/bindings/math.lm2#L19590) — helper for getting sphere radius
- [`math\linear\sphere_sphere`](../../docs/core_catalog/bindings/math.lm2#L19616) — check if two sphere intersects
- [`math\linear\sphere_transform`](../../docs/core_catalog/bindings/math.lm2#L19661) — apply transform to sphere, it is just wrapper for glm_mat4_mulv3
- [`math\linear\glmc_ray_sphere`](../../docs/core_catalog/bindings/math.lm2#L12925)
- [`math\linear\glmc_sphere_merge`](../../docs/core_catalog/bindings/math.lm2#L19628)
- [`math\linear\glmc_sphere_point`](../../docs/core_catalog/bindings/math.lm2#L19672)
- [`math\linear\glmc_sphere_radii`](../../docs/core_catalog/bindings/math.lm2#L19580)
- [`math\linear\glmc_sphere_sphere`](../../docs/core_catalog/bindings/math.lm2#L19601)
- [`math\linear\glmc_sphere_transform`](../../docs/core_catalog/bindings/math.lm2#L19656)
- [`math\linear\glms_ray_sphere`](../../docs/core_catalog/bindings/math.lm2#L12930)
- [`math\linear\glms_sphere_merge`](../../docs/core_catalog/bindings/math.lm2#L19606) — merges two spheres and creates a new one
- [`math\linear\glms_sphere_point`](../../docs/core_catalog/bindings/math.lm2#L19677) — check if sphere intersects with point
- [`math\linear\glms_sphere_radii`](../../docs/core_catalog/bindings/math.lm2#L19585) — helper for getting sphere radius
- [`math\linear\glms_sphere_sphere`](../../docs/core_catalog/bindings/math.lm2#L19611) — check if two sphere intersects
- [`math\linear\glms_sphere_transform`](../../docs/core_catalog/bindings/math.lm2#L19644) — apply transform to sphere, it is just wrapper for glm_mat4_mulv3


[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
