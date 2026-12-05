# Камеры и проекции — 1

Камеры и проекции — библиотека cglm.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Группа: `math\linear`.

Матрица вида задаёт положение камеры, матрица проекции — преобразование её пространства в clip space. Суффиксы `lh` и `rh` выбирают левую и правую системы координат; `zo` и `no` — диапазон глубины `[0, 1]` или `[-1, 1]`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/extras_cglm.lm3) | Векторы, матрицы, кватернионы и преобразования для графики. |

<a id="purpose-projection"></a>
## Камеры и проекции

Матрицы вида и проекции, преобразование между экранными и пространственными координатами.


<a id="family-perspective"></a>
### Перспективная проекция

- `math\linear\glm_aabb_frustum` — Проверить пересечение AABB с плоскостями усечённой пирамиды видимости.
- `math\linear\glm_frustum` — Построить матрицу перспективной проекции.
- `math\linear\glm_frustum_box` — Найти ограничивающий параллелепипед объёма видимости относительно заданной матрицы, например матрицы вида.
- `math\linear\glm_frustum_center` — Найти центр объёма видимости.
- `math\linear\glm_frustum_corners` — Извлечь углы объёма видимости по координатам пространства отсечения.
- `math\linear\glm_frustum_corners_at` — Найти углы плоскости между ближней и дальней плоскостями, параллельной им.
- `math\linear\glm_frustum_lh_no` — Построить матрицу перспективной проекции: левая система координат, пространство отсечения [-1, 1].
- `math\linear\glm_frustum_lh_zo` — Построить матрицу перспективной проекции: левая система координат, пространство отсечения [0, 1].
- `math\linear\glm_frustum_planes` — Извлечь плоскости объёма видимости.
- `math\linear\glm_frustum_rh_no` — Построить матрицу перспективной проекции: правая система координат, пространство отсечения [-1, 1].
- `math\linear\glm_frustum_rh_zo` — Построить матрицу перспективной проекции: правая система координат, пространство отсечения [0, 1].
- `math\linear\glm_persp_move_far` — Увеличить дальнюю границу матрицы перспективной проекции.
- `math\linear\glm_persp_move_far_lh_no` — Увеличить дальнюю границу матрицы перспективной проекции: левая система координат, пространство отсечения [-1, 1].
- `math\linear\glm_persp_move_far_lh_zo` — Увеличить дальнюю границу матрицы перспективной проекции: левая система координат, глубина пространства отсечения от 0 до 1.
- `math\linear\glm_persp_move_far_rh_no` — Увеличить дальнюю границу матрицы перспективной проекции: правая система координат, пространство отсечения [-1, 1].
- `math\linear\glm_persp_move_far_rh_zo` — Увеличить дальнюю границу матрицы перспективной проекции: правая система координат, пространство отсечения [0, 1].
- `math\linear\glm_perspective` — Построить матрицу перспективной проекции.
- `math\linear\glm_perspective_default` — Построить матрицу перспективной проекции с ближней и дальней границами и углом по умолчанию.
- `math\linear\glm_perspective_default_infinite` — Построить матрицу перспективной проекции с бесконечной дальней границей и ближней границей и углом по умолчанию.
- `math\linear\glm_perspective_default_infinite_lh_no` — Построить матрицу перспективной проекции с бесконечной дальней границей и ближней границей и углом по умолчанию: левая система координат, пространство отсечения [-1, 1].
- `math\linear\glm_perspective_default_infinite_lh_zo` — Построить матрицу перспективной проекции с бесконечной дальней границей и ближней границей и углом по умолчанию: левая система координат, пространство отсечения [0, 1].
- `math\linear\glm_perspective_default_infinite_rh_no` — Построить матрицу перспективной проекции с бесконечной дальней границей и ближней границей и углом по умолчанию: правая система координат, пространство отсечения [-1, 1].
- `math\linear\glm_perspective_default_infinite_rh_zo` — Построить матрицу перспективной проекции с бесконечной дальней границей и ближней границей и углом по умолчанию: правая система координат, пространство отсечения [0, 1].
- `math\linear\glm_perspective_default_lh_no` — Построить матрицу перспективной проекции с ближней и дальней границами и углом по умолчанию: левая система координат, пространство отсечения [-1, 1].
- `math\linear\glm_perspective_default_lh_zo` — Построить матрицу перспективной проекции с ближней и дальней границами и углом по умолчанию: левая система координат, пространство отсечения [0, 1].
- `math\linear\glm_perspective_default_rh_no` — Построить матрицу перспективной проекции с ближней и дальней границами и углом по умолчанию: правая система координат, пространство отсечения [-1, 1].
- `math\linear\glm_perspective_default_rh_zo` — Построить матрицу перспективной проекции с ближней и дальней границами и углом по умолчанию: правая система координат, пространство отсечения [0, 1].
- `math\linear\glm_perspective_infinite` — Построить матрицу перспективной проекции с бесконечной дальней границей.
- `math\linear\glm_perspective_infinite_lh_no` — Построить матрицу перспективной проекции с бесконечной дальней границей: левая система координат, пространство отсечения [-1, 1].
- `math\linear\glm_perspective_infinite_lh_zo` — Построить матрицу перспективной проекции с бесконечной дальней границей: левая система координат, пространство отсечения [0, 1].
- `math\linear\glm_perspective_infinite_rh_no` — Построить матрицу перспективной проекции с бесконечной дальней границей: правая система координат, пространство отсечения [-1, 1].
- `math\linear\glm_perspective_infinite_rh_zo` — Построить матрицу перспективной проекции с бесконечной дальней границей: правая система координат, пространство отсечения [0, 1].
- `math\linear\glm_perspective_lh_no` — Построить матрицу перспективной проекции: левая система координат, пространство отсечения [-1, 1].
- `math\linear\glm_perspective_lh_zo` — Построить матрицу перспективной проекции: левая система координат, пространство отсечения [0, 1].
- `math\linear\glm_perspective_resize` — Изменить матрицу перспективной проекции по соотношению сторон `width / height`, например при изменении размера окна или области просмотра.
- `math\linear\glm_perspective_resize_lh_no` — Изменить матрицу перспективной проекции по `width / height`: левая система координат, пространство отсечения [-1, 1].
- `math\linear\glm_perspective_resize_lh_zo` — Изменить матрицу перспективной проекции по соотношению сторон `width / height`, например при изменении размера окна или области просмотра.
- `math\linear\glm_perspective_resize_rh_no` — Изменить матрицу перспективной проекции по `width / height`: правая система координат, пространство отсечения [-1, 1].
- `math\linear\glm_perspective_resize_rh_zo` — Изменить матрицу перспективной проекции по `width / height`: правая система координат, пространство отсечения [0, 1].
- `math\linear\glm_perspective_rh_no` — Построить матрицу перспективной проекции: правая система координат, пространство отсечения [-1, 1].
- `math\linear\glm_perspective_rh_zo` — Построить матрицу перспективной проекции: правая система координат, пространство отсечения [0, 1].
- `math\linear\glmc_aabb_frustum`
- `math\linear\glmc_frustum`
- `math\linear\glmc_frustum_box`
- `math\linear\glmc_frustum_center`
- `math\linear\glmc_frustum_corners`
- `math\linear\glmc_frustum_corners_at`
- `math\linear\glmc_frustum_lh_no`
- `math\linear\glmc_frustum_lh_zo`
- `math\linear\glmc_frustum_planes`
- `math\linear\glmc_frustum_rh_no`
- `math\linear\glmc_frustum_rh_zo`
- `math\linear\glmc_persp_move_far`
- `math\linear\glmc_persp_move_far_lh_no`
- `math\linear\glmc_persp_move_far_lh_zo`
- `math\linear\glmc_persp_move_far_rh_no`
- `math\linear\glmc_persp_move_far_rh_zo`
- `math\linear\glmc_perspective`
- `math\linear\glmc_perspective_default`
- `math\linear\glmc_perspective_default_infinite`
- `math\linear\glmc_perspective_infinite`
- `math\linear\glmc_perspective_lh_no`
- `math\linear\glmc_perspective_lh_zo`
- `math\linear\glmc_perspective_resize`
- `math\linear\glmc_perspective_resize_lh_no`
- `math\linear\glmc_perspective_resize_lh_zo`
- `math\linear\glmc_perspective_resize_rh_no`
- `math\linear\glmc_perspective_resize_rh_zo`
- `math\linear\glmc_perspective_rh_no`
- `math\linear\glmc_perspective_rh_zo`
- `math\linear\glms_aabb_frustum`
- `math\linear\glms_frustum` — Построить матрицу перспективной проекции.
- `math\linear\glms_frustum_box` — Найти ограничивающий параллелепипед объёма видимости относительно заданной матрицы, например матрицы вида.
- `math\linear\glms_frustum_center` — Найти центр объёма видимости.
- `math\linear\glms_frustum_corners` — Извлечь углы объёма видимости по координатам пространства отсечения.
- `math\linear\glms_frustum_corners_at` — Найти углы плоскости между ближней и дальней плоскостями, параллельной им.
- `math\linear\glms_frustum_lh_no` — Построить матрицу перспективной проекции: левая система координат, пространство отсечения [-1, 1].
- `math\linear\glms_frustum_lh_zo` — Построить матрицу перспективной проекции: левая система координат, пространство отсечения [0, 1].
- `math\linear\glms_frustum_planes` — Извлечь плоскости объёма видимости.
- `math\linear\glms_frustum_rh_no` — Построить матрицу перспективной проекции: правая система координат, пространство отсечения [-1, 1].
- `math\linear\glms_frustum_rh_zo` — Построить матрицу перспективной проекции: правая система координат, пространство отсечения [0, 1].


