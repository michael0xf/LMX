# Камеры и проекции — 1

Камеры и проекции — библиотека cglm.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

| Аргументы | Назначение и использование |
| --- | --- |
| `left`, `right`, `bottom`, `top`, `nearZ`, `farZ` | Границы объёма проекции и расстояния до ближней/дальней плоскости. |
| `fovy`, `aspect` | Вертикальный угол обзора в радианах и отношение ширины к высоте. |
| `box` | `box` содержит минимальный и максимальный углы AABB; `padding` расширяет границы. `size` задаёт размер объёма в формах `_default_s`. |
| `proj`, `deltaFar` | Готовая матрица проекции и изменение расстояния до дальней плоскости в `persp_move_far`. |
| `invMat`, `corners`, `planes`, `splitDist`, `farDist` | Обратная матрица для построения восьми углов frustum; `planes` хранит шесть плоскостей. Расстояния задают сечение frustum. |
| `dest` | Матрица или массив результата; `glms_*` возвращает соответствующую структуру значением. |

- [`math\linear\glm_aabb_frustum`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21264) — Проверить пересечение AABB с плоскостями усечённой пирамиды видимости.
- [`math\linear\glm_frustum`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22305) — Построить матрицу перспективной проекции.
- [`math\linear\glm_frustum_box`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22323) — Найти ограничивающий параллелепипед объёма видимости относительно заданной матрицы, например матрицы вида.
- [`math\linear\glm_frustum_center`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22337) — Найти центр объёма видимости.
- [`math\linear\glm_frustum_corners`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22350) — Извлечь углы объёма видимости по координатам пространства отсечения.
- [`math\linear\glm_frustum_corners_at`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22363) — Найти углы плоскости между ближней и дальней плоскостями, параллельной им.
- [`math\linear\glm_frustum_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22378) — Построить матрицу перспективной проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glm_frustum_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22396) — Построить матрицу перспективной проекции: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glm_frustum_planes`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22414) — Извлечь плоскости объёма видимости.
- [`math\linear\glm_frustum_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22427) — Построить матрицу перспективной проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glm_frustum_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22445) — Построить матрицу перспективной проекции: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glm_persp_move_far`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27077) — Увеличить дальнюю границу матрицы перспективной проекции.
- [`math\linear\glm_persp_move_far_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27090) — Увеличить дальнюю границу матрицы перспективной проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glm_persp_move_far_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27103) — Увеличить дальнюю границу матрицы перспективной проекции: левая система координат, глубина пространства отсечения от 0 до 1.
- [`math\linear\glm_persp_move_far_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27116) — Увеличить дальнюю границу матрицы перспективной проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glm_persp_move_far_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27129) — Увеличить дальнюю границу матрицы перспективной проекции: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glm_perspective`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27212) — Построить матрицу перспективной проекции.
- [`math\linear\glm_perspective_default`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27228) — Построить матрицу перспективной проекции с ближней и дальней границами и углом по умолчанию.
- [`math\linear\glm_perspective_default_infinite`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27241) — Построить матрицу перспективной проекции с бесконечной дальней границей и ближней границей и углом по умолчанию.
- [`math\linear\glm_perspective_default_infinite_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27254) — Построить матрицу перспективной проекции с бесконечной дальней границей и ближней границей и углом по умолчанию: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glm_perspective_default_infinite_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27267) — Построить матрицу перспективной проекции с бесконечной дальней границей и ближней границей и углом по умолчанию: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glm_perspective_default_infinite_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27280) — Построить матрицу перспективной проекции с бесконечной дальней границей и ближней границей и углом по умолчанию: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glm_perspective_default_infinite_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27293) — Построить матрицу перспективной проекции с бесконечной дальней границей и ближней границей и углом по умолчанию: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glm_perspective_default_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27306) — Построить матрицу перспективной проекции с ближней и дальней границами и углом по умолчанию: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glm_perspective_default_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27319) — Построить матрицу перспективной проекции с ближней и дальней границами и углом по умолчанию: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glm_perspective_default_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27332) — Построить матрицу перспективной проекции с ближней и дальней границами и углом по умолчанию: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glm_perspective_default_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27345) — Построить матрицу перспективной проекции с ближней и дальней границами и углом по умолчанию: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glm_perspective_infinite`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27358) — Построить матрицу перспективной проекции с бесконечной дальней границей.
- [`math\linear\glm_perspective_infinite_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27373) — Построить матрицу перспективной проекции с бесконечной дальней границей: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glm_perspective_infinite_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27388) — Построить матрицу перспективной проекции с бесконечной дальней границей: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glm_perspective_infinite_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27403) — Построить матрицу перспективной проекции с бесконечной дальней границей: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glm_perspective_infinite_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27418) — Построить матрицу перспективной проекции с бесконечной дальней границей: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glm_perspective_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27433) — Построить матрицу перспективной проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glm_perspective_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27449) — Построить матрицу перспективной проекции: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glm_perspective_resize`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27465) — Изменить матрицу перспективной проекции по соотношению сторон `width / height`, например при изменении размера окна или области просмотра.
- [`math\linear\glm_perspective_resize_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27478) — Изменить матрицу перспективной проекции по `width / height`: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glm_perspective_resize_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27491) — Изменить матрицу перспективной проекции по соотношению сторон `width / height`, например при изменении размера окна или области просмотра.
- [`math\linear\glm_perspective_resize_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27504) — Изменить матрицу перспективной проекции по `width / height`: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glm_perspective_resize_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27517) — Изменить матрицу перспективной проекции по `width / height`: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glm_perspective_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27530) — Построить матрицу перспективной проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glm_perspective_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27546) — Построить матрицу перспективной проекции: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glmc_aabb_frustum`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32609)
- [`math\linear\glmc_frustum`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32962)
- [`math\linear\glmc_frustum_box`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32980)
- [`math\linear\glmc_frustum_center`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32994)
- [`math\linear\glmc_frustum_corners`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33007)
- [`math\linear\glmc_frustum_corners_at`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33020)
- [`math\linear\glmc_frustum_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33035)
- [`math\linear\glmc_frustum_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33053)
- [`math\linear\glmc_frustum_planes`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33071)
- [`math\linear\glmc_frustum_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33084)
- [`math\linear\glmc_frustum_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33102)
- [`math\linear\glmc_persp_move_far`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37398)
- [`math\linear\glmc_persp_move_far_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37411)
- [`math\linear\glmc_persp_move_far_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37424)
- [`math\linear\glmc_persp_move_far_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37437)
- [`math\linear\glmc_persp_move_far_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37450)
- [`math\linear\glmc_perspective`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37533)
- [`math\linear\glmc_perspective_default`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37549)
- [`math\linear\glmc_perspective_default_infinite`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37562)
- [`math\linear\glmc_perspective_infinite`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37575)
- [`math\linear\glmc_perspective_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37590)
- [`math\linear\glmc_perspective_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37606)
- [`math\linear\glmc_perspective_resize`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37622)
- [`math\linear\glmc_perspective_resize_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37635)
- [`math\linear\glmc_perspective_resize_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37648)
- [`math\linear\glmc_perspective_resize_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37661)
- [`math\linear\glmc_perspective_resize_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37674)
- [`math\linear\glmc_perspective_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37687)
- [`math\linear\glmc_perspective_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37703)
- [`math\linear\glms_aabb_frustum`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42242)
- [`math\linear\glms_frustum`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42751) — Построить матрицу перспективной проекции.
- [`math\linear\glms_frustum_box`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42768) — Найти ограничивающий параллелепипед объёма видимости относительно заданной матрицы, например матрицы вида.
- [`math\linear\glms_frustum_center`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42782) — Найти центр объёма видимости.
- [`math\linear\glms_frustum_corners`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42794) — Извлечь углы объёма видимости по координатам пространства отсечения.
- [`math\linear\glms_frustum_corners_at`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42807) — Найти углы плоскости между ближней и дальней плоскостями, параллельной им.
- [`math\linear\glms_frustum_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42822) — Построить матрицу перспективной проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_frustum_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42839) — Построить матрицу перспективной проекции: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_frustum_planes`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42856) — Извлечь плоскости объёма видимости.
- [`math\linear\glms_frustum_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42869) — Построить матрицу перспективной проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_frustum_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42886) — Построить матрицу перспективной проекции: правая система координат, пространство отсечения [0, 1].


<a id="family-view"></a>
### Положение камеры и матрица вида

| Аргументы | Назначение и использование |
| --- | --- |
| `eye`, `center` | Положение камеры и точка, на которую она смотрит: два вектора из трёх координат. |
| `dir`, `up` | Направление взгляда вместо целевой точки и направление вверх. |
| `dest` | Матрица вида 4 × 4; `glms_*` возвращает её значением. |

- [`math\linear\glm_look`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24127) — Построить матрицу вида.
- [`math\linear\glm_look_anyup`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24142) — Построить матрицу вида.
- [`math\linear\glm_look_anyup_lh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24156) — Построить матрицу вида в левой системе координат.
- [`math\linear\glm_look_anyup_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24170) — Построить матрицу вида в левой системе координат.
- [`math\linear\glm_look_anyup_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24184) — Построить матрицу вида в левой системе координат.
- [`math\linear\glm_look_anyup_rh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24198) — Построить матрицу вида в правой системе координат.
- [`math\linear\glm_look_anyup_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24212) — Построить матрицу вида в правой системе координат.
- [`math\linear\glm_look_anyup_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24226) — Построить матрицу вида в правой системе координат.
- [`math\linear\glm_look_lh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24240) — Построить матрицу вида в левой системе координат.
- [`math\linear\glm_look_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24255) — Построить матрицу вида в левой системе координат.
- [`math\linear\glm_look_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24270) — Построить матрицу вида в левой системе координат.
- [`math\linear\glm_look_rh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24285) — Построить матрицу вида в правой системе координат.
- [`math\linear\glm_look_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24300) — Построить матрицу вида в правой системе координат.
- [`math\linear\glm_look_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24315) — Построить матрицу вида в правой системе координат.
- [`math\linear\glm_lookat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24330) — Построить матрицу вида.
- [`math\linear\glm_lookat_lh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24345) — Построить матрицу вида в левой системе координат.
- [`math\linear\glm_lookat_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24360) — Построить матрицу вида в левой системе координат.
- [`math\linear\glm_lookat_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24375) — Построить матрицу вида в левой системе координат.
- [`math\linear\glm_lookat_rh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24390) — Построить матрицу вида в правой системе координат.
- [`math\linear\glm_lookat_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24405) — Построить матрицу вида в правой системе координат.
- [`math\linear\glm_lookat_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24420) — Построить матрицу вида в правой системе координат.
- [`math\linear\glmc_look`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34675)
- [`math\linear\glmc_look_anyup`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34690)
- [`math\linear\glmc_look_anyup_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34704)
- [`math\linear\glmc_look_anyup_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34718)
- [`math\linear\glmc_look_anyup_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34732)
- [`math\linear\glmc_look_anyup_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34746)
- [`math\linear\glmc_look_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34760)
- [`math\linear\glmc_look_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34775)
- [`math\linear\glmc_look_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34790)
- [`math\linear\glmc_look_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34805)
- [`math\linear\glmc_lookat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34820)
- [`math\linear\glmc_lookat_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34835)
- [`math\linear\glmc_lookat_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34850)
- [`math\linear\glmc_lookat_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34865)
- [`math\linear\glmc_lookat_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34880)
- [`math\linear\glms_look`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44534) — Построить матрицу вида.
- [`math\linear\glms_look_anyup`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44548) — Построить матрицу вида.
- [`math\linear\glms_look_anyup_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44561) — Построить матрицу вида: левая система координат, пространство отсечения [-1, 1].


