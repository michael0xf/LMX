# Bounds, intersections and visibility

Bounds, intersections and visibility — the cglm and libfixmatrix libraries.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Group: `math\linear`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Adapters](../../docs/core_catalog/bindings/extras_cglm.lm3) | [Catalog](../../docs/core_catalog/catalog/extras_cglm.lmx) |
| libfixmatrix | [Help](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lmx) | [Adapters](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3) | [Catalog](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx) |

<a id="purpose-bounds"></a>
## Bounds, intersections and visibility

- [`math\linear\fa16_dot`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L43)
- [`math\linear\fa16_norm`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L44)
- [`math\linear\fa16_unalias`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L45)
- [`math\linear\glm_aabb2d_aabb`](../../docs/core_catalog/catalog/extras_cglm.lmx#L304) — check if two AABB intersects
- [`math\linear\glm_aabb2d_center`](../../docs/core_catalog/catalog/extras_cglm.lmx#L305) — computes center point of AABB
- [`math\linear\glm_aabb2d_circle`](../../docs/core_catalog/catalog/extras_cglm.lmx#L306) — check if AABB intersects with a circle
- [`math\linear\glm_aabb2d_contains`](../../docs/core_catalog/catalog/extras_cglm.lmx#L307) — check if AABB contains other AABB
- [`math\linear\glm_aabb2d_copy`](../../docs/core_catalog/catalog/extras_cglm.lmx#L308) — copy all members of [aabb] to [dest]
- [`math\linear\glm_aabb2d_crop`](../../docs/core_catalog/catalog/extras_cglm.lmx#L309) — crops a bounding aabb with another one.
- [`math\linear\glm_aabb2d_crop_until`](../../docs/core_catalog/catalog/extras_cglm.lmx#L310) — crops a bounding aabb with another one.
- [`math\linear\glm_aabb2d_diag`](../../docs/core_catalog/catalog/extras_cglm.lmx#L311) — distance between of min and max
- [`math\linear\glm_aabb2d_invalidate`](../../docs/core_catalog/catalog/extras_cglm.lmx#L312) — invalidate AABB min and max values
- [`math\linear\glm_aabb2d_isvalid`](../../docs/core_catalog/catalog/extras_cglm.lmx#L313) — check if AABB is valid or not
- [`math\linear\glm_aabb2d_merge`](../../docs/core_catalog/catalog/extras_cglm.lmx#L314) — merges two AABB bounding aabb and creates new one
- [`math\linear\glm_aabb2d_point`](../../docs/core_catalog/catalog/extras_cglm.lmx#L315) — check if point is inside of AABB
- [`math\linear\glm_aabb2d_radius`](../../docs/core_catalog/catalog/extras_cglm.lmx#L316) — radius of sphere which surrounds AABB
- [`math\linear\glm_aabb2d_sizev`](../../docs/core_catalog/catalog/extras_cglm.lmx#L318)
- [`math\linear\glm_aabb2d_transform`](../../docs/core_catalog/catalog/extras_cglm.lmx#L319) — apply transform to Axis-Aligned Bounding aabb
- [`math\linear\glm_aabb2d_zero`](../../docs/core_catalog/catalog/extras_cglm.lmx#L320) — make [aabb] zero
- [`math\linear\glm_aabb_aabb`](../../docs/core_catalog/catalog/extras_cglm.lmx#L321) — check if two AABB intersects
- [`math\linear\glm_aabb_center`](../../docs/core_catalog/catalog/extras_cglm.lmx#L322) — computes center point of AABB
- [`math\linear\glm_aabb_contains`](../../docs/core_catalog/catalog/extras_cglm.lmx#L323) — check if AABB contains other AABB
- [`math\linear\glm_aabb_crop`](../../docs/core_catalog/catalog/extras_cglm.lmx#L324) — crops a bounding box with another one.
- [`math\linear\glm_aabb_crop_until`](../../docs/core_catalog/catalog/extras_cglm.lmx#L325) — crops a bounding box with another one.
- [`math\linear\glm_aabb_invalidate`](../../docs/core_catalog/catalog/extras_cglm.lmx#L327) — invalidate AABB min and max values
- [`math\linear\glm_aabb_isvalid`](../../docs/core_catalog/catalog/extras_cglm.lmx#L328) — check if AABB is valid or not
- [`math\linear\glm_aabb_merge`](../../docs/core_catalog/catalog/extras_cglm.lmx#L329) — merges two AABB bounding box and creates new one
- [`math\linear\glm_aabb_point`](../../docs/core_catalog/catalog/extras_cglm.lmx#L330) — check if point is inside of AABB
- [`math\linear\glm_aabb_print`](../../docs/core_catalog/catalog/extras_cglm.lmx#L332)
- [`math\linear\glm_aabb_radius`](../../docs/core_catalog/catalog/extras_cglm.lmx#L333) — radius of sphere which surrounds AABB
- [`math\linear\glm_aabb_size`](../../docs/core_catalog/catalog/extras_cglm.lmx#L334) — distance between of min and max
- [`math\linear\glm_aabb_sphere`](../../docs/core_catalog/catalog/extras_cglm.lmx#L335) — check if AABB intersects with sphere
- [`math\linear\glm_aabb_transform`](../../docs/core_catalog/catalog/extras_cglm.lmx#L336) — apply transform to Axis-Aligned Bounding Box
- [`math\linear\glm_ray_at`](../../docs/core_catalog/catalog/extras_cglm.lmx#L900) — point using t by 𝐏(𝑡)=𝐀+𝑡𝐛
- [`math\linear\glm_ray_sphere`](../../docs/core_catalog/catalog/extras_cglm.lmx#L901)
- [`math\linear\glm_ray_triangle`](../../docs/core_catalog/catalog/extras_cglm.lmx#L902) — Möller–Trumbore ray-triangle intersection algorithm
- [`math\linear\glm_sphere_merge`](../../docs/core_catalog/catalog/extras_cglm.lmx#L936) — merges two spheres and creates a new one
- [`math\linear\glm_sphere_point`](../../docs/core_catalog/catalog/extras_cglm.lmx#L937) — check if sphere intersects with point
- [`math\linear\glm_sphere_radii`](../../docs/core_catalog/catalog/extras_cglm.lmx#L938) — helper for getting sphere radius
- [`math\linear\glm_sphere_sphere`](../../docs/core_catalog/catalog/extras_cglm.lmx#L939) — check if two sphere intersects
- [`math\linear\glm_sphere_transform`](../../docs/core_catalog/catalog/extras_cglm.lmx#L940) — apply transform to sphere, it is just wrapper for glm_mat4_mulv3
- [`math\linear\glmc_aabb2d_aabb`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1224)
- [`math\linear\glmc_aabb2d_center`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1225)
- [`math\linear\glmc_aabb2d_circle`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1226)
- [`math\linear\glmc_aabb2d_contains`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1227)
- [`math\linear\glmc_aabb2d_copy`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1228)
- [`math\linear\glmc_aabb2d_crop`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1229)
- [`math\linear\glmc_aabb2d_crop_until`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1230)
- [`math\linear\glmc_aabb2d_diag`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1231)
- [`math\linear\glmc_aabb2d_invalidate`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1232)
- [`math\linear\glmc_aabb2d_isvalid`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1233)
- [`math\linear\glmc_aabb2d_merge`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1234)
- [`math\linear\glmc_aabb2d_point`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1235)
- [`math\linear\glmc_aabb2d_radius`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1236)
- [`math\linear\glmc_aabb2d_sizev`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1238)
- [`math\linear\glmc_aabb2d_transform`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1239)
- [`math\linear\glmc_aabb2d_zero`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1240)
- [`math\linear\glmc_aabb_aabb`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1241)
- [`math\linear\glmc_aabb_center`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1242)
- [`math\linear\glmc_aabb_contains`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1243)
- [`math\linear\glmc_aabb_crop`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1244)
- [`math\linear\glmc_aabb_crop_until`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1245)
- [`math\linear\glmc_aabb_invalidate`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1247)
- [`math\linear\glmc_aabb_isvalid`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1248)
- [`math\linear\glmc_aabb_merge`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1249)
- [`math\linear\glmc_aabb_point`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1250)
- [`math\linear\glmc_aabb_radius`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1251)
- [`math\linear\glmc_aabb_size`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1252)
- [`math\linear\glmc_aabb_sphere`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1253)
- [`math\linear\glmc_aabb_transform`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1254)
- [`math\linear\glmc_ray_at`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1705)
- [`math\linear\glmc_ray_sphere`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1706)
- [`math\linear\glmc_ray_triangle`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1707)
- [`math\linear\glmc_sphere_merge`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1732)
- [`math\linear\glmc_sphere_point`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1733)
- [`math\linear\glmc_sphere_radii`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1734)
- [`math\linear\glmc_sphere_sphere`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1735)
- [`math\linear\glmc_sphere_transform`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1736)
- [`math\linear\glms_aabb2d_`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2050)
- [`math\linear\glms_aabb_`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2052)
- [`math\linear\glms_aabb_aabb`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2053)
- [`math\linear\glms_aabb_center`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2054)
- [`math\linear\glms_aabb_contains`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2055)
- [`math\linear\glms_aabb_crop`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2056)
- [`math\linear\glms_aabb_crop_until`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2057)
- [`math\linear\glms_aabb_invalidate`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2059)
- [`math\linear\glms_aabb_isvalid`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2060)
- [`math\linear\glms_aabb_merge`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2061)
- [`math\linear\glms_aabb_point`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2062)
- [`math\linear\glms_aabb_print`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2063)
- [`math\linear\glms_aabb_radius`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2064)
- [`math\linear\glms_aabb_size`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2065)
- [`math\linear\glms_aabb_sphere`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2066)
- [`math\linear\glms_aabb_transform`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2067)
- [`math\linear\glms_ray_`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2516)
- [`math\linear\glms_ray_at`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2517)
- [`math\linear\glms_ray_sphere`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2518)
- [`math\linear\glms_ray_triangle`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2519)
- [`math\linear\glms_sphere_merge`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2542) — merges two spheres and creates a new one
- [`math\linear\glms_sphere_point`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2543) — check if sphere intersects with point
- [`math\linear\glms_sphere_radii`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2544) — helper for getting sphere radius
- [`math\linear\glms_sphere_sphere`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2545) — check if two sphere intersects
- [`math\linear\glms_sphere_transform`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2546) — apply transform to sphere, it is just wrapper for glm_mat4_mulv3

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