<a id="family-view"></a>
### Положение камеры и матрица вида

- `math\linear\glm_look` — Построить матрицу вида.
- `math\linear\glm_look_anyup` — Построить матрицу вида.
- `math\linear\glm_look_anyup_lh` — Построить матрицу вида в левой системе координат.
- `math\linear\glm_look_anyup_lh_no` — Построить матрицу вида в левой системе координат.
- `math\linear\glm_look_anyup_lh_zo` — Построить матрицу вида в левой системе координат.
- `math\linear\glm_look_anyup_rh` — Построить матрицу вида в правой системе координат.
- `math\linear\glm_look_anyup_rh_no` — Построить матрицу вида в правой системе координат.
- `math\linear\glm_look_anyup_rh_zo` — Построить матрицу вида в правой системе координат.
- `math\linear\glm_look_lh` — Построить матрицу вида в левой системе координат.
- `math\linear\glm_look_lh_no` — Построить матрицу вида в левой системе координат.
- `math\linear\glm_look_lh_zo` — Построить матрицу вида в левой системе координат.
- `math\linear\glm_look_rh` — Построить матрицу вида в правой системе координат.
- `math\linear\glm_look_rh_no` — Построить матрицу вида в правой системе координат.
- `math\linear\glm_look_rh_zo` — Построить матрицу вида в правой системе координат.
- `math\linear\glm_lookat` — Построить матрицу вида.
- `math\linear\glm_lookat_lh` — Построить матрицу вида в левой системе координат.
- `math\linear\glm_lookat_lh_no` — Построить матрицу вида в левой системе координат.
- `math\linear\glm_lookat_lh_zo` — Построить матрицу вида в левой системе координат.
- `math\linear\glm_lookat_rh` — Построить матрицу вида в правой системе координат.
- `math\linear\glm_lookat_rh_no` — Построить матрицу вида в правой системе координат.
- `math\linear\glm_lookat_rh_zo` — Построить матрицу вида в правой системе координат.
- `math\linear\glmc_look`
- `math\linear\glmc_look_anyup`
- `math\linear\glmc_look_anyup_lh_no`
- `math\linear\glmc_look_anyup_lh_zo`
- `math\linear\glmc_look_anyup_rh_no`
- `math\linear\glmc_look_anyup_rh_zo`
- `math\linear\glmc_look_lh_no`
- `math\linear\glmc_look_lh_zo`
- `math\linear\glmc_look_rh_no`
- `math\linear\glmc_look_rh_zo`
- `math\linear\glmc_lookat`
- `math\linear\glmc_lookat_lh_no`
- `math\linear\glmc_lookat_lh_zo`
- `math\linear\glmc_lookat_rh_no`
- `math\linear\glmc_lookat_rh_zo`
- `math\linear\glms_look` — Построить матрицу вида.
- `math\linear\glms_look_anyup` — Построить матрицу вида.
- `math\linear\glms_look_anyup_lh_no` — Построить матрицу вида: левая система координат, пространство отсечения [-1, 1].