<a id="family-ortho"></a>
### Ортографическая проекция

| Аргументы | Назначение и использование |
| --- | --- |
| `left`, `right`, `bottom`, `top`, `nearZ`, `farZ` | Границы объёма проекции и расстояния до ближней/дальней плоскости. |
| `aspect` | Вертикальный угол обзора в радианах и отношение ширины к высоте. |
| `box`, `padding`, `size` | `box` содержит минимальный и максимальный углы AABB; `padding` расширяет границы. `size` задаёт размер объёма в формах `_default_s`. |
| `dest` | Матрица или массив результата; `glms_*` возвращает соответствующую структуру значением. |

- [`math\linear\glm_ortho`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25968) — Построить матрицу ортографической проекции.
- [`math\linear\glm_ortho_aabb`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25986) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду.
- [`math\linear\glm_ortho_aabb_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25999) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glm_ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26012) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glm_ortho_aabb_p`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26025) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду.
- [`math\linear\glm_ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26039) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glm_ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26053) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glm_ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26067) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glm_ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26081) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: правая система координат, глубина пространства отсечения от 0 до 1.
- [`math\linear\glm_ortho_aabb_pz`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26095) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду.
- [`math\linear\glm_ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26109) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glm_ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26123) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glm_ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26137) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glm_ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26151) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: правая система координат, глубина пространства отсечения от 0 до 1.
- [`math\linear\glm_ortho_aabb_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26165) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glm_ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26178) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: правая система координат, глубина пространства отсечения от 0 до 1.
- [`math\linear\glm_ortho_default`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26191) — Построить единичную матрицу ортографической проекции.
- [`math\linear\glm_ortho_default_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26204) — Построить единичную матрицу ортографической проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glm_ortho_default_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26217) — Построить единичную матрицу ортографической проекции: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glm_ortho_default_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26230) — Построить единичную матрицу ортографической проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glm_ortho_default_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26243) — Построить единичную матрицу ортографической проекции: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glm_ortho_default_s`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26256) — Построить матрицу ортографической проекции по заданному размеру куба.
- [`math\linear\glm_ortho_default_s_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26270) — Построить матрицу ортографической проекции по заданному размеру куба: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glm_ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26284) — Построить матрицу ортографической проекции по заданному размеру куба: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glm_ortho_default_s_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26298) — Построить матрицу ортографической проекции по заданному размеру куба: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glm_ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26312) — Построить матрицу ортографической проекции по заданному размеру куба: правая система координат, глубина пространства отсечения от 0 до 1.
- [`math\linear\glm_ortho_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26326) — Построить матрицу ортографической проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glm_ortho_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26344) — Построить матрицу ортографической проекции: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glm_ortho_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26362) — Построить матрицу ортографической проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glm_ortho_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26380) — Построить матрицу ортографической проекции: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glmc_ortho`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36317)
- [`math\linear\glmc_ortho_aabb`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36335)
- [`math\linear\glmc_ortho_aabb_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36348)
- [`math\linear\glmc_ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36361)
- [`math\linear\glmc_ortho_aabb_p`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36374)
- [`math\linear\glmc_ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36388)
- [`math\linear\glmc_ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36402)
- [`math\linear\glmc_ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36416)
- [`math\linear\glmc_ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36430)
- [`math\linear\glmc_ortho_aabb_pz`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36444)
- [`math\linear\glmc_ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36458)
- [`math\linear\glmc_ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36472)
- [`math\linear\glmc_ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36486)
- [`math\linear\glmc_ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36500)
- [`math\linear\glmc_ortho_aabb_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36514)
- [`math\linear\glmc_ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36527)
- [`math\linear\glmc_ortho_default`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36540)
- [`math\linear\glmc_ortho_default_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36553)
- [`math\linear\glmc_ortho_default_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36566)
- [`math\linear\glmc_ortho_default_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36579)
- [`math\linear\glmc_ortho_default_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36592)
- [`math\linear\glmc_ortho_default_s`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36605)
- [`math\linear\glmc_ortho_default_s_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36619)
- [`math\linear\glmc_ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36633)
- [`math\linear\glmc_ortho_default_s_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36647)
- [`math\linear\glmc_ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36661)
- [`math\linear\glmc_ortho_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36675)
- [`math\linear\glmc_ortho_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36693)
- [`math\linear\glmc_ortho_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36711)
- [`math\linear\glmc_ortho_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36729)


