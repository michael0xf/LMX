# Камеры и проекции — 2

Камеры и проекции — библиотека cglm.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Группа: `math\linear`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/extras_cglm.lm3) | [Каталог](../../docs/core_catalog/catalog/extras_cglm.lmx) |

<a id="purpose-projection"></a>
## Камеры и проекции

Матрицы вида и проекции, преобразование между экранными и пространственными координатами.

- [`math\linear\glms_look_anyup_lh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2238) — Построить матрицу вида: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_look_anyup_rh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2239) — Построить матрицу вида: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_look_anyup_rh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2240) — Построить матрицу вида: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_look_lh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2241) — Построить матрицу вида: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_look_lh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2242) — Построить матрицу вида: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_look_rh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2243) — Построить матрицу вида: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_look_rh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2244) — Построить матрицу вида: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_lookat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2245) — Построить матрицу вида.
- [`math\linear\glms_lookat_lh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2246) — Построить матрицу вида: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_lookat_lh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2247) — Построить матрицу вида: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_lookat_rh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2248) — Построить матрицу вида: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_lookat_rh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2249) — Построить матрицу вида: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_ortho`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2367) — Построить матрицу ортографической проекции.
- [`math\linear\glms_ortho_aabb`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2368) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду.
- [`math\linear\glms_ortho_aabb_lh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2369) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_ortho_aabb_lh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2370) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_ortho_aabb_p`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2371) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду.
- [`math\linear\glms_ortho_aabb_p_lh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2372) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_ortho_aabb_p_lh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2373) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_ortho_aabb_p_rh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2374) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_ortho_aabb_p_rh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2375) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_ortho_aabb_pz`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2376) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду.
- [`math\linear\glms_ortho_aabb_pz_lh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2377) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_ortho_aabb_pz_lh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2378) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_ortho_aabb_pz_rh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2379) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_ortho_aabb_pz_rh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2380) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_ortho_aabb_rh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2381) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_ortho_aabb_rh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2382) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_ortho_default`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2383) — Построить единичную матрицу ортографической проекции.
- [`math\linear\glms_ortho_default_lh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2384) — Построить единичную матрицу ортографической проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_ortho_default_lh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2385) — Построить единичную матрицу ортографической проекции: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_ortho_default_rh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2386) — Построить единичную матрицу ортографической проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_ortho_default_rh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2387) — Построить единичную матрицу ортографической проекции: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_ortho_default_s`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2388) — Построить матрицу ортографической проекции по заданному размеру куба.
- [`math\linear\glms_ortho_default_s_lh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2389) — Построить матрицу ортографической проекции по заданному размеру куба: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_ortho_default_s_lh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2390) — Построить матрицу ортографической проекции по заданному размеру куба: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_ortho_default_s_rh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2391) — Построить матрицу ортографической проекции по заданному размеру куба: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_ortho_default_s_rh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2392) — Построить матрицу ортографической проекции по заданному размеру куба: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_ortho_lh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2393) — Построить матрицу ортографической проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_ortho_lh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2394) — Построить матрицу ортографической проекции: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_ortho_rh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2395) — Построить матрицу ортографической проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_ortho_rh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2396) — Построить матрицу ортографической проекции: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_persp_aspect`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2400) — Получить соотношение сторон перспективной проекции.
- [`math\linear\glms_persp_aspect_lh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2401) — Получить соотношение сторон перспективной проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_persp_aspect_lh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2402) — Получить соотношение сторон перспективной проекции: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_persp_aspect_rh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2403) — Получить соотношение сторон перспективной проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_persp_aspect_rh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2404) — Получить соотношение сторон перспективной проекции: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_persp_decomp`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2405) — Получить параметры усечённой пирамиды перспективной проекции.
- [`math\linear\glms_persp_decomp_far`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2406) — Получить дальнюю границу перспективной проекции.
- [`math\linear\glms_persp_decomp_far_lh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2407) — Получить дальнюю границу перспективной проекции в левой системе координат с диапазоном отсечения `[-1, 1]`.
- [`math\linear\glms_persp_decomp_far_lh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2408) — Получить дальнюю границу перспективной проекции в левой системе координат с диапазоном отсечения `[0, 1]`.
- [`math\linear\glms_persp_decomp_far_rh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2409) — Получить дальнюю границу перспективной проекции в правой системе координат с диапазоном отсечения `[-1, 1]`.
- [`math\linear\glms_persp_decomp_far_rh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2410) — Получить дальнюю границу перспективной проекции в правой системе координат с диапазоном отсечения `[0, 1]`.
- [`math\linear\glms_persp_decomp_lh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2411) — Получить параметры усечённой пирамиды перспективной проекции в левой системе координат с диапазоном отсечения `[-1, 1]`.
- [`math\linear\glms_persp_decomp_lh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2412) — Получить параметры усечённой пирамиды перспективной проекции в левой системе координат с диапазоном отсечения `[0, 1]`.
- [`math\linear\glms_persp_decomp_near`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2413) — Извлечь ближнюю границу перспективной проекции.
- [`math\linear\glms_persp_decomp_near_lh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2414) — Извлечь ближнюю границу перспективной проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_persp_decomp_near_lh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2415) — Извлечь ближнюю границу перспективной проекции: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_persp_decomp_near_rh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2416) — Извлечь ближнюю границу перспективной проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_persp_decomp_near_rh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2417) — Извлечь ближнюю границу перспективной проекции: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_persp_decomp_rh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2418) — Получить параметры усечённой пирамиды перспективной проекции в правой системе координат с диапазоном отсечения `[-1, 1]`.
- [`math\linear\glms_persp_decomp_rh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2419) — Получить параметры усечённой пирамиды перспективной проекции в правой системе координат с диапазоном отсечения `[0, 1]`.
- [`math\linear\glms_persp_decomp_x`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2420) — Извлечь левую и правую границы перспективной проекции по оси x.
- [`math\linear\glms_persp_decomp_x_lh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2421) — Получить левую и правую границы перспективной проекции вдоль оси X в левой системе координат с диапазоном отсечения `[-1, 1]`.
- [`math\linear\glms_persp_decomp_x_lh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2422) — Извлечь левую и правую границы перспективной проекции по оси x: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_persp_decomp_x_rh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2423) — Извлечь левую и правую границы перспективной проекции по оси x: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_persp_decomp_x_rh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2424) — Извлечь левую и правую границы перспективной проекции по оси x: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_persp_decomp_y`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2425) — Извлечь верхнюю и нижнюю границы перспективной проекции по оси y.
- [`math\linear\glms_persp_decomp_y_lh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2426) — Извлечь верхнюю и нижнюю границы перспективной проекции по оси y: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_persp_decomp_y_lh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2427) — Извлечь верхнюю и нижнюю границы перспективной проекции по оси y: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_persp_decomp_y_rh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2428) — Извлечь верхнюю и нижнюю границы перспективной проекции по оси y: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_persp_decomp_y_rh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2429) — Извлечь верхнюю и нижнюю границы перспективной проекции по оси y: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_persp_decomp_z`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2430) — Извлечь ближнюю и дальнюю границы перспективной проекции по оси z.
- [`math\linear\glms_persp_decomp_z_lh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2431) — Извлечь ближнюю и дальнюю границы перспективной проекции по оси z: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_persp_decomp_z_lh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2432) — Извлечь ближнюю и дальнюю границы перспективной проекции по оси z: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_persp_decomp_z_rh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2433) — Извлечь ближнюю и дальнюю границы перспективной проекции по оси z: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_persp_decomp_z_rh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2434) — Извлечь ближнюю и дальнюю границы перспективной проекции по оси z: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_persp_decompv`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2435) — Получить сразу все параметры усечённой пирамиды перспективной проекции.
- [`math\linear\glms_persp_decompv_lh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2436) — Получить сразу все параметры усечённой пирамиды перспективной проекции в левой системе координат с диапазоном отсечения `[-1, 1]`.
- [`math\linear\glms_persp_decompv_lh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2437) — Получить сразу все параметры усечённой пирамиды перспективной проекции в левой системе координат с диапазоном отсечения `[0, 1]`.
- [`math\linear\glms_persp_decompv_rh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2438) — Получить сразу все параметры усечённой пирамиды перспективной проекции в правой системе координат с диапазоном отсечения `[-1, 1]`.
- [`math\linear\glms_persp_decompv_rh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2439) — Получить сразу все параметры усечённой пирамиды перспективной проекции в правой системе координат с диапазоном отсечения `[0, 1]`.
- [`math\linear\glms_persp_fovy`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2440) — Получить угол обзора по оси Y в радианах.
- [`math\linear\glms_persp_fovy_lh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2441) — Получить угол обзора по оси Y в радианах: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_persp_fovy_lh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2442) — Получить угол обзора по оси Y в радианах: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_persp_fovy_rh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2443) — Получить угол обзора по оси Y в радианах: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_persp_fovy_rh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2444) — Получить угол обзора по оси Y в радианах: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_persp_move_far`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2445) — Увеличить дальнюю границу матрицы перспективной проекции.
- [`math\linear\glms_persp_move_far_lh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2446) — Увеличить дальнюю границу матрицы перспективной проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_persp_move_far_lh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2447) — Увеличить дальнюю границу матрицы перспективной проекции: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_persp_move_far_rh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2448) — Увеличить дальнюю границу матрицы перспективной проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_persp_move_far_rh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2449) — Увеличить дальнюю границу матрицы перспективной проекции: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_persp_sizes`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2450) — Получить размеры ближней и дальней плоскостей перспективной проекции.
- [`math\linear\glms_persp_sizes_lh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2451) — Получить размеры ближней и дальней плоскостей перспективной проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_persp_sizes_lh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2452) — Получить размеры ближней и дальней плоскостей перспективной проекции: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_persp_sizes_rh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2453) — Получить размеры ближней и дальней плоскостей перспективной проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_persp_sizes_rh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2454) — Получить размеры ближней и дальней плоскостей перспективной проекции: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_perspective`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2455) — Построить матрицу перспективной проекции.
- [`math\linear\glms_perspective_default`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2456) — Построить матрицу перспективной проекции с ближней и дальней границами и углом по умолчанию.
- [`math\linear\glms_perspective_default_lh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2457) — Построить матрицу перспективной проекции с ближней и дальней границами и углом по умолчанию: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_perspective_default_lh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2458) — Построить матрицу перспективной проекции с ближней и дальней границами и углом по умолчанию: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_perspective_default_rh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2459) — Построить матрицу перспективной проекции с ближней и дальней границами и углом по умолчанию: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_perspective_default_rh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2460) — Построить матрицу перспективной проекции с ближней и дальней границами и углом по умолчанию: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_perspective_lh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2461) — Построить матрицу перспективной проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_perspective_lh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2462) — Построить матрицу перспективной проекции: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_perspective_resize`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2463) — Изменить матрицу перспективной проекции по соотношению сторон `width / height`, например при изменении размера окна или области просмотра.
- [`math\linear\glms_perspective_resize_lh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2464) — Изменить матрицу перспективной проекции по `width / height`: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_perspective_resize_lh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2465) — Изменить матрицу перспективной проекции по `width / height`: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_perspective_resize_rh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2466) — Изменить матрицу перспективной проекции по `width / height`: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_perspective_resize_rh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2467) — Изменить матрицу перспективной проекции по `width / height`: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_perspective_rh_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2468) — Построить матрицу перспективной проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_perspective_rh_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2469) — Построить матрицу перспективной проекции: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_project`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2472) — Преобразовать координаты объекта в оконные координаты.
- [`math\linear\glms_project_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2473) — Преобразовать координаты объекта в оконные координаты.
- [`math\linear\glms_project_z`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2474) — Преобразовать координату z объекта в оконные координаты.
- [`math\linear\glms_project_z_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2475) — Преобразовать координату z объекта в оконные координаты.
- [`math\linear\glms_project_z_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2476) — Преобразовать координату z объекта в оконные координаты.
- [`math\linear\glms_project_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2477) — Преобразовать координаты объекта в оконные координаты.
- [`math\linear\glms_unproject`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2563) — Преобразовать заданные координаты области просмотра в указанное пространство. Матрица должна содержать матрицу проекции.
- [`math\linear\glms_unprojecti`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2564) — Преобразовать заданные координаты области просмотра в указанное пространство. Матрица должна содержать матрицу проекции.
- [`math\linear\glms_unprojecti_no`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2565) — Преобразовать заданные координаты области просмотра в указанное пространство. Матрица должна содержать матрицу проекции.
- [`math\linear\glms_unprojecti_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2566) — Преобразовать заданные координаты области просмотра в указанное пространство. Матрица должна содержать матрицу проекции.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