<a id="family-ortho"></a>
### Ортографическая проекция

- `math\linear\glm_ortho` — Построить матрицу ортографической проекции.
- `math\linear\glm_ortho_aabb` — Построить матрицу ортографической проекции по ограничивающему параллелепипеду.
- `math\linear\glm_ortho_aabb_lh_no` — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: левая система координат, пространство отсечения [-1, 1].
- `math\linear\glm_ortho_aabb_lh_zo` — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: левая система координат, пространство отсечения [0, 1].
- `math\linear\glm_ortho_aabb_p` — Построить матрицу ортографической проекции по ограничивающему параллелепипеду.
- `math\linear\glm_ortho_aabb_p_lh_no` — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: левая система координат, пространство отсечения [-1, 1].
- `math\linear\glm_ortho_aabb_p_lh_zo` — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: левая система координат, пространство отсечения [0, 1].
- `math\linear\glm_ortho_aabb_p_rh_no` — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: правая система координат, пространство отсечения [-1, 1].
- `math\linear\glm_ortho_aabb_p_rh_zo` — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: правая система координат, глубина пространства отсечения от 0 до 1.
- `math\linear\glm_ortho_aabb_pz` — Построить матрицу ортографической проекции по ограничивающему параллелепипеду.
- `math\linear\glm_ortho_aabb_pz_lh_no` — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: левая система координат, пространство отсечения [-1, 1].
- `math\linear\glm_ortho_aabb_pz_lh_zo` — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: левая система координат, пространство отсечения [0, 1].
- `math\linear\glm_ortho_aabb_pz_rh_no` — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: правая система координат, пространство отсечения [-1, 1].
- `math\linear\glm_ortho_aabb_pz_rh_zo` — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: правая система координат, глубина пространства отсечения от 0 до 1.
- `math\linear\glm_ortho_aabb_rh_no` — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: правая система координат, пространство отсечения [-1, 1].
- `math\linear\glm_ortho_aabb_rh_zo` — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: правая система координат, глубина пространства отсечения от 0 до 1.
- `math\linear\glm_ortho_default` — Построить единичную матрицу ортографической проекции.
- `math\linear\glm_ortho_default_lh_no` — Построить единичную матрицу ортографической проекции: левая система координат, пространство отсечения [-1, 1].
- `math\linear\glm_ortho_default_lh_zo` — Построить единичную матрицу ортографической проекции: левая система координат, пространство отсечения [0, 1].
- `math\linear\glm_ortho_default_rh_no` — Построить единичную матрицу ортографической проекции: правая система координат, пространство отсечения [-1, 1].
- `math\linear\glm_ortho_default_rh_zo` — Построить единичную матрицу ортографической проекции: правая система координат, пространство отсечения [0, 1].
- `math\linear\glm_ortho_default_s` — Построить матрицу ортографической проекции по заданному размеру куба.
- `math\linear\glm_ortho_default_s_lh_no` — Построить матрицу ортографической проекции по заданному размеру куба: левая система координат, пространство отсечения [-1, 1].
- `math\linear\glm_ortho_default_s_lh_zo` — Построить матрицу ортографической проекции по заданному размеру куба: левая система координат, пространство отсечения [0, 1].
- `math\linear\glm_ortho_default_s_rh_no` — Построить матрицу ортографической проекции по заданному размеру куба: правая система координат, пространство отсечения [-1, 1].
- `math\linear\glm_ortho_default_s_rh_zo` — Построить матрицу ортографической проекции по заданному размеру куба: правая система координат, глубина пространства отсечения от 0 до 1.
- `math\linear\glm_ortho_lh_no` — Построить матрицу ортографической проекции: левая система координат, пространство отсечения [-1, 1].
- `math\linear\glm_ortho_lh_zo` — Построить матрицу ортографической проекции: левая система координат, пространство отсечения [0, 1].
- `math\linear\glm_ortho_rh_no` — Построить матрицу ортографической проекции: правая система координат, пространство отсечения [-1, 1].
- `math\linear\glm_ortho_rh_zo` — Построить матрицу ортографической проекции: правая система координат, пространство отсечения [0, 1].
- `math\linear\glmc_ortho`
- `math\linear\glmc_ortho_aabb`
- `math\linear\glmc_ortho_aabb_lh_no`
- `math\linear\glmc_ortho_aabb_lh_zo`
- `math\linear\glmc_ortho_aabb_p`
- `math\linear\glmc_ortho_aabb_p_lh_no`
- `math\linear\glmc_ortho_aabb_p_lh_zo`
- `math\linear\glmc_ortho_aabb_p_rh_no`
- `math\linear\glmc_ortho_aabb_p_rh_zo`
- `math\linear\glmc_ortho_aabb_pz`
- `math\linear\glmc_ortho_aabb_pz_lh_no`
- `math\linear\glmc_ortho_aabb_pz_lh_zo`
- `math\linear\glmc_ortho_aabb_pz_rh_no`
- `math\linear\glmc_ortho_aabb_pz_rh_zo`
- `math\linear\glmc_ortho_aabb_rh_no`
- `math\linear\glmc_ortho_aabb_rh_zo`
- `math\linear\glmc_ortho_default`
- `math\linear\glmc_ortho_default_lh_no`
- `math\linear\glmc_ortho_default_lh_zo`
- `math\linear\glmc_ortho_default_rh_no`
- `math\linear\glmc_ortho_default_rh_zo`
- `math\linear\glmc_ortho_default_s`
- `math\linear\glmc_ortho_default_s_lh_no`
- `math\linear\glmc_ortho_default_s_lh_zo`
- `math\linear\glmc_ortho_default_s_rh_no`
- `math\linear\glmc_ortho_default_s_rh_zo`
- `math\linear\glmc_ortho_lh_no`
- `math\linear\glmc_ortho_lh_zo`
- `math\linear\glmc_ortho_rh_no`
- `math\linear\glmc_ortho_rh_zo`


