# Границы, пересечения и видимость

Границы, пересечения и видимость — библиотеки cglm и libfixmatrix.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\linear`.

Ограничивающие объёмы упрощают отбор объектов: AABB задаёт интервалы по осям, сфера — центр и радиус, frustum — область видимости камеры. Выберите проверку пересечения или полного включения в зависимости от задачи.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L9029) | Векторы, матрицы, кватернионы и преобразования для графики. |
| libfixmatrix | [Справка](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L45488) | Небольшие матрицы, векторы и кватернионы на значениях libfixmath Q16.16. |

<a id="purpose-bounds"></a>
## Границы, пересечения и видимость


<a id="family-fixed"></a>
### Вычисления с Q16.16

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `n` | Массивы Q16.16 и число используемых элементов. |
| `a_stride`, `b_stride` | Шаг между элементами в единицах `fix16_t`. |
| `dest`, `tmp`, `size` | Для `fa16_unalias`: назначение, временный буфер и размер копируемого участка в байтах. |

- [`math\linear\fa16_dot`](../../docs/core_catalog/bindings/math.lm2#L47874)
- [`math\linear\fa16_norm`](../../docs/core_catalog/bindings/math.lm2#L47875)
- [`math\linear\fa16_unalias`](../../docs/core_catalog/bindings/math.lm2#L47876)


<a id="family-boxes"></a>
### Ограничивающие прямоугольники

| Аргументы | Назначение и использование |
| --- | --- |
| `box`, `aabb`, `other`, `box1`, `box2`, `aabb1`, `aabb2` | AABB задаётся двумя углами: минимум и максимум; каждый содержит две либо три координаты. |
| `cropBox`, `cropAabb`, `clampBox`, `clampAabb` | Границы для пересечения и ограничения результирующего AABB. |
| `point`, `m` | Проверяемая точка либо матрица преобразования границ. |
| `dest` | Место для полученных двух углов; `glms_*` возвращает структуру значением. |

- [`math\linear\aabb2d_aabb`](../../docs/core_catalog/bindings/math.lm2#L47771) — Проверить пересечение двух AABB.
- [`math\linear\aabb2d_center`](../../docs/core_catalog/bindings/math.lm2#L47772) — Вычислить центр AABB.
- [`math\linear\aabb2d_circle`](../../docs/core_catalog/bindings/math.lm2#L47773) — Проверить пересечение AABB с окружностью.
- [`math\linear\aabb2d_contains`](../../docs/core_catalog/bindings/math.lm2#L47774) — Проверить, содержит ли AABB другой AABB.
- [`math\linear\aabb2d_copy`](../../docs/core_catalog/bindings/math.lm2#L47775) — Скопировать все компоненты `aabb` в `dest`.
- [`math\linear\aabb2d_crop`](../../docs/core_catalog/bindings/math.lm2#L47776) — Обрезать AABB другим AABB.
- [`math\linear\aabb2d_crop_until`](../../docs/core_catalog/bindings/math.lm2#L47777) — Обрезать AABB другим AABB.
- [`math\linear\aabb2d_diag`](../../docs/core_catalog/bindings/math.lm2#L47778) — Расстояние между минимумом и максимумом.
- [`math\linear\aabb2d_invalidate`](../../docs/core_catalog/bindings/math.lm2#L47779) — Сделать минимальные и максимальные границы AABB недействительными.
- [`math\linear\aabb2d_isvalid`](../../docs/core_catalog/bindings/math.lm2#L47780) — Проверить корректность AABB.
- [`math\linear\aabb2d_merge`](../../docs/core_catalog/bindings/math.lm2#L47781) — Объединить два AABB в новый ограничивающий AABB.
- [`math\linear\aabb2d_point`](../../docs/core_catalog/bindings/math.lm2#L47782) — Проверить, находится ли точка внутри AABB.
- [`math\linear\aabb2d_radius`](../../docs/core_catalog/bindings/math.lm2#L47783) — Радиус сферы, охватывающей AABB.
- [`math\linear\aabb2d_sizev`](../../docs/core_catalog/bindings/math.lm2#L47784)
- [`math\linear\aabb2d_transform`](../../docs/core_catalog/bindings/math.lm2#L47785) — Применить преобразование к AABB, выровненному по осям.
- [`math\linear\aabb2d_zero`](../../docs/core_catalog/bindings/math.lm2#L47786) — Обнулить `aabb`.
- [`math\linear\aabb_aabb`](../../docs/core_catalog/bindings/math.lm2#L47787) — Проверить пересечение двух AABB.
- [`math\linear\aabb_center`](../../docs/core_catalog/bindings/math.lm2#L47788) — Вычислить центр AABB.
- [`math\linear\aabb_contains`](../../docs/core_catalog/bindings/math.lm2#L47789) — Проверить, содержит ли AABB другой AABB.
- [`math\linear\aabb_crop`](../../docs/core_catalog/bindings/math.lm2#L47790) — Обрезать ограничивающий параллелепипед другим.
- [`math\linear\aabb_crop_until`](../../docs/core_catalog/bindings/math.lm2#L47791) — Обрезать ограничивающий параллелепипед другим.
- [`math\linear\aabb_invalidate`](../../docs/core_catalog/bindings/math.lm2#L47793) — Сделать минимальные и максимальные границы AABB недействительными.
- [`math\linear\aabb_isvalid`](../../docs/core_catalog/bindings/math.lm2#L47794) — Проверить корректность AABB.
- [`math\linear\aabb_merge`](../../docs/core_catalog/bindings/math.lm2#L47795) — Объединить два ограничивающих AABB в новый.
- [`math\linear\aabb_point`](../../docs/core_catalog/bindings/math.lm2#L47796) — Проверить, находится ли точка внутри AABB.
- [`math\linear\aabb_print`](../../docs/core_catalog/bindings/math.lm2#L47797)
- [`math\linear\aabb_radius`](../../docs/core_catalog/bindings/math.lm2#L47798) — Радиус сферы, охватывающей AABB.
- [`math\linear\aabb_size`](../../docs/core_catalog/bindings/math.lm2#L47799) — Расстояние между минимумом и максимумом.
- [`math\linear\aabb_sphere`](../../docs/core_catalog/bindings/math.lm2#L47800) — Проверить пересечение AABB со сферой.
- [`math\linear\aabb_transform`](../../docs/core_catalog/bindings/math.lm2#L47801) — Применить преобразование к ограничивающему параллелепипеду с гранями вдоль осей (AABB).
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
### Лучи и пересечения

| Аргументы | Назначение и использование |
| --- | --- |
| `orig`, `origin`, `dir`, `direction` | Начало и направление луча — векторы из трёх координат. |
| `v0`, `v1`, `v2` | Три вершины треугольника. |
| `t`, `point` | `ray_at` вычисляет `point = orig + t × dir`; `t` — параметр вдоль луча. |
| `d` | Выходной параметр пересечения луча с треугольником. При единичном направлении он равен расстоянию. |

- [`math\linear\ray_at`](../../docs/core_catalog/bindings/math.lm2#L49866) — Вычислить точку по параметру t: `𝐏(𝑡)=𝐀+𝑡𝐛`.
- [`math\linear\ray_triangle`](../../docs/core_catalog/bindings/math.lm2#L49868) — Найти пересечение луча и треугольника алгоритмом Möller–Trumbore.
- [`math\linear\glmc_ray_at`](../../docs/core_catalog/bindings/math.lm2#L48364)
- [`math\linear\glmc_ray_triangle`](../../docs/core_catalog/bindings/math.lm2#L48366)
- [`math\linear\glms_ray_`](../../docs/core_catalog/bindings/math.lm2#L49095)
- [`math\linear\glms_ray_at`](../../docs/core_catalog/bindings/math.lm2#L49096)
- [`math\linear\glms_ray_triangle`](../../docs/core_catalog/bindings/math.lm2#L49098)


<a id="family-spheres"></a>
### Сферы и окружности

| Аргументы | Назначение и использование |
| --- | --- |
| `s`, `s1`, `s2` | Сфера записывается как `[center.x, center.y, center.z, radius]`. |
| `origin`, `dir`, `point` | Начало луча, единичное направление либо проверяемая точка — векторы из трёх координат. |
| `t1`, `t2` | Выходные параметры ближнего и дальнего пересечения луча со сферой. |
| `m`, `dest` | Матрица преобразования и назначение для результирующей сферы. |

- [`math\linear\ray_sphere`](../../docs/core_catalog/bindings/math.lm2#L49867)
- [`math\linear\sphere_merge`](../../docs/core_catalog/bindings/math.lm2#L49902) — Объединить две сферы в новую.
- [`math\linear\sphere_point`](../../docs/core_catalog/bindings/math.lm2#L49903) — Проверить пересечение сферы с точкой.
- [`math\linear\sphere_radii`](../../docs/core_catalog/bindings/math.lm2#L49904) — Получить радиус сферы.
- [`math\linear\sphere_sphere`](../../docs/core_catalog/bindings/math.lm2#L49905) — Проверить пересечение двух сфер.
- [`math\linear\sphere_transform`](../../docs/core_catalog/bindings/math.lm2#L49906) — Применить преобразование к сфере через `glm_mat4_mulv3`.
- [`math\linear\glmc_ray_sphere`](../../docs/core_catalog/bindings/math.lm2#L48365)
- [`math\linear\glmc_sphere_merge`](../../docs/core_catalog/bindings/math.lm2#L48391)
- [`math\linear\glmc_sphere_point`](../../docs/core_catalog/bindings/math.lm2#L48392)
- [`math\linear\glmc_sphere_radii`](../../docs/core_catalog/bindings/math.lm2#L48393)
- [`math\linear\glmc_sphere_sphere`](../../docs/core_catalog/bindings/math.lm2#L48394)
- [`math\linear\glmc_sphere_transform`](../../docs/core_catalog/bindings/math.lm2#L48395)
- [`math\linear\glms_ray_sphere`](../../docs/core_catalog/bindings/math.lm2#L49097)
- [`math\linear\glms_sphere_merge`](../../docs/core_catalog/bindings/math.lm2#L49121) — Объединить две сферы в новую.
- [`math\linear\glms_sphere_point`](../../docs/core_catalog/bindings/math.lm2#L49122) — Проверить пересечение сферы с точкой.
- [`math\linear\glms_sphere_radii`](../../docs/core_catalog/bindings/math.lm2#L49123) — Получить радиус сферы.
- [`math\linear\glms_sphere_sphere`](../../docs/core_catalog/bindings/math.lm2#L49124) — Проверить пересечение двух сфер.
- [`math\linear\glms_sphere_transform`](../../docs/core_catalog/bindings/math.lm2#L49125) — Применить преобразование к сфере через `glm_mat4_mulv3`.


[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
