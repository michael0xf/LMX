# Границы, пересечения и видимость

Границы, пересечения и видимость — библиотеки cglm и libfixmatrix.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Группа: `math\linear`.

Ограничивающие объёмы упрощают отбор объектов: AABB задаёт интервалы по осям, сфера — центр и радиус, frustum — область видимости камеры. Выберите проверку пересечения или полного включения в зависимости от задачи.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/extras_cglm.lm3) | Векторы, матрицы, кватернионы и преобразования для графики. |
| libfixmatrix | [Справка](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3) | Небольшие матрицы, векторы и кватернионы на значениях libfixmath Q16.16. |

<a id="purpose-bounds"></a>
## Границы, пересечения и видимость


<a id="family-fixed"></a>
### Вычисления с Q16.16

- `math\linear\fa16_dot`
- `math\linear\fa16_norm`
- `math\linear\fa16_unalias`


<a id="family-boxes"></a>
### Ограничивающие прямоугольники

- `math\linear\glm_aabb2d_aabb` — Проверить пересечение двух AABB.
- `math\linear\glm_aabb2d_center` — Вычислить центр AABB.
- `math\linear\glm_aabb2d_circle` — Проверить пересечение AABB с окружностью.
- `math\linear\glm_aabb2d_contains` — Проверить, содержит ли AABB другой AABB.
- `math\linear\glm_aabb2d_copy` — Скопировать все компоненты `aabb` в `dest`.
- `math\linear\glm_aabb2d_crop` — Обрезать AABB другим AABB.
- `math\linear\glm_aabb2d_crop_until` — Обрезать AABB другим AABB.
- `math\linear\glm_aabb2d_diag` — Расстояние между минимумом и максимумом.
- `math\linear\glm_aabb2d_invalidate` — Сделать минимальные и максимальные границы AABB недействительными.
- `math\linear\glm_aabb2d_isvalid` — Проверить корректность AABB.
- `math\linear\glm_aabb2d_merge` — Объединить два AABB в новый ограничивающий AABB.
- `math\linear\glm_aabb2d_point` — Проверить, находится ли точка внутри AABB.
- `math\linear\glm_aabb2d_radius` — Радиус сферы, охватывающей AABB.
- `math\linear\glm_aabb2d_sizev`
- `math\linear\glm_aabb2d_transform` — Применить преобразование к AABB, выровненному по осям.
- `math\linear\glm_aabb2d_zero` — Обнулить `aabb`.
- `math\linear\glm_aabb_aabb` — Проверить пересечение двух AABB.
- `math\linear\glm_aabb_center` — Вычислить центр AABB.
- `math\linear\glm_aabb_contains` — Проверить, содержит ли AABB другой AABB.
- `math\linear\glm_aabb_crop` — Обрезать ограничивающий параллелепипед другим.
- `math\linear\glm_aabb_crop_until` — Обрезать ограничивающий параллелепипед другим.
- `math\linear\glm_aabb_invalidate` — Сделать минимальные и максимальные границы AABB недействительными.
- `math\linear\glm_aabb_isvalid` — Проверить корректность AABB.
- `math\linear\glm_aabb_merge` — Объединить два ограничивающих AABB в новый.
- `math\linear\glm_aabb_point` — Проверить, находится ли точка внутри AABB.
- `math\linear\glm_aabb_print`
- `math\linear\glm_aabb_radius` — Радиус сферы, охватывающей AABB.
- `math\linear\glm_aabb_size` — Расстояние между минимумом и максимумом.
- `math\linear\glm_aabb_sphere` — Проверить пересечение AABB со сферой.
- `math\linear\glm_aabb_transform` — Применить преобразование к ограничивающему параллелепипеду с гранями вдоль осей (AABB).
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
### Лучи и пересечения

- `math\linear\glm_ray_at` — Вычислить точку по параметру t: `𝐏(𝑡)=𝐀+𝑡𝐛`.
- `math\linear\glm_ray_triangle` — Найти пересечение луча и треугольника алгоритмом Möller–Trumbore.
- `math\linear\glmc_ray_at`
- `math\linear\glmc_ray_triangle`
- `math\linear\glms_ray_`
- `math\linear\glms_ray_at`
- `math\linear\glms_ray_triangle`


<a id="family-spheres"></a>
### Сферы и окружности

- `math\linear\glm_ray_sphere`
- `math\linear\glm_sphere_merge` — Объединить две сферы в новую.
- `math\linear\glm_sphere_point` — Проверить пересечение сферы с точкой.
- `math\linear\glm_sphere_radii` — Получить радиус сферы.
- `math\linear\glm_sphere_sphere` — Проверить пересечение двух сфер.
- `math\linear\glm_sphere_transform` — Применить преобразование к сфере через `glm_mat4_mulv3`.
- `math\linear\glmc_ray_sphere`
- `math\linear\glmc_sphere_merge`
- `math\linear\glmc_sphere_point`
- `math\linear\glmc_sphere_radii`
- `math\linear\glmc_sphere_sphere`
- `math\linear\glmc_sphere_transform`
- `math\linear\glms_ray_sphere`
- `math\linear\glms_sphere_merge` — Объединить две сферы в новую.
- `math\linear\glms_sphere_point` — Проверить пересечение сферы с точкой.
- `math\linear\glms_sphere_radii` — Получить радиус сферы.
- `math\linear\glms_sphere_sphere` — Проверить пересечение двух сфер.
- `math\linear\glms_sphere_transform` — Применить преобразование к сфере через `glm_mat4_mulv3`.


[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