<a id="family-decompose"></a>
### Параметры готового преобразования

- `math\linear\glm_persp_aspect` — Получить соотношение сторон перспективной проекции.
- `math\linear\glm_persp_aspect_lh_no` — Получить соотношение сторон перспективной проекции: левая система координат, пространство отсечения [-1, 1].
- `math\linear\glm_persp_aspect_lh_zo` — Получить соотношение сторон перспективной проекции: левая система координат, пространство отсечения [0, 1].
- `math\linear\glm_persp_aspect_rh_no` — Получить соотношение сторон перспективной проекции: правая система координат, пространство отсечения [-1, 1].
- `math\linear\glm_persp_aspect_rh_zo` — Получить соотношение сторон перспективной проекции: правая система координат, пространство отсечения [0, 1].
- `math\linear\glm_persp_decomp` — Получить параметры усечённой пирамиды перспективной проекции.
- `math\linear\glm_persp_decomp_far` — Получить дальнюю границу перспективной проекции.
- `math\linear\glm_persp_decomp_far_lh_no` — Получить дальнюю границу перспективной проекции в левой системе координат с диапазоном отсечения `[-1, 1]`.
- `math\linear\glm_persp_decomp_far_lh_zo` — Получить дальнюю границу перспективной проекции в левой системе координат с диапазоном отсечения `[0, 1]`.
- `math\linear\glm_persp_decomp_far_rh_no` — Получить дальнюю границу перспективной проекции в правой системе координат с диапазоном отсечения `[-1, 1]`.
- `math\linear\glm_persp_decomp_far_rh_zo` — Получить дальнюю границу перспективной проекции в правой системе координат с диапазоном отсечения `[0, 1]`.
- `math\linear\glm_persp_decomp_lh_no` — Получить параметры усечённой пирамиды перспективной проекции в левой системе координат с диапазоном отсечения `[-1, 1]`.
- `math\linear\glm_persp_decomp_lh_zo` — Получить параметры усечённой пирамиды перспективной проекции в левой системе координат с диапазоном отсечения `[0, 1]`.
- `math\linear\glm_persp_decomp_near` — Извлечь ближнюю границу перспективной проекции.
- `math\linear\glm_persp_decomp_near_lh_no` — Извлечь ближнюю границу перспективной проекции: левая система координат, пространство отсечения [-1, 1].
- `math\linear\glm_persp_decomp_near_lh_zo` — Извлечь ближнюю границу перспективной проекции с угловыми значениями: левая система координат, пространство отсечения [0, 1].
- `math\linear\glm_persp_decomp_near_rh_no` — Извлечь ближнюю границу перспективной проекции: правая система координат, пространство отсечения [-1, 1].
- `math\linear\glm_persp_decomp_near_rh_zo` — Извлечь ближнюю границу перспективной проекции с угловыми значениями: правая система координат, пространство отсечения [0, 1].
- `math\linear\glm_persp_decomp_rh_no` — Получить параметры усечённой пирамиды перспективной проекции в правой системе координат с диапазоном отсечения `[-1, 1]`.
- `math\linear\glm_persp_decomp_rh_zo` — Получить параметры усечённой пирамиды перспективной проекции в правой системе координат с диапазоном отсечения `[0, 1]`.
- `math\linear\glm_persp_decomp_x` — Извлечь левую и правую границы перспективной проекции по оси x.
- `math\linear\glm_persp_decomp_x_lh_no` — Получить левую и правую границы перспективной проекции вдоль оси X в левой системе координат с диапазоном отсечения `[-1, 1]`.
- `math\linear\glm_persp_decomp_x_lh_zo` — Получить левую и правую границы перспективной проекции вдоль оси X в режиме ZO.
- `math\linear\glm_persp_decomp_x_rh_no` — Извлечь левую и правую границы перспективной проекции по оси x: правая система координат, пространство отсечения [-1, 1].
- `math\linear\glm_persp_decomp_x_rh_zo` — Получить левую и правую границы перспективной проекции вдоль оси X в режиме ZO.
- `math\linear\glm_persp_decomp_y` — Извлечь верхнюю и нижнюю границы перспективной проекции по оси y.
- `math\linear\glm_persp_decomp_y_lh_no` — Извлечь верхнюю и нижнюю границы перспективной проекции по оси y: левая система координат, пространство отсечения [-1, 1].
- `math\linear\glm_persp_decomp_y_lh_zo` — Извлечь верхнюю и нижнюю границы перспективной проекции по оси y с угловыми значениями: левая система координат, пространство отсечения [0, 1].
- `math\linear\glm_persp_decomp_y_rh_no` — Извлечь верхнюю и нижнюю границы перспективной проекции по оси y: правая система координат, пространство отсечения [-1, 1].
- `math\linear\glm_persp_decomp_y_rh_zo` — Извлечь верхнюю и нижнюю границы перспективной проекции по оси y с угловыми значениями: правая система координат, пространство отсечения [0, 1].
- `math\linear\glm_persp_decomp_z` — Извлечь ближнюю и дальнюю границы перспективной проекции по оси z.
- `math\linear\glm_persp_decomp_z_lh_no` — Извлечь ближнюю и дальнюю границы перспективной проекции по оси z: левая система координат, пространство отсечения [-1, 1].
- `math\linear\glm_persp_decomp_z_lh_zo` — Извлечь ближнюю и дальнюю границы перспективной проекции по оси z с угловыми значениями: левая система координат, пространство отсечения [0, 1].
- `math\linear\glm_persp_decomp_z_rh_no` — Извлечь ближнюю и дальнюю границы перспективной проекции по оси z: правая система координат, пространство отсечения [-1, 1].
- `math\linear\glm_persp_decomp_z_rh_zo` — Извлечь ближнюю и дальнюю границы перспективной проекции по оси z с угловыми значениями: правая система координат, пространство отсечения [0, 1].
- `math\linear\glm_persp_decompv` — Получить сразу все параметры усечённой пирамиды перспективной проекции.
- `math\linear\glm_persp_decompv_lh_no` — Получить сразу все параметры усечённой пирамиды перспективной проекции в левой системе координат с диапазоном отсечения `[-1, 1]`.
- `math\linear\glm_persp_decompv_lh_zo` — Получить сразу все параметры усечённой пирамиды перспективной проекции в левой системе координат с диапазоном отсечения `[0, 1]`.
- `math\linear\glm_persp_decompv_rh_no` — Получить сразу все параметры усечённой пирамиды перспективной проекции в правой системе координат с диапазоном отсечения `[-1, 1]`.
- `math\linear\glm_persp_decompv_rh_zo` — Получить сразу все параметры усечённой пирамиды перспективной проекции в правой системе координат с диапазоном отсечения `[0, 1]`.
- `math\linear\glm_persp_fovy` — Получить угол обзора по оси Y в радианах.
- `math\linear\glm_persp_fovy_lh_no` — Получить угол обзора по оси Y в радианах: левая система координат, пространство отсечения [-1, 1].
- `math\linear\glm_persp_fovy_lh_zo` — Получить угол обзора по оси Y в радианах: левая система координат, пространство отсечения [0, 1].
- `math\linear\glm_persp_fovy_rh_no` — Получить угол обзора по оси Y в радианах: правая система координат, пространство отсечения [-1, 1].
- `math\linear\glm_persp_fovy_rh_zo` — Получить угол обзора по оси Y в радианах: правая система координат, пространство отсечения [0, 1].
- `math\linear\glm_persp_sizes` — Получить размеры ближней и дальней плоскостей перспективной проекции.
- `math\linear\glm_persp_sizes_lh_no` — Получить размеры ближней и дальней плоскостей перспективной проекции: левая система координат, пространство отсечения [-1, 1].
- `math\linear\glm_persp_sizes_lh_zo` — Получить размеры ближней и дальней плоскостей перспективной проекции: левая система координат, пространство отсечения [0, 1].
- `math\linear\glm_persp_sizes_rh_no` — Получить размеры ближней и дальней плоскостей перспективной проекции: правая система координат, пространство отсечения [-1, 1].
- `math\linear\glm_persp_sizes_rh_zo` — Получить размеры ближней и дальней плоскостей перспективной проекции: правая система координат, пространство отсечения [0, 1].
- `math\linear\glmc_persp_aspect`
- `math\linear\glmc_persp_aspect_lh_no`
- `math\linear\glmc_persp_aspect_lh_zo`
- `math\linear\glmc_persp_aspect_rh_no`
- `math\linear\glmc_persp_aspect_rh_zo`
- `math\linear\glmc_persp_decomp`
- `math\linear\glmc_persp_decomp_far`
- `math\linear\glmc_persp_decomp_far_lh_no`
- `math\linear\glmc_persp_decomp_far_lh_zo`
- `math\linear\glmc_persp_decomp_far_rh_no`
- `math\linear\glmc_persp_decomp_far_rh_zo`
- `math\linear\glmc_persp_decomp_lh_no`
- `math\linear\glmc_persp_decomp_lh_zo`
- `math\linear\glmc_persp_decomp_near`
- `math\linear\glmc_persp_decomp_near_lh_no`
- `math\linear\glmc_persp_decomp_near_lh_zo`
- `math\linear\glmc_persp_decomp_near_rh_no`
- `math\linear\glmc_persp_decomp_near_rh_zo`
- `math\linear\glmc_persp_decomp_rh_no`
- `math\linear\glmc_persp_decomp_rh_zo`
- `math\linear\glmc_persp_decomp_x`
- `math\linear\glmc_persp_decomp_x_lh_no`
- `math\linear\glmc_persp_decomp_x_lh_zo`
- `math\linear\glmc_persp_decomp_x_rh_no`
- `math\linear\glmc_persp_decomp_x_rh_zo`
- `math\linear\glmc_persp_decomp_y`
- `math\linear\glmc_persp_decomp_y_lh_no`
- `math\linear\glmc_persp_decomp_y_lh_zo`
- `math\linear\glmc_persp_decomp_y_rh_no`
- `math\linear\glmc_persp_decomp_y_rh_zo`
- `math\linear\glmc_persp_decomp_z`
- `math\linear\glmc_persp_decomp_z_lh_no`
- `math\linear\glmc_persp_decomp_z_lh_zo`
- `math\linear\glmc_persp_decomp_z_rh_no`
- `math\linear\glmc_persp_decomp_z_rh_zo`
- `math\linear\glmc_persp_decompv`
- `math\linear\glmc_persp_decompv_lh_no`
- `math\linear\glmc_persp_decompv_lh_zo`
- `math\linear\glmc_persp_decompv_rh_no`
- `math\linear\glmc_persp_decompv_rh_zo`
- `math\linear\glmc_persp_fovy`
- `math\linear\glmc_persp_fovy_lh_no`
- `math\linear\glmc_persp_fovy_lh_zo`
- `math\linear\glmc_persp_fovy_rh_no`
- `math\linear\glmc_persp_fovy_rh_zo`
- `math\linear\glmc_persp_sizes`
- `math\linear\glmc_persp_sizes_lh_no`
- `math\linear\glmc_persp_sizes_lh_zo`
- `math\linear\glmc_persp_sizes_rh_no`
- `math\linear\glmc_persp_sizes_rh_zo`


