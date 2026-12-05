# Границы, пересечения и видимость

Границы, пересечения и видимость — библиотеки cglm и libfixmatrix.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Группа: `math\linear`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/extras_cglm.lm3) | [Каталог](../../docs/core_catalog/catalog/extras_cglm.lmx) |
| libfixmatrix | [Справка](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3) | [Каталог](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx) |

<a id="purpose-bounds"></a>
## Границы, пересечения и видимость

- [`math\linear\fa16_dot`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L43)
- [`math\linear\fa16_norm`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L44)
- [`math\linear\fa16_unalias`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L45)
- [`math\linear\glm_aabb2d_aabb`](../../docs/core_catalog/catalog/extras_cglm.lmx#L304) — Проверить пересечение двух AABB.
- [`math\linear\glm_aabb2d_center`](../../docs/core_catalog/catalog/extras_cglm.lmx#L305) — Вычислить центр AABB.
- [`math\linear\glm_aabb2d_circle`](../../docs/core_catalog/catalog/extras_cglm.lmx#L306) — Проверить пересечение AABB с окружностью.
- [`math\linear\glm_aabb2d_contains`](../../docs/core_catalog/catalog/extras_cglm.lmx#L307) — Проверить, содержит ли AABB другой AABB.
- [`math\linear\glm_aabb2d_copy`](../../docs/core_catalog/catalog/extras_cglm.lmx#L308) — Скопировать все компоненты `aabb` в `dest`.
- [`math\linear\glm_aabb2d_crop`](../../docs/core_catalog/catalog/extras_cglm.lmx#L309) — Обрезать AABB другим AABB.
- [`math\linear\glm_aabb2d_crop_until`](../../docs/core_catalog/catalog/extras_cglm.lmx#L310) — Обрезать AABB другим AABB.
- [`math\linear\glm_aabb2d_diag`](../../docs/core_catalog/catalog/extras_cglm.lmx#L311) — Расстояние между минимумом и максимумом.
- [`math\linear\glm_aabb2d_invalidate`](../../docs/core_catalog/catalog/extras_cglm.lmx#L312) — Сделать минимальные и максимальные границы AABB недействительными.
- [`math\linear\glm_aabb2d_isvalid`](../../docs/core_catalog/catalog/extras_cglm.lmx#L313) — Проверить корректность AABB.
- [`math\linear\glm_aabb2d_merge`](../../docs/core_catalog/catalog/extras_cglm.lmx#L314) — Объединить два AABB в новый ограничивающий AABB.
- [`math\linear\glm_aabb2d_point`](../../docs/core_catalog/catalog/extras_cglm.lmx#L315) — Проверить, находится ли точка внутри AABB.
- [`math\linear\glm_aabb2d_radius`](../../docs/core_catalog/catalog/extras_cglm.lmx#L316) — Радиус сферы, охватывающей AABB.
- [`math\linear\glm_aabb2d_sizev`](../../docs/core_catalog/catalog/extras_cglm.lmx#L318)
- [`math\linear\glm_aabb2d_transform`](../../docs/core_catalog/catalog/extras_cglm.lmx#L319) — Применить преобразование к AABB, выровненному по осям.
- [`math\linear\glm_aabb2d_zero`](../../docs/core_catalog/catalog/extras_cglm.lmx#L320) — Обнулить `aabb`.
- [`math\linear\glm_aabb_aabb`](../../docs/core_catalog/catalog/extras_cglm.lmx#L321) — Проверить пересечение двух AABB.
- [`math\linear\glm_aabb_center`](../../docs/core_catalog/catalog/extras_cglm.lmx#L322) — Вычислить центр AABB.
- [`math\linear\glm_aabb_contains`](../../docs/core_catalog/catalog/extras_cglm.lmx#L323) — Проверить, содержит ли AABB другой AABB.
- [`math\linear\glm_aabb_crop`](../../docs/core_catalog/catalog/extras_cglm.lmx#L324) — Обрезать ограничивающий параллелепипед другим.
- [`math\linear\glm_aabb_crop_until`](../../docs/core_catalog/catalog/extras_cglm.lmx#L325) — Обрезать ограничивающий параллелепипед другим.
- [`math\linear\glm_aabb_invalidate`](../../docs/core_catalog/catalog/extras_cglm.lmx#L327) — Сделать минимальные и максимальные границы AABB недействительными.
- [`math\linear\glm_aabb_isvalid`](../../docs/core_catalog/catalog/extras_cglm.lmx#L328) — Проверить корректность AABB.
- [`math\linear\glm_aabb_merge`](../../docs/core_catalog/catalog/extras_cglm.lmx#L329) — Объединить два ограничивающих AABB в новый.
- [`math\linear\glm_aabb_point`](../../docs/core_catalog/catalog/extras_cglm.lmx#L330) — Проверить, находится ли точка внутри AABB.
- [`math\linear\glm_aabb_print`](../../docs/core_catalog/catalog/extras_cglm.lmx#L332)
- [`math\linear\glm_aabb_radius`](../../docs/core_catalog/catalog/extras_cglm.lmx#L333) — Радиус сферы, охватывающей AABB.
- [`math\linear\glm_aabb_size`](../../docs/core_catalog/catalog/extras_cglm.lmx#L334) — Расстояние между минимумом и максимумом.
- [`math\linear\glm_aabb_sphere`](../../docs/core_catalog/catalog/extras_cglm.lmx#L335) — Проверить пересечение AABB со сферой.
- [`math\linear\glm_aabb_transform`](../../docs/core_catalog/catalog/extras_cglm.lmx#L336) — Применить преобразование к ограничивающему параллелепипеду с гранями вдоль осей (AABB).
- [`math\linear\glm_ray_at`](../../docs/core_catalog/catalog/extras_cglm.lmx#L900) — Вычислить точку по параметру t: `𝐏(𝑡)=𝐀+𝑡𝐛`.
- [`math\linear\glm_ray_sphere`](../../docs/core_catalog/catalog/extras_cglm.lmx#L901)
- [`math\linear\glm_ray_triangle`](../../docs/core_catalog/catalog/extras_cglm.lmx#L902) — Найти пересечение луча и треугольника алгоритмом Möller–Trumbore.
- [`math\linear\glm_sphere_merge`](../../docs/core_catalog/catalog/extras_cglm.lmx#L936) — Объединить две сферы в новую.
- [`math\linear\glm_sphere_point`](../../docs/core_catalog/catalog/extras_cglm.lmx#L937) — Проверить пересечение сферы с точкой.
- [`math\linear\glm_sphere_radii`](../../docs/core_catalog/catalog/extras_cglm.lmx#L938) — Получить радиус сферы.
- [`math\linear\glm_sphere_sphere`](../../docs/core_catalog/catalog/extras_cglm.lmx#L939) — Проверить пересечение двух сфер.
- [`math\linear\glm_sphere_transform`](../../docs/core_catalog/catalog/extras_cglm.lmx#L940) — Применить преобразование к сфере через `glm_mat4_mulv3`.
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
- [`math\linear\glms_sphere_merge`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2542) — Объединить две сферы в новую.
- [`math\linear\glms_sphere_point`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2543) — Проверить пересечение сферы с точкой.
- [`math\linear\glms_sphere_radii`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2544) — Получить радиус сферы.
- [`math\linear\glms_sphere_sphere`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2545) — Проверить пересечение двух сфер.
- [`math\linear\glms_sphere_transform`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2546) — Применить преобразование к сфере через `glm_mat4_mulv3`.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
