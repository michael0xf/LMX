# Bounds, intersections and visibility

Bounds, intersections and visibility — the cglm and libfixmatrix libraries.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\linear`.

Bounding volumes simplify object selection: an AABB specifies axis intervals, a sphere a center and radius, and a frustum the camera's visible region. Choose intersection or full containment according to the task.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L9029) | Vectors, matrices, quaternions and graphics transforms. |
| libfixmatrix | [Help](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lmx) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L45488) | Small matrices, vectors and quaternions built on libfixmath Q16.16 values. |

<a id="purpose-bounds"></a>
## Bounds, intersections and visibility


<a id="family-fixed"></a>
### Q16.16 calculations

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `n` | Q16.16 arrays and the number of elements used. |
| `a_stride`, `b_stride` | Distance between elements, measured in `fix16_t` elements. |
| `dest`, `tmp`, `size` | For `fa16_unalias`: destination, temporary buffer and region size in bytes. |

- [`math\linear\fa16_dot`](../../docs/core_catalog/bindings/math.lm2#L47874)
- [`math\linear\fa16_norm`](../../docs/core_catalog/bindings/math.lm2#L47875)
- [`math\linear\fa16_unalias`](../../docs/core_catalog/bindings/math.lm2#L47876)


<a id="family-boxes"></a>
### Axis-aligned bounds

| Arguments | Meaning and use |
| --- | --- |
| `box`, `aabb`, `other`, `box1`, `box2`, `aabb1`, `aabb2` | An AABB is specified by two corners: minimum and maximum, each with two or three coordinates. |
| `cropBox`, `cropAabb`, `clampBox`, `clampAabb` | Bounds used to intersect or clamp the resulting AABB. |
| `point`, `m` | Point to test, or the bounds transformation matrix. |
| `dest` | Storage for the two resulting corners; `glms_*` returns a structure by value. |

- [`math\linear\aabb2d_aabb`](../../docs/core_catalog/bindings/math.lm2#L47771) — check if two AABB intersects
- [`math\linear\aabb2d_center`](../../docs/core_catalog/bindings/math.lm2#L47772) — computes center point of AABB
- [`math\linear\aabb2d_circle`](../../docs/core_catalog/bindings/math.lm2#L47773) — check if AABB intersects with a circle
- [`math\linear\aabb2d_contains`](../../docs/core_catalog/bindings/math.lm2#L47774) — check if AABB contains other AABB
- [`math\linear\aabb2d_copy`](../../docs/core_catalog/bindings/math.lm2#L47775) — copy all members of [aabb] to [dest]
- [`math\linear\aabb2d_crop`](../../docs/core_catalog/bindings/math.lm2#L47776) — crops a bounding aabb with another one.
- [`math\linear\aabb2d_crop_until`](../../docs/core_catalog/bindings/math.lm2#L47777) — crops a bounding aabb with another one.
- [`math\linear\aabb2d_diag`](../../docs/core_catalog/bindings/math.lm2#L47778) — distance between of min and max
- [`math\linear\aabb2d_invalidate`](../../docs/core_catalog/bindings/math.lm2#L47779) — invalidate AABB min and max values
- [`math\linear\aabb2d_isvalid`](../../docs/core_catalog/bindings/math.lm2#L47780) — check if AABB is valid or not
- [`math\linear\aabb2d_merge`](../../docs/core_catalog/bindings/math.lm2#L47781) — merges two AABB bounding aabb and creates new one
- [`math\linear\aabb2d_point`](../../docs/core_catalog/bindings/math.lm2#L47782) — check if point is inside of AABB
- [`math\linear\aabb2d_radius`](../../docs/core_catalog/bindings/math.lm2#L47783) — radius of sphere which surrounds AABB
- [`math\linear\aabb2d_sizev`](../../docs/core_catalog/bindings/math.lm2#L47784)
- [`math\linear\aabb2d_transform`](../../docs/core_catalog/bindings/math.lm2#L47785) — apply transform to Axis-Aligned Bounding aabb
- [`math\linear\aabb2d_zero`](../../docs/core_catalog/bindings/math.lm2#L47786) — make [aabb] zero
- [`math\linear\aabb_aabb`](../../docs/core_catalog/bindings/math.lm2#L47787) — check if two AABB intersects
- [`math\linear\aabb_center`](../../docs/core_catalog/bindings/math.lm2#L47788) — computes center point of AABB
- [`math\linear\aabb_contains`](../../docs/core_catalog/bindings/math.lm2#L47789) — check if AABB contains other AABB
- [`math\linear\aabb_crop`](../../docs/core_catalog/bindings/math.lm2#L47790) — crops a bounding box with another one.
- [`math\linear\aabb_crop_until`](../../docs/core_catalog/bindings/math.lm2#L47791) — crops a bounding box with another one.
- [`math\linear\aabb_invalidate`](../../docs/core_catalog/bindings/math.lm2#L47793) — invalidate AABB min and max values
- [`math\linear\aabb_isvalid`](../../docs/core_catalog/bindings/math.lm2#L47794) — check if AABB is valid or not
- [`math\linear\aabb_merge`](../../docs/core_catalog/bindings/math.lm2#L47795) — merges two AABB bounding box and creates new one
- [`math\linear\aabb_point`](../../docs/core_catalog/bindings/math.lm2#L47796) — check if point is inside of AABB
- [`math\linear\aabb_print`](../../docs/core_catalog/bindings/math.lm2#L47797)
- [`math\linear\aabb_radius`](../../docs/core_catalog/bindings/math.lm2#L47798) — radius of sphere which surrounds AABB
- [`math\linear\aabb_size`](../../docs/core_catalog/bindings/math.lm2#L47799) — distance between of min and max
- [`math\linear\aabb_sphere`](../../docs/core_catalog/bindings/math.lm2#L47800) — check if AABB intersects with sphere
- [`math\linear\aabb_transform`](../../docs/core_catalog/bindings/math.lm2#L47801) — apply transform to Axis-Aligned Bounding Box
- [`math\linear\glmc_aabb2d_aabb`](../../docs/core_catalog/bindings/math.lm2#L47887)
- [`math\linear\glmc_aabb2d_center`](../../docs/core_catalog/bindings/math.lm2#L47888)
- [`math\linear\glmc_aabb2d_circle`](../../docs/core_catalog/bindings/math.lm2#L47889)
- [`math\linear\glmc_aabb2d_contains`](../../docs/core_catalog/bindings/math.lm2#L47890)
- [`math\linear\glmc_aabb2d_copy`](../../docs/core_catalog/bindings/math.lm2#L47891)
- [`math\linear\glmc_aabb2d_crop`](../../docs/core_catalog/bindings/math.lm2#L47892)
- [`math\linear\glmc_aabb2d_crop_until`](../../docs/core_catalog/bindings/math.lm2#L47893)
- [`math\linear\glmc_aabb2d_diag`](../../docs/core_catalog/bindings/math.lm2#L47894)
- [`math\linear\glmc_aabb2d_invalidate`](../../docs/core_catalog/bindings/math.lm2#L47895)
- [`math\linear\glmc_aabb2d_isvalid`](../../docs/core_catalog/bindings/math.lm2#L47896)
- [`math\linear\glmc_aabb2d_merge`](../../docs/core_catalog/bindings/math.lm2#L47897)
- [`math\linear\glmc_aabb2d_point`](../../docs/core_catalog/bindings/math.lm2#L47898)
- [`math\linear\glmc_aabb2d_radius`](../../docs/core_catalog/bindings/math.lm2#L47899)
- [`math\linear\glmc_aabb2d_sizev`](../../docs/core_catalog/bindings/math.lm2#L47900)
- [`math\linear\glmc_aabb2d_transform`](../../docs/core_catalog/bindings/math.lm2#L47901)
- [`math\linear\glmc_aabb2d_zero`](../../docs/core_catalog/bindings/math.lm2#L47902)
- [`math\linear\glmc_aabb_aabb`](../../docs/core_catalog/bindings/math.lm2#L47903)
- [`math\linear\glmc_aabb_center`](../../docs/core_catalog/bindings/math.lm2#L47904)
- [`math\linear\glmc_aabb_contains`](../../docs/core_catalog/bindings/math.lm2#L47905)
- [`math\linear\glmc_aabb_crop`](../../docs/core_catalog/bindings/math.lm2#L47906)
- [`math\linear\glmc_aabb_crop_until`](../../docs/core_catalog/bindings/math.lm2#L47907)
- [`math\linear\glmc_aabb_invalidate`](../../docs/core_catalog/bindings/math.lm2#L47909)
- [`math\linear\glmc_aabb_isvalid`](../../docs/core_catalog/bindings/math.lm2#L47910)
- [`math\linear\glmc_aabb_merge`](../../docs/core_catalog/bindings/math.lm2#L47911)
- [`math\linear\glmc_aabb_point`](../../docs/core_catalog/bindings/math.lm2#L47912)
- [`math\linear\glmc_aabb_radius`](../../docs/core_catalog/bindings/math.lm2#L47913)
- [`math\linear\glmc_aabb_size`](../../docs/core_catalog/bindings/math.lm2#L47914)
- [`math\linear\glmc_aabb_sphere`](../../docs/core_catalog/bindings/math.lm2#L47915)
- [`math\linear\glmc_aabb_transform`](../../docs/core_catalog/bindings/math.lm2#L47916)
- [`math\linear\glms_aabb2d_`](../../docs/core_catalog/bindings/math.lm2#L48644)
- [`math\linear\glms_aabb_`](../../docs/core_catalog/bindings/math.lm2#L48645)
- [`math\linear\glms_aabb_aabb`](../../docs/core_catalog/bindings/math.lm2#L48646)
- [`math\linear\glms_aabb_center`](../../docs/core_catalog/bindings/math.lm2#L48647)
- [`math\linear\glms_aabb_contains`](../../docs/core_catalog/bindings/math.lm2#L48648)
- [`math\linear\glms_aabb_crop`](../../docs/core_catalog/bindings/math.lm2#L48649)
- [`math\linear\glms_aabb_crop_until`](../../docs/core_catalog/bindings/math.lm2#L48650)
- [`math\linear\glms_aabb_invalidate`](../../docs/core_catalog/bindings/math.lm2#L48652)
- [`math\linear\glms_aabb_isvalid`](../../docs/core_catalog/bindings/math.lm2#L48653)
- [`math\linear\glms_aabb_merge`](../../docs/core_catalog/bindings/math.lm2#L48654)
- [`math\linear\glms_aabb_point`](../../docs/core_catalog/bindings/math.lm2#L48655)
- [`math\linear\glms_aabb_print`](../../docs/core_catalog/bindings/math.lm2#L48656)
- [`math\linear\glms_aabb_radius`](../../docs/core_catalog/bindings/math.lm2#L48657)
- [`math\linear\glms_aabb_size`](../../docs/core_catalog/bindings/math.lm2#L48658)
- [`math\linear\glms_aabb_sphere`](../../docs/core_catalog/bindings/math.lm2#L48659)
- [`math\linear\glms_aabb_transform`](../../docs/core_catalog/bindings/math.lm2#L48660)


<a id="family-ray"></a>
### Rays and intersections

| Arguments | Meaning and use |
| --- | --- |
| `orig`, `origin`, `dir`, `direction` | Ray origin and direction are three-component vectors. |
| `v0`, `v1`, `v2` | The three triangle vertices. |
| `t`, `point` | `ray_at` computes `point = orig + t × dir`; `t` is the ray parameter. |
| `d` | Output ray–triangle intersection parameter. With a unit direction, it equals distance. |

- [`math\linear\ray_at`](../../docs/core_catalog/bindings/math.lm2#L49866) — point using t by 𝐏(𝑡)=𝐀+𝑡𝐛
- [`math\linear\ray_triangle`](../../docs/core_catalog/bindings/math.lm2#L49868) — Möller–Trumbore ray-triangle intersection algorithm
- [`math\linear\glmc_ray_at`](../../docs/core_catalog/bindings/math.lm2#L48364)
- [`math\linear\glmc_ray_triangle`](../../docs/core_catalog/bindings/math.lm2#L48366)
- [`math\linear\glms_ray_`](../../docs/core_catalog/bindings/math.lm2#L49095)
- [`math\linear\glms_ray_at`](../../docs/core_catalog/bindings/math.lm2#L49096)
- [`math\linear\glms_ray_triangle`](../../docs/core_catalog/bindings/math.lm2#L49098)


<a id="family-spheres"></a>
### Spheres and circles

| Arguments | Meaning and use |
| --- | --- |
| `s`, `s1`, `s2` | A sphere is stored as `[center.x, center.y, center.z, radius]`. |
| `origin`, `dir`, `point` | Ray origin, unit direction or point to test: three-component vectors. |
| `t1`, `t2` | Output parameters for the nearer and farther ray–sphere intersections. |
| `m`, `dest` | Transformation matrix and destination for the resulting sphere. |

- [`math\linear\ray_sphere`](../../docs/core_catalog/bindings/math.lm2#L49867)
- [`math\linear\sphere_merge`](../../docs/core_catalog/bindings/math.lm2#L49902) — merges two spheres and creates a new one
- [`math\linear\sphere_point`](../../docs/core_catalog/bindings/math.lm2#L49903) — check if sphere intersects with point
- [`math\linear\sphere_radii`](../../docs/core_catalog/bindings/math.lm2#L49904) — helper for getting sphere radius
- [`math\linear\sphere_sphere`](../../docs/core_catalog/bindings/math.lm2#L49905) — check if two sphere intersects
- [`math\linear\sphere_transform`](../../docs/core_catalog/bindings/math.lm2#L49906) — apply transform to sphere, it is just wrapper for glm_mat4_mulv3
- [`math\linear\glmc_ray_sphere`](../../docs/core_catalog/bindings/math.lm2#L48365)
- [`math\linear\glmc_sphere_merge`](../../docs/core_catalog/bindings/math.lm2#L48391)
- [`math\linear\glmc_sphere_point`](../../docs/core_catalog/bindings/math.lm2#L48392)
- [`math\linear\glmc_sphere_radii`](../../docs/core_catalog/bindings/math.lm2#L48393)
- [`math\linear\glmc_sphere_sphere`](../../docs/core_catalog/bindings/math.lm2#L48394)
- [`math\linear\glmc_sphere_transform`](../../docs/core_catalog/bindings/math.lm2#L48395)
- [`math\linear\glms_ray_sphere`](../../docs/core_catalog/bindings/math.lm2#L49097)
- [`math\linear\glms_sphere_merge`](../../docs/core_catalog/bindings/math.lm2#L49121) — merges two spheres and creates a new one
- [`math\linear\glms_sphere_point`](../../docs/core_catalog/bindings/math.lm2#L49122) — check if sphere intersects with point
- [`math\linear\glms_sphere_radii`](../../docs/core_catalog/bindings/math.lm2#L49123) — helper for getting sphere radius
- [`math\linear\glms_sphere_sphere`](../../docs/core_catalog/bindings/math.lm2#L49124) — check if two sphere intersects
- [`math\linear\glms_sphere_transform`](../../docs/core_catalog/bindings/math.lm2#L49125) — apply transform to sphere, it is just wrapper for glm_mat4_mulv3


[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