<a id="family-project"></a>
### Переход между координатами

- `math\linear\glm_project` — Преобразовать координаты объекта в оконные координаты.
- `math\linear\glm_project_no` — Преобразовать координаты объекта в оконные координаты.
- `math\linear\glm_project_z` — Преобразовать координату z объекта в оконные координаты.
- `math\linear\glm_project_z_no` — Преобразовать координату z объекта в оконные координаты.
- `math\linear\glm_project_z_zo` — Преобразовать координату z объекта в оконные координаты.
- `math\linear\glm_project_zo` — Преобразовать координаты объекта в оконные координаты.
- `math\linear\glm_unproject` — Преобразовать заданные координаты области просмотра в указанное пространство. Матрица должна содержать матрицу проекции.
- `math\linear\glm_unprojecti` — Преобразовать заданные координаты области просмотра в указанное пространство. Матрица должна содержать матрицу проекции.
- `math\linear\glm_unprojecti_no` — Преобразовать заданные координаты области просмотра в указанное пространство. Матрица должна содержать матрицу проекции.
- `math\linear\glm_unprojecti_zo` — Преобразовать заданные координаты области просмотра в указанное пространство. Матрица должна содержать матрицу проекции.
- `math\linear\glmc_project`
- `math\linear\glmc_project_no`
- `math\linear\glmc_project_z`
- `math\linear\glmc_project_z_no`
- `math\linear\glmc_project_z_zo`
- `math\linear\glmc_project_zo`
- `math\linear\glmc_unproject`
- `math\linear\glmc_unprojecti`
- `math\linear\glmc_unprojecti_no`
- `math\linear\glmc_unprojecti_zo`


[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
