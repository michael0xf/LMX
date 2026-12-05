# Границы, пересечения и видимость

Границы, пересечения и видимость — библиотеки cglm и libfixmatrix.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `n` | Массивы Q16.16 и число используемых элементов. |
| `a_stride`, `b_stride` | Шаг между элементами в единицах `fix16_t`. |
| `dest`, `tmp`, `size` | Для `fa16_unalias`: назначение, временный буфер и размер копируемого участка в байтах. |

- [`math\linear\fa16_dot`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L486)
- [`math\linear\fa16_norm`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L502)
- [`math\linear\fa16_unalias`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L516)


<a id="family-boxes"></a>
### Ограничивающие прямоугольники

| Аргументы | Назначение и использование |
| --- | --- |
| `box`, `aabb`, `other`, `box1`, `box2`, `aabb1`, `aabb2` | AABB задаётся двумя углами: минимум и максимум; каждый содержит две либо три координаты. |
| `cropBox`, `cropAabb`, `clampBox`, `clampAabb` | Границы для пересечения и ограничения результирующего AABB. |
| `point`, `m` | Проверяемая точка либо матрица преобразования границ. |
| `dest` | Место для полученных двух углов; `glms_*` возвращает структуру значением. |

- [`math\linear\glm_aabb2d_aabb`](../../docs/core_catalog/bindings/extras_cglm.lm3#L20988) — Проверить пересечение двух AABB.
- [`math\linear\glm_aabb2d_center`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21001) — Вычислить центр AABB.
- [`math\linear\glm_aabb2d_circle`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21014) — Проверить пересечение AABB с окружностью.
- [`math\linear\glm_aabb2d_contains`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21027) — Проверить, содержит ли AABB другой AABB.
- [`math\linear\glm_aabb2d_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21040) — Скопировать все компоненты `aabb` в `dest`.
- [`math\linear\glm_aabb2d_crop`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21053) — Обрезать AABB другим AABB.
- [`math\linear\glm_aabb2d_crop_until`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21067) — Обрезать AABB другим AABB.
- [`math\linear\glm_aabb2d_diag`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21082) — Расстояние между минимумом и максимумом.
- [`math\linear\glm_aabb2d_invalidate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21094) — Сделать минимальные и максимальные границы AABB недействительными.
- [`math\linear\glm_aabb2d_isvalid`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21106) — Проверить корректность AABB.
- [`math\linear\glm_aabb2d_merge`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21118) — Объединить два AABB в новый ограничивающий AABB.
- [`math\linear\glm_aabb2d_point`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21132) — Проверить, находится ли точка внутри AABB.
- [`math\linear\glm_aabb2d_radius`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21145) — Радиус сферы, охватывающей AABB.
- [`math\linear\glm_aabb2d_sizev`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21157)
- [`math\linear\glm_aabb2d_transform`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21170) — Применить преобразование к AABB, выровненному по осям.
- [`math\linear\glm_aabb2d_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21184) — Обнулить `aabb`.
- [`math\linear\glm_aabb_aabb`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21196) — Проверить пересечение двух AABB.
- [`math\linear\glm_aabb_center`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21209) — Вычислить центр AABB.
- [`math\linear\glm_aabb_contains`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21222) — Проверить, содержит ли AABB другой AABB.
- [`math\linear\glm_aabb_crop`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21235) — Обрезать ограничивающий параллелепипед другим.
- [`math\linear\glm_aabb_crop_until`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21249) — Обрезать ограничивающий параллелепипед другим.
- [`math\linear\glm_aabb_invalidate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21277) — Сделать минимальные и максимальные границы AABB недействительными.
- [`math\linear\glm_aabb_isvalid`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21289) — Проверить корректность AABB.
- [`math\linear\glm_aabb_merge`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21301) — Объединить два ограничивающих AABB в новый.
- [`math\linear\glm_aabb_point`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21315) — Проверить, находится ли точка внутри AABB.
- [`math\linear\glm_aabb_print`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21328)
- [`math\linear\glm_aabb_radius`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21342) — Радиус сферы, охватывающей AABB.
- [`math\linear\glm_aabb_size`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21354) — Расстояние между минимумом и максимумом.
- [`math\linear\glm_aabb_sphere`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21366) — Проверить пересечение AABB со сферой.
- [`math\linear\glm_aabb_transform`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21379) — Применить преобразование к ограничивающему параллелепипеду с гранями вдоль осей (AABB).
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
### Лучи и пересечения

| Аргументы | Назначение и использование |
| --- | --- |
| `orig`, `origin`, `dir`, `direction` | Начало и направление луча — векторы из трёх координат. |
| `v0`, `v1`, `v2` | Три вершины треугольника. |
| `t`, `point` | `ray_at` вычисляет `point = orig + t × dir`; `t` — параметр вдоль луча. |
| `d` | Выходной параметр пересечения луча с треугольником. При единичном направлении он равен расстоянию. |

- [`math\linear\glm_ray_at`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28227) — Вычислить точку по параметру t: `𝐏(𝑡)=𝐀+𝑡𝐛`.
- [`math\linear\glm_ray_triangle`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28258) — Найти пересечение луча и треугольника алгоритмом Möller–Trumbore.
- [`math\linear\glmc_ray_at`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38360)
- [`math\linear\glmc_ray_triangle`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38391)
- [`math\linear\glms_ray_`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48039)
- [`math\linear\glms_ray_at`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48051)
- [`math\linear\glms_ray_triangle`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48081)


<a id="family-spheres"></a>
### Сферы и окружности

| Аргументы | Назначение и использование |
| --- | --- |
| `s`, `s1`, `s2` | Сфера записывается как `[center.x, center.y, center.z, radius]`. |
| `origin`, `dir`, `point` | Начало луча, единичное направление либо проверяемая точка — векторы из трёх координат. |
| `t1`, `t2` | Выходные параметры ближнего и дальнего пересечения луча со сферой. |
| `m`, `dest` | Матрица преобразования и назначение для результирующей сферы. |

- [`math\linear\glm_ray_sphere`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28242)
- [`math\linear\glm_sphere_merge`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28723) — Объединить две сферы в новую.
- [`math\linear\glm_sphere_point`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28737) — Проверить пересечение сферы с точкой.
- [`math\linear\glm_sphere_radii`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28750) — Получить радиус сферы.
- [`math\linear\glm_sphere_sphere`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28762) — Проверить пересечение двух сфер.
- [`math\linear\glm_sphere_transform`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28775) — Применить преобразование к сфере через `glm_mat4_mulv3`.
- [`math\linear\glmc_ray_sphere`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38375)
- [`math\linear\glmc_sphere_merge`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38739)
- [`math\linear\glmc_sphere_point`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38753)
- [`math\linear\glmc_sphere_radii`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38766)
- [`math\linear\glmc_sphere_sphere`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38778)
- [`math\linear\glmc_sphere_transform`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38791)
- [`math\linear\glms_ray_sphere`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48065)
- [`math\linear\glms_sphere_merge`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48389) — Объединить две сферы в новую.
- [`math\linear\glms_sphere_point`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48402) — Проверить пересечение сферы с точкой.
- [`math\linear\glms_sphere_radii`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48415) — Получить радиус сферы.
- [`math\linear\glms_sphere_sphere`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48427) — Проверить пересечение двух сфер.
- [`math\linear\glms_sphere_transform`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48440) — Применить преобразование к сфере через `glm_mat4_mulv3`.


[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