<a id="family-decompose"></a>
### Параметры готового преобразования

| Аргументы | Назначение и использование |
| --- | --- |
| `proj` | Готовая матрица проекции 4 × 4, из которой извлекают параметры. |
| `nearZ`, `farZ`, `top`, `bottom`, `left`, `right`, `dest` | Выходные места для расстояний до плоскостей или массива параметров разложения. |
| `fovy` | Вертикальный угол обзора в радианах при вычислении размеров плоскостей. |

- [`math\linear\glm_persp_aspect`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26462) — Получить соотношение сторон перспективной проекции.
- [`math\linear\glm_persp_aspect_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26474) — Получить соотношение сторон перспективной проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glm_persp_aspect_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26486) — Получить соотношение сторон перспективной проекции: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glm_persp_aspect_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26498) — Получить соотношение сторон перспективной проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glm_persp_aspect_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26510) — Получить соотношение сторон перспективной проекции: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glm_persp_decomp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26522) — Получить параметры усечённой пирамиды перспективной проекции.
- [`math\linear\glm_persp_decomp_far`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26540) — Получить дальнюю границу перспективной проекции.
- [`math\linear\glm_persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26553) — Получить дальнюю границу перспективной проекции в левой системе координат с диапазоном отсечения `[-1, 1]`.
- [`math\linear\glm_persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26566) — Получить дальнюю границу перспективной проекции в левой системе координат с диапазоном отсечения `[0, 1]`.
- [`math\linear\glm_persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26579) — Получить дальнюю границу перспективной проекции в правой системе координат с диапазоном отсечения `[-1, 1]`.
- [`math\linear\glm_persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26592) — Получить дальнюю границу перспективной проекции в правой системе координат с диапазоном отсечения `[0, 1]`.
- [`math\linear\glm_persp_decomp_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26605) — Получить параметры усечённой пирамиды перспективной проекции в левой системе координат с диапазоном отсечения `[-1, 1]`.
- [`math\linear\glm_persp_decomp_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26623) — Получить параметры усечённой пирамиды перспективной проекции в левой системе координат с диапазоном отсечения `[0, 1]`.
- [`math\linear\glm_persp_decomp_near`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26641) — Извлечь ближнюю границу перспективной проекции.
- [`math\linear\glm_persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26654) — Извлечь ближнюю границу перспективной проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glm_persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26667) — Извлечь ближнюю границу перспективной проекции с угловыми значениями: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glm_persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26680) — Извлечь ближнюю границу перспективной проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glm_persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26693) — Извлечь ближнюю границу перспективной проекции с угловыми значениями: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glm_persp_decomp_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26706) — Получить параметры усечённой пирамиды перспективной проекции в правой системе координат с диапазоном отсечения `[-1, 1]`.
- [`math\linear\glm_persp_decomp_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26724) — Получить параметры усечённой пирамиды перспективной проекции в правой системе координат с диапазоном отсечения `[0, 1]`.
- [`math\linear\glm_persp_decomp_x`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26742) — Извлечь левую и правую границы перспективной проекции по оси x.
- [`math\linear\glm_persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26756) — Получить левую и правую границы перспективной проекции вдоль оси X в левой системе координат с диапазоном отсечения `[-1, 1]`.
- [`math\linear\glm_persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26770) — Получить левую и правую границы перспективной проекции вдоль оси X в режиме ZO.
- [`math\linear\glm_persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26784) — Извлечь левую и правую границы перспективной проекции по оси x: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glm_persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26798) — Получить левую и правую границы перспективной проекции вдоль оси X в режиме ZO.
- [`math\linear\glm_persp_decomp_y`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26812) — Извлечь верхнюю и нижнюю границы перспективной проекции по оси y.
- [`math\linear\glm_persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26826) — Извлечь верхнюю и нижнюю границы перспективной проекции по оси y: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glm_persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26840) — Извлечь верхнюю и нижнюю границы перспективной проекции по оси y с угловыми значениями: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glm_persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26854) — Извлечь верхнюю и нижнюю границы перспективной проекции по оси y: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glm_persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26868) — Извлечь верхнюю и нижнюю границы перспективной проекции по оси y с угловыми значениями: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glm_persp_decomp_z`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26882) — Извлечь ближнюю и дальнюю границы перспективной проекции по оси z.
- [`math\linear\glm_persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26896) — Извлечь ближнюю и дальнюю границы перспективной проекции по оси z: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glm_persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26910) — Извлечь ближнюю и дальнюю границы перспективной проекции по оси z с угловыми значениями: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glm_persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26924) — Извлечь ближнюю и дальнюю границы перспективной проекции по оси z: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glm_persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26938) — Извлечь ближнюю и дальнюю границы перспективной проекции по оси z с угловыми значениями: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glm_persp_decompv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26952) — Получить сразу все параметры усечённой пирамиды перспективной проекции.
- [`math\linear\glm_persp_decompv_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26965) — Получить сразу все параметры усечённой пирамиды перспективной проекции в левой системе координат с диапазоном отсечения `[-1, 1]`.
- [`math\linear\glm_persp_decompv_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26978) — Получить сразу все параметры усечённой пирамиды перспективной проекции в левой системе координат с диапазоном отсечения `[0, 1]`.
- [`math\linear\glm_persp_decompv_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26991) — Получить сразу все параметры усечённой пирамиды перспективной проекции в правой системе координат с диапазоном отсечения `[-1, 1]`.
- [`math\linear\glm_persp_decompv_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27004) — Получить сразу все параметры усечённой пирамиды перспективной проекции в правой системе координат с диапазоном отсечения `[0, 1]`.
- [`math\linear\glm_persp_fovy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27017) — Получить угол обзора по оси Y в радианах.
- [`math\linear\glm_persp_fovy_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27029) — Получить угол обзора по оси Y в радианах: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glm_persp_fovy_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27041) — Получить угол обзора по оси Y в радианах: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glm_persp_fovy_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27053) — Получить угол обзора по оси Y в радианах: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glm_persp_fovy_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27065) — Получить угол обзора по оси Y в радианах: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glm_persp_sizes`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27142) — Получить размеры ближней и дальней плоскостей перспективной проекции.
- [`math\linear\glm_persp_sizes_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27156) — Получить размеры ближней и дальней плоскостей перспективной проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glm_persp_sizes_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27170) — Получить размеры ближней и дальней плоскостей перспективной проекции: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glm_persp_sizes_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27184) — Получить размеры ближней и дальней плоскостей перспективной проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glm_persp_sizes_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27198) — Получить размеры ближней и дальней плоскостей перспективной проекции: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glmc_persp_aspect`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36783)
- [`math\linear\glmc_persp_aspect_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36795)
- [`math\linear\glmc_persp_aspect_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36807)
- [`math\linear\glmc_persp_aspect_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36819)
- [`math\linear\glmc_persp_aspect_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36831)
- [`math\linear\glmc_persp_decomp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36843)
- [`math\linear\glmc_persp_decomp_far`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36861)
- [`math\linear\glmc_persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36874)
- [`math\linear\glmc_persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36887)
- [`math\linear\glmc_persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36900)
- [`math\linear\glmc_persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36913)
- [`math\linear\glmc_persp_decomp_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36926)
- [`math\linear\glmc_persp_decomp_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36944)
- [`math\linear\glmc_persp_decomp_near`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36962)
- [`math\linear\glmc_persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36975)
- [`math\linear\glmc_persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36988)
- [`math\linear\glmc_persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37001)
- [`math\linear\glmc_persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37014)
- [`math\linear\glmc_persp_decomp_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37027)
- [`math\linear\glmc_persp_decomp_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37045)
- [`math\linear\glmc_persp_decomp_x`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37063)
- [`math\linear\glmc_persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37077)
- [`math\linear\glmc_persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37091)
- [`math\linear\glmc_persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37105)
- [`math\linear\glmc_persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37119)
- [`math\linear\glmc_persp_decomp_y`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37133)
- [`math\linear\glmc_persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37147)
- [`math\linear\glmc_persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37161)
- [`math\linear\glmc_persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37175)
- [`math\linear\glmc_persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37189)
- [`math\linear\glmc_persp_decomp_z`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37203)
- [`math\linear\glmc_persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37217)
- [`math\linear\glmc_persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37231)
- [`math\linear\glmc_persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37245)
- [`math\linear\glmc_persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37259)
- [`math\linear\glmc_persp_decompv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37273)
- [`math\linear\glmc_persp_decompv_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37286)
- [`math\linear\glmc_persp_decompv_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37299)
- [`math\linear\glmc_persp_decompv_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37312)
- [`math\linear\glmc_persp_decompv_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37325)
- [`math\linear\glmc_persp_fovy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37338)
- [`math\linear\glmc_persp_fovy_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37350)
- [`math\linear\glmc_persp_fovy_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37362)
- [`math\linear\glmc_persp_fovy_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37374)
- [`math\linear\glmc_persp_fovy_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37386)
- [`math\linear\glmc_persp_sizes`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37463)
- [`math\linear\glmc_persp_sizes_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37477)
- [`math\linear\glmc_persp_sizes_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37491)
- [`math\linear\glmc_persp_sizes_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37505)
- [`math\linear\glmc_persp_sizes_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37519)


<a id="family-project"></a>
### Переход между координатами

| Аргументы | Назначение и использование |
| --- | --- |
| `pos`, `v` | Точка из трёх координат: объектные координаты для `project`, оконные — для `unproject`. |
| `m`, `invMat` | Матрица преобразования 4 × 4; `invMat` передаётся уже обращённой. |
| `vp` | Viewport `[x, y, width, height]`. |
| `dest` | Преобразованные координаты; `glms_*` возвращает их значением. |

- [`math\linear\glm_project`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27601) — Преобразовать координаты объекта в оконные координаты.
- [`math\linear\glm_project_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27616) — Преобразовать координаты объекта в оконные координаты.
- [`math\linear\glm_project_z`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27631) — Преобразовать координату z объекта в оконные координаты.
- [`math\linear\glm_project_z_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27644) — Преобразовать координату z объекта в оконные координаты.
- [`math\linear\glm_project_z_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27657) — Преобразовать координату z объекта в оконные координаты.
- [`math\linear\glm_project_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27670) — Преобразовать координаты объекта в оконные координаты.
- [`math\linear\glm_unproject`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29105) — Преобразовать заданные координаты области просмотра в указанное пространство. Матрица должна содержать матрицу проекции.
- [`math\linear\glm_unprojecti`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29120) — Преобразовать заданные координаты области просмотра в указанное пространство. Матрица должна содержать матрицу проекции.
- [`math\linear\glm_unprojecti_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29135) — Преобразовать заданные координаты области просмотра в указанное пространство. Матрица должна содержать матрицу проекции.
- [`math\linear\glm_unprojecti_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29150) — Преобразовать заданные координаты области просмотра в указанное пространство. Матрица должна содержать матрицу проекции.
- [`math\linear\glmc_project`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37746)
- [`math\linear\glmc_project_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37761)
- [`math\linear\glmc_project_z`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37776)
- [`math\linear\glmc_project_z_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37789)
- [`math\linear\glmc_project_z_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37802)
- [`math\linear\glmc_project_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37815)
- [`math\linear\glmc_unproject`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39056)
- [`math\linear\glmc_unprojecti`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39071)
- [`math\linear\glmc_unprojecti_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39086)
- [`math\linear\glmc_unprojecti_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39101)


[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
