# Границы, пересечения и видимость

Границы, пересечения и видимость — библиотеки cglm и libfixmatrix.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\linear`.

Ограничивающие объёмы упрощают отбор объектов: AABB задаёт интервалы по осям, сфера — центр и радиус, frustum — область видимости камеры. Выберите проверку пересечения или полного включения в зависимости от задачи.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L8117) | Векторы, матрицы, кватернионы и преобразования для графики. |
| libfixmatrix | [Справка](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L39944) | Небольшие матрицы, векторы и кватернионы на значениях libfixmath Q16.16. |

<a id="purpose-bounds"></a>
## Границы, пересечения и видимость


<a id="family-fixed"></a>
### Вычисления с Q16.16

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `n` | Массивы Q16.16 и число используемых элементов. |
| `a_stride`, `b_stride` | Шаг между элементами в единицах `fix16_t`. |
| `dest`, `tmp`, `size` | Для `fa16_unalias`: назначение, временный буфер и размер копируемого участка в байтах. |

- [`math\linear\fa16_dot`](../../docs/core_catalog/bindings/math.lm2#L39967)
- [`math\linear\fa16_norm`](../../docs/core_catalog/bindings/math.lm2#L39952)
- [`math\linear\fa16_unalias`](../../docs/core_catalog/bindings/math.lm2#L40151)


<a id="family-boxes"></a>
### Ограничивающие прямоугольники

| Аргументы | Назначение и использование |
| --- | --- |
| `box`, `aabb`, `other`, `box1`, `box2`, `aabb1`, `aabb2` | AABB задаётся двумя углами: минимум и максимум; каждый содержит две либо три координаты. |
| `cropBox`, `cropAabb`, `clampBox`, `clampAabb` | Границы для пересечения и ограничения результирующего AABB. |
| `point`, `m` | Проверяемая точка либо матрица преобразования границ. |
| `dest` | Место для полученных двух углов; `glms_*` возвращает структуру значением. |

- [`math\linear\aabb2d_aabb`](../../docs/core_catalog/bindings/math.lm2#L14097) — Проверить пересечение двух AABB.
- [`math\linear\aabb2d_center`](../../docs/core_catalog/bindings/math.lm2#L9718) — Вычислить центр AABB.
- [`math\linear\aabb2d_circle`](../../docs/core_catalog/bindings/math.lm2#L9707) — Проверить пересечение AABB с окружностью.
- [`math\linear\aabb2d_contains`](../../docs/core_catalog/bindings/math.lm2#L14102) — Проверить, содержит ли AABB другой AABB.
- [`math\linear\aabb2d_copy`](../../docs/core_catalog/bindings/math.lm2#L14081) — Скопировать все компоненты `aabb` в `dest`.
- [`math\linear\aabb2d_crop`](../../docs/core_catalog/bindings/math.lm2#L14065) — Обрезать AABB другим AABB.
- [`math\linear\aabb2d_crop_until`](../../docs/core_catalog/bindings/math.lm2#L14048) — Обрезать AABB другим AABB.
- [`math\linear\aabb2d_diag`](../../docs/core_catalog/bindings/math.lm2#L13973) — Расстояние между минимумом и максимумом.
- [`math\linear\aabb2d_invalidate`](../../docs/core_catalog/bindings/math.lm2#L13978) — Сделать минимальные и максимальные границы AABB недействительными.
- [`math\linear\aabb2d_isvalid`](../../docs/core_catalog/bindings/math.lm2#L13983) — Проверить корректность AABB.
- [`math\linear\aabb2d_merge`](../../docs/core_catalog/bindings/math.lm2#L14030) — Объединить два AABB в новый ограничивающий AABB.
- [`math\linear\aabb2d_point`](../../docs/core_catalog/bindings/math.lm2#L9744) — Проверить, находится ли точка внутри AABB.
- [`math\linear\aabb2d_radius`](../../docs/core_catalog/bindings/math.lm2#L13988) — Радиус сферы, охватывающей AABB.
- [`math\linear\aabb2d_sizev`](../../docs/core_catalog/bindings/math.lm2#L9723)
- [`math\linear\aabb2d_transform`](../../docs/core_catalog/bindings/math.lm2#L9897) — Применить преобразование к AABB, выровненному по осям.
- [`math\linear\aabb2d_zero`](../../docs/core_catalog/bindings/math.lm2#L13993) — Обнулить `aabb`.
- [`math\linear\aabb_aabb`](../../docs/core_catalog/bindings/math.lm2#L14285) — Проверить пересечение двух AABB.
- [`math\linear\aabb_center`](../../docs/core_catalog/bindings/math.lm2#L9771) — Вычислить центр AABB.
- [`math\linear\aabb_contains`](../../docs/core_catalog/bindings/math.lm2#L14290) — Проверить, содержит ли AABB другой AABB.
- [`math\linear\aabb_crop`](../../docs/core_catalog/bindings/math.lm2#L14264) — Обрезать ограничивающий параллелепипед другим.
- [`math\linear\aabb_crop_until`](../../docs/core_catalog/bindings/math.lm2#L14242) — Обрезать ограничивающий параллелепипед другим.
- [`math\linear\aabb_invalidate`](../../docs/core_catalog/bindings/math.lm2#L14122) — Сделать минимальные и максимальные границы AABB недействительными.
- [`math\linear\aabb_isvalid`](../../docs/core_catalog/bindings/math.lm2#L14127) — Проверить корректность AABB.
- [`math\linear\aabb_merge`](../../docs/core_catalog/bindings/math.lm2#L14219) — Объединить два ограничивающих AABB в новый.
- [`math\linear\aabb_point`](../../docs/core_catalog/bindings/math.lm2#L9837) — Проверить, находится ли точка внутри AABB.
- [`math\linear\aabb_print`](../../docs/core_catalog/bindings/math.lm2#L9959)
- [`math\linear\aabb_radius`](../../docs/core_catalog/bindings/math.lm2#L14132) — Радиус сферы, охватывающей AABB.
- [`math\linear\aabb_size`](../../docs/core_catalog/bindings/math.lm2#L14137) — Расстояние между минимумом и максимумом.
- [`math\linear\aabb_sphere`](../../docs/core_catalog/bindings/math.lm2#L9858) — Проверить пересечение AABB со сферой.
- [`math\linear\aabb_transform`](../../docs/core_catalog/bindings/math.lm2#L9914) — Применить преобразование к ограничивающему параллелепипеду с гранями вдоль осей (AABB).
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
### Лучи и пересечения

| Аргументы | Назначение и использование |
| --- | --- |
| `orig`, `origin`, `dir`, `direction` | Начало и направление луча — векторы из трёх координат. |
| `v0`, `v1`, `v2` | Три вершины треугольника. |
| `t`, `point` | `ray_at` вычисляет `point = orig + t × dir`; `t` — параметр вдоль луча. |
| `d` | Выходной параметр пересечения луча с треугольником. При единичном направлении он равен расстоянию. |

- [`math\linear\ray_at`](../../docs/core_catalog/bindings/math.lm2#L12677) — Вычислить точку по параметру t: `𝐏(𝑡)=𝐀+𝑡𝐛`.
- [`math\linear\ray_triangle`](../../docs/core_catalog/bindings/math.lm2#L12910) — Найти пересечение луча и треугольника алгоритмом Möller–Trumbore.
- [`math\linear\glmc_ray_at`](../../docs/core_catalog/bindings/math.lm2#L12672)
- [`math\linear\glmc_ray_triangle`](../../docs/core_catalog/bindings/math.lm2#L12900)
- [`math\linear\glms_ray_`](../../docs/core_catalog/bindings/math.lm2#L16939)
- [`math\linear\glms_ray_at`](../../docs/core_catalog/bindings/math.lm2#L12884)
- [`math\linear\glms_ray_triangle`](../../docs/core_catalog/bindings/math.lm2#L12905)


<a id="family-spheres"></a>
### Сферы и окружности

| Аргументы | Назначение и использование |
| --- | --- |
| `s`, `s1`, `s2` | Сфера записывается как `[center.x, center.y, center.z, radius]`. |
| `origin`, `dir`, `point` | Начало луча, единичное направление либо проверяемая точка — векторы из трёх координат. |
| `t1`, `t2` | Выходные параметры ближнего и дальнего пересечения луча со сферой. |
| `m`, `dest` | Матрица преобразования и назначение для результирующей сферы. |

- [`math\linear\ray_sphere`](../../docs/core_catalog/bindings/math.lm2#L12935)
- [`math\linear\sphere_merge`](../../docs/core_catalog/bindings/math.lm2#L19633) — Объединить две сферы в новую.
- [`math\linear\sphere_point`](../../docs/core_catalog/bindings/math.lm2#L19682) — Проверить пересечение сферы с точкой.
- [`math\linear\sphere_radii`](../../docs/core_catalog/bindings/math.lm2#L19590) — Получить радиус сферы.
- [`math\linear\sphere_sphere`](../../docs/core_catalog/bindings/math.lm2#L19616) — Проверить пересечение двух сфер.
- [`math\linear\sphere_transform`](../../docs/core_catalog/bindings/math.lm2#L19661) — Применить преобразование к сфере через `glm_mat4_mulv3`.
- [`math\linear\glmc_ray_sphere`](../../docs/core_catalog/bindings/math.lm2#L12925)
- [`math\linear\glmc_sphere_merge`](../../docs/core_catalog/bindings/math.lm2#L19628)
- [`math\linear\glmc_sphere_point`](../../docs/core_catalog/bindings/math.lm2#L19672)
- [`math\linear\glmc_sphere_radii`](../../docs/core_catalog/bindings/math.lm2#L19580)
- [`math\linear\glmc_sphere_sphere`](../../docs/core_catalog/bindings/math.lm2#L19601)
- [`math\linear\glmc_sphere_transform`](../../docs/core_catalog/bindings/math.lm2#L19656)
- [`math\linear\glms_ray_sphere`](../../docs/core_catalog/bindings/math.lm2#L12930)
- [`math\linear\glms_sphere_merge`](../../docs/core_catalog/bindings/math.lm2#L19606) — Объединить две сферы в новую.
- [`math\linear\glms_sphere_point`](../../docs/core_catalog/bindings/math.lm2#L19677) — Проверить пересечение сферы с точкой.
- [`math\linear\glms_sphere_radii`](../../docs/core_catalog/bindings/math.lm2#L19585) — Получить радиус сферы.
- [`math\linear\glms_sphere_sphere`](../../docs/core_catalog/bindings/math.lm2#L19611) — Проверить пересечение двух сфер.
- [`math\linear\glms_sphere_transform`](../../docs/core_catalog/bindings/math.lm2#L19644) — Применить преобразование к сфере через `glm_mat4_mulv3`.


[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
