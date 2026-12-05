# Камеры и проекции — 1

Камеры и проекции — библиотека cglm.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\linear`.

Матрица вида задаёт положение камеры, матрица проекции — преобразование её пространства в clip space. Суффиксы `lh` и `rh` выбирают левую и правую системы координат; `zo` и `no` — диапазон глубины `[0, 1]` или `[-1, 1]`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L8117) | Векторы, матрицы, кватернионы и преобразования для графики. |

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

- [`math\linear\aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L14321) — Проверить пересечение AABB с плоскостями усечённой пирамиды видимости.
- [`math\linear\frustum`](../../docs/core_catalog/bindings/math.lm2#L8788) — Построить матрицу перспективной проекции.
- [`math\linear\frustum_box`](../../docs/core_catalog/bindings/math.lm2#L9936) — Найти ограничивающий параллелепипед объёма видимости относительно заданной матрицы, например матрицы вида.
- [`math\linear\frustum_center`](../../docs/core_catalog/bindings/math.lm2#L9879) — Найти центр объёма видимости.
- [`math\linear\frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L12307) — Извлечь углы объёма видимости по координатам пространства отсечения.
- [`math\linear\frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L9509) — Найти углы плоскости между ближней и дальней плоскостями, параллельной им.
- [`math\linear\frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L8793) — Построить матрицу перспективной проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L8798) — Построить матрицу перспективной проекции: левая система координат, пространство отсечения [0, 1].
- [`math\linear\frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L12328) — Извлечь плоскости объёма видимости.
- [`math\linear\frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L8803) — Построить матрицу перспективной проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L8808) — Построить матрицу перспективной проекции: правая система координат, пространство отсечения [0, 1].
- [`math\linear\persp_move_far`](../../docs/core_catalog/bindings/math.lm2#L10560) — Увеличить дальнюю границу матрицы перспективной проекции.
- [`math\linear\persp_move_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L10565) — Увеличить дальнюю границу матрицы перспективной проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\persp_move_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L10570) — Увеличить дальнюю границу матрицы перспективной проекции: левая система координат, глубина пространства отсечения от 0 до 1.
- [`math\linear\persp_move_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L10575) — Увеличить дальнюю границу матрицы перспективной проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\persp_move_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L10580) — Увеличить дальнюю границу матрицы перспективной проекции: правая система координат, пространство отсечения [0, 1].
- [`math\linear\perspective`](../../docs/core_catalog/bindings/math.lm2#L8963) — Построить матрицу перспективной проекции.
- [`math\linear\perspective_default`](../../docs/core_catalog/bindings/math.lm2#L9214) — Построить матрицу перспективной проекции с ближней и дальней границами и углом по умолчанию.
- [`math\linear\perspective_default_infinite`](../../docs/core_catalog/bindings/math.lm2#L9219) — Построить матрицу перспективной проекции с бесконечной дальней границей и ближней границей и углом по умолчанию.
- [`math\linear\perspective_default_infinite_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9224) — Построить матрицу перспективной проекции с бесконечной дальней границей и ближней границей и углом по умолчанию: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\perspective_default_infinite_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9229) — Построить матрицу перспективной проекции с бесконечной дальней границей и ближней границей и углом по умолчанию: левая система координат, пространство отсечения [0, 1].
- [`math\linear\perspective_default_infinite_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9234) — Построить матрицу перспективной проекции с бесконечной дальней границей и ближней границей и углом по умолчанию: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\perspective_default_infinite_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9239) — Построить матрицу перспективной проекции с бесконечной дальней границей и ближней границей и углом по умолчанию: правая система координат, пространство отсечения [0, 1].
- [`math\linear\perspective_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9244) — Построить матрицу перспективной проекции с ближней и дальней границами и углом по умолчанию: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\perspective_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9249) — Построить матрицу перспективной проекции с ближней и дальней границами и углом по умолчанию: левая система координат, пространство отсечения [0, 1].
- [`math\linear\perspective_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9254) — Построить матрицу перспективной проекции с ближней и дальней границами и углом по умолчанию: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\perspective_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9259) — Построить матрицу перспективной проекции с ближней и дальней границами и углом по умолчанию: правая система координат, пространство отсечения [0, 1].
- [`math\linear\perspective_infinite`](../../docs/core_catalog/bindings/math.lm2#L9002) — Построить матрицу перспективной проекции с бесконечной дальней границей.
- [`math\linear\perspective_infinite_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9007) — Построить матрицу перспективной проекции с бесконечной дальней границей: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\perspective_infinite_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9012) — Построить матрицу перспективной проекции с бесконечной дальней границей: левая система координат, пространство отсечения [0, 1].
- [`math\linear\perspective_infinite_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9017) — Построить матрицу перспективной проекции с бесконечной дальней границей: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\perspective_infinite_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9022) — Построить матрицу перспективной проекции с бесконечной дальней границей: правая система координат, пространство отсечения [0, 1].
- [`math\linear\perspective_lh_no`](../../docs/core_catalog/bindings/math.lm2#L8968) — Построить матрицу перспективной проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\perspective_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L8973) — Построить матрицу перспективной проекции: левая система координат, пространство отсечения [0, 1].
- [`math\linear\perspective_resize`](../../docs/core_catalog/bindings/math.lm2#L9295) — Изменить матрицу перспективной проекции по соотношению сторон `width / height`, например при изменении размера окна или области просмотра.
- [`math\linear\perspective_resize_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9300) — Изменить матрицу перспективной проекции по `width / height`: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\perspective_resize_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9305) — Изменить матрицу перспективной проекции по соотношению сторон `width / height`, например при изменении размера окна или области просмотра.
- [`math\linear\perspective_resize_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9310) — Изменить матрицу перспективной проекции по `width / height`: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\perspective_resize_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9315) — Изменить матрицу перспективной проекции по `width / height`: правая система координат, пространство отсечения [0, 1].
- [`math\linear\perspective_rh_no`](../../docs/core_catalog/bindings/math.lm2#L8978) — Построить матрицу перспективной проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\perspective_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L8983) — Построить матрицу перспективной проекции: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glmc_aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L14326)
- [`math\linear\glmc_frustum`](../../docs/core_catalog/bindings/math.lm2#L8813)
- [`math\linear\glmc_frustum_box`](../../docs/core_catalog/bindings/math.lm2#L9941)
- [`math\linear\glmc_frustum_center`](../../docs/core_catalog/bindings/math.lm2#L9884)
- [`math\linear\glmc_frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L12312)
- [`math\linear\glmc_frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L9514)
- [`math\linear\glmc_frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L8818)
- [`math\linear\glmc_frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L8823)
- [`math\linear\glmc_frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L12333)
- [`math\linear\glmc_frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L8828)
- [`math\linear\glmc_frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L8833)
- [`math\linear\glmc_persp_move_far`](../../docs/core_catalog/bindings/math.lm2#L10510)
- [`math\linear\glmc_persp_move_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L10515)
- [`math\linear\glmc_persp_move_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L10520)
- [`math\linear\glmc_persp_move_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L10525)
- [`math\linear\glmc_persp_move_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L10530)
- [`math\linear\glmc_perspective`](../../docs/core_catalog/bindings/math.lm2#L8958)
- [`math\linear\glmc_perspective_default`](../../docs/core_catalog/bindings/math.lm2#L9179)
- [`math\linear\glmc_perspective_default_infinite`](../../docs/core_catalog/bindings/math.lm2#L9184)
- [`math\linear\glmc_perspective_infinite`](../../docs/core_catalog/bindings/math.lm2#L8997)
- [`math\linear\glmc_perspective_lh_no`](../../docs/core_catalog/bindings/math.lm2#L8929)
- [`math\linear\glmc_perspective_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L8934)
- [`math\linear\glmc_perspective_resize`](../../docs/core_catalog/bindings/math.lm2#L9270)
- [`math\linear\glmc_perspective_resize_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9275)
- [`math\linear\glmc_perspective_resize_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9280)
- [`math\linear\glmc_perspective_resize_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9285)
- [`math\linear\glmc_perspective_resize_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9290)
- [`math\linear\glmc_perspective_rh_no`](../../docs/core_catalog/bindings/math.lm2#L8939)
- [`math\linear\glmc_perspective_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L8944)
- [`math\linear\glms_aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L14331)
- [`math\linear\glms_frustum`](../../docs/core_catalog/bindings/math.lm2#L8368) — Построить матрицу перспективной проекции.
- [`math\linear\glms_frustum_box`](../../docs/core_catalog/bindings/math.lm2#L9946) — Найти ограничивающий параллелепипед объёма видимости относительно заданной матрицы, например матрицы вида.
- [`math\linear\glms_frustum_center`](../../docs/core_catalog/bindings/math.lm2#L14341) — Найти центр объёма видимости.
- [`math\linear\glms_frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L12317) — Извлечь углы объёма видимости по координатам пространства отсечения.
- [`math\linear\glms_frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L9519) — Найти углы плоскости между ближней и дальней плоскостями, параллельной им.
- [`math\linear\glms_frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L8373) — Построить матрицу перспективной проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L8378) — Построить матрицу перспективной проекции: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L12338) — Извлечь плоскости объёма видимости.
- [`math\linear\glms_frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L8383) — Построить матрицу перспективной проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L8388) — Построить матрицу перспективной проекции: правая система координат, пространство отсечения [0, 1].


<a id="family-view"></a>
### Положение камеры и матрица вида

| Аргументы | Назначение и использование |
| --- | --- |
| `eye`, `center` | Положение камеры и точка, на которую она смотрит: два вектора из трёх координат. |
| `dir`, `up` | Направление взгляда вместо целевой точки и направление вверх. |
| `dest` | Матрица вида 4 × 4; `glms_*` возвращает её значением. |

- [`math\linear\look`](../../docs/core_catalog/bindings/math.lm2#L17383) — Построить матрицу вида.
- [`math\linear\look_anyup`](../../docs/core_catalog/bindings/math.lm2#L17283) — Построить матрицу вида.
- [`math\linear\look_anyup_lh`](../../docs/core_catalog/bindings/math.lm2#L17288) — Построить матрицу вида в левой системе координат.
- [`math\linear\look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17293) — Построить матрицу вида в левой системе координат.
- [`math\linear\look_anyup_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17298) — Построить матрицу вида в левой системе координат.
- [`math\linear\look_anyup_rh`](../../docs/core_catalog/bindings/math.lm2#L17303) — Построить матрицу вида в правой системе координат.
- [`math\linear\look_anyup_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17308) — Построить матрицу вида в правой системе координат.
- [`math\linear\look_anyup_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17313) — Построить матрицу вида в правой системе координат.
- [`math\linear\look_lh`](../../docs/core_catalog/bindings/math.lm2#L17388) — Построить матрицу вида в левой системе координат.
- [`math\linear\look_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17393) — Построить матрицу вида в левой системе координат.
- [`math\linear\look_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17398) — Построить матрицу вида в левой системе координат.
- [`math\linear\look_rh`](../../docs/core_catalog/bindings/math.lm2#L17403) — Построить матрицу вида в правой системе координат.
- [`math\linear\look_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17408) — Построить матрицу вида в правой системе координат.
- [`math\linear\look_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17413) — Построить матрицу вида в правой системе координат.
- [`math\linear\lookat`](../../docs/core_catalog/bindings/math.lm2#L17185) — Построить матрицу вида.
- [`math\linear\lookat_lh`](../../docs/core_catalog/bindings/math.lm2#L17190) — Построить матрицу вида в левой системе координат.
- [`math\linear\lookat_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17195) — Построить матрицу вида в левой системе координат.
- [`math\linear\lookat_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17200) — Построить матрицу вида в левой системе координат.
- [`math\linear\lookat_rh`](../../docs/core_catalog/bindings/math.lm2#L17205) — Построить матрицу вида в правой системе координат.
- [`math\linear\lookat_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17210) — Построить матрицу вида в правой системе координат.
- [`math\linear\lookat_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17215) — Построить матрицу вида в правой системе координат.
- [`math\linear\glmc_look`](../../docs/core_catalog/bindings/math.lm2#L17358)
- [`math\linear\glmc_look_anyup`](../../docs/core_catalog/bindings/math.lm2#L17258)
- [`math\linear\glmc_look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17263)
- [`math\linear\glmc_look_anyup_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17268)
- [`math\linear\glmc_look_anyup_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17273)
- [`math\linear\glmc_look_anyup_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17278)
- [`math\linear\glmc_look_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17363)
- [`math\linear\glmc_look_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17368)
- [`math\linear\glmc_look_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17373)
- [`math\linear\glmc_look_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17378)
- [`math\linear\glmc_lookat`](../../docs/core_catalog/bindings/math.lm2#L17160)
- [`math\linear\glmc_lookat_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17165)
- [`math\linear\glmc_lookat_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L17170)
- [`math\linear\glmc_lookat_rh_no`](../../docs/core_catalog/bindings/math.lm2#L17175)
- [`math\linear\glmc_lookat_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L17180)
- [`math\linear\glms_look`](../../docs/core_catalog/bindings/math.lm2#L17325) — Построить матрицу вида.
- [`math\linear\glms_look_anyup`](../../docs/core_catalog/bindings/math.lm2#L17226) — Построить матрицу вида.
- [`math\linear\glms_look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L17231) — Построить матрицу вида: левая система координат, пространство отсечения [-1, 1].


<a id="family-ortho"></a>
### Ортографическая проекция

| Аргументы | Назначение и использование |
| --- | --- |
| `left`, `right`, `bottom`, `top`, `nearZ`, `farZ` | Границы объёма проекции и расстояния до ближней/дальней плоскости. |
| `aspect` | Вертикальный угол обзора в радианах и отношение ширины к высоте. |
| `box`, `padding`, `size` | `box` содержит минимальный и максимальный углы AABB; `padding` расширяет границы. `size` задаёт размер объёма в формах `_default_s`. |
| `dest` | Матрица или массив результата; `glms_*` возвращает соответствующую структуру значением. |

- [`math\linear\ortho`](../../docs/core_catalog/bindings/math.lm2#L8863) — Построить матрицу ортографической проекции.
- [`math\linear\ortho_aabb`](../../docs/core_catalog/bindings/math.lm2#L9806) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду.
- [`math\linear\ortho_aabb_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9811) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9816) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: левая система координат, пространство отсечения [0, 1].
- [`math\linear\ortho_aabb_p`](../../docs/core_catalog/bindings/math.lm2#L9582) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду.
- [`math\linear\ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9587) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9592) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: левая система координат, пространство отсечения [0, 1].
- [`math\linear\ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9597) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9602) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: правая система координат, глубина пространства отсечения от 0 до 1.
- [`math\linear\ortho_aabb_pz`](../../docs/core_catalog/bindings/math.lm2#L9607) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду.
- [`math\linear\ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9612) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9617) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: левая система координат, пространство отсечения [0, 1].
- [`math\linear\ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9622) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9627) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: правая система координат, глубина пространства отсечения от 0 до 1.
- [`math\linear\ortho_aabb_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9821) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9826) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: правая система координат, глубина пространства отсечения от 0 до 1.
- [`math\linear\ortho_default`](../../docs/core_catalog/bindings/math.lm2#L9189) — Построить единичную матрицу ортографической проекции.
- [`math\linear\ortho_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9194) — Построить единичную матрицу ортографической проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\ortho_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9199) — Построить единичную матрицу ортографической проекции: левая система координат, пространство отсечения [0, 1].
- [`math\linear\ortho_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9204) — Построить единичную матрицу ортографической проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\ortho_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9209) — Построить единичную матрицу ортографической проекции: правая система координат, пространство отсечения [0, 1].
- [`math\linear\ortho_default_s`](../../docs/core_catalog/bindings/math.lm2#L9060) — Построить матрицу ортографической проекции по заданному размеру куба.
- [`math\linear\ortho_default_s_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9065) — Построить матрицу ортографической проекции по заданному размеру куба: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9070) — Построить матрицу ортографической проекции по заданному размеру куба: левая система координат, пространство отсечения [0, 1].
- [`math\linear\ortho_default_s_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9075) — Построить матрицу ортографической проекции по заданному размеру куба: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9080) — Построить матрицу ортографической проекции по заданному размеру куба: правая система координат, глубина пространства отсечения от 0 до 1.
- [`math\linear\ortho_lh_no`](../../docs/core_catalog/bindings/math.lm2#L8868) — Построить матрицу ортографической проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\ortho_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L8873) — Построить матрицу ортографической проекции: левая система координат, пространство отсечения [0, 1].
- [`math\linear\ortho_rh_no`](../../docs/core_catalog/bindings/math.lm2#L8878) — Построить матрицу ортографической проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\ortho_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L8883) — Построить матрицу ортографической проекции: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glmc_ortho`](../../docs/core_catalog/bindings/math.lm2#L8838)
- [`math\linear\glmc_ortho_aabb`](../../docs/core_catalog/bindings/math.lm2#L9781)
- [`math\linear\glmc_ortho_aabb_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9786)
- [`math\linear\glmc_ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9791)
- [`math\linear\glmc_ortho_aabb_p`](../../docs/core_catalog/bindings/math.lm2#L9532)
- [`math\linear\glmc_ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9537)
- [`math\linear\glmc_ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9542)
- [`math\linear\glmc_ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9547)
- [`math\linear\glmc_ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9552)
- [`math\linear\glmc_ortho_aabb_pz`](../../docs/core_catalog/bindings/math.lm2#L9557)
- [`math\linear\glmc_ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9562)
- [`math\linear\glmc_ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9567)
- [`math\linear\glmc_ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9572)
- [`math\linear\glmc_ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9577)
- [`math\linear\glmc_ortho_aabb_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9796)
- [`math\linear\glmc_ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9801)
- [`math\linear\glmc_ortho_default`](../../docs/core_catalog/bindings/math.lm2#L9154)
- [`math\linear\glmc_ortho_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9159)
- [`math\linear\glmc_ortho_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9164)
- [`math\linear\glmc_ortho_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9169)
- [`math\linear\glmc_ortho_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9174)
- [`math\linear\glmc_ortho_default_s`](../../docs/core_catalog/bindings/math.lm2#L9035)
- [`math\linear\glmc_ortho_default_s_lh_no`](../../docs/core_catalog/bindings/math.lm2#L9040)
- [`math\linear\glmc_ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L9045)
- [`math\linear\glmc_ortho_default_s_rh_no`](../../docs/core_catalog/bindings/math.lm2#L9050)
- [`math\linear\glmc_ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L9055)
- [`math\linear\glmc_ortho_lh_no`](../../docs/core_catalog/bindings/math.lm2#L8843)
- [`math\linear\glmc_ortho_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L8848)
- [`math\linear\glmc_ortho_rh_no`](../../docs/core_catalog/bindings/math.lm2#L8853)
- [`math\linear\glmc_ortho_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L8858)


<a id="family-decompose"></a>
### Параметры готового преобразования

| Аргументы | Назначение и использование |
| --- | --- |
| `proj` | Готовая матрица проекции 4 × 4, из которой извлекают параметры. |
| `nearZ`, `farZ`, `top`, `bottom`, `left`, `right`, `dest` | Выходные места для расстояний до плоскостей или массива параметров разложения. |
| `fovy` | Вертикальный угол обзора в радианах при вычислении размеров плоскостей. |

- [`math\linear\persp_aspect`](../../docs/core_catalog/bindings/math.lm2#L19183) — Получить соотношение сторон перспективной проекции.
- [`math\linear\persp_aspect_lh_no`](../../docs/core_catalog/bindings/math.lm2#L19188) — Получить соотношение сторон перспективной проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\persp_aspect_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L19193) — Получить соотношение сторон перспективной проекции: левая система координат, пространство отсечения [0, 1].
- [`math\linear\persp_aspect_rh_no`](../../docs/core_catalog/bindings/math.lm2#L19198) — Получить соотношение сторон перспективной проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\persp_aspect_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L19203) — Получить соотношение сторон перспективной проекции: правая система координат, пространство отсечения [0, 1].
- [`math\linear\persp_decomp`](../../docs/core_catalog/bindings/math.lm2#L13297) — Получить параметры усечённой пирамиды перспективной проекции.
- [`math\linear\persp_decomp_far`](../../docs/core_catalog/bindings/math.lm2#L13038) — Получить дальнюю границу перспективной проекции.
- [`math\linear\persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13043) — Получить дальнюю границу перспективной проекции в левой системе координат с диапазоном отсечения `[-1, 1]`.
- [`math\linear\persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13048) — Получить дальнюю границу перспективной проекции в левой системе координат с диапазоном отсечения `[0, 1]`.
- [`math\linear\persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13053) — Получить дальнюю границу перспективной проекции в правой системе координат с диапазоном отсечения `[-1, 1]`.
- [`math\linear\persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13058) — Получить дальнюю границу перспективной проекции в правой системе координат с диапазоном отсечения `[0, 1]`.
- [`math\linear\persp_decomp_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13302) — Получить параметры усечённой пирамиды перспективной проекции в левой системе координат с диапазоном отсечения `[-1, 1]`.
- [`math\linear\persp_decomp_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13307) — Получить параметры усечённой пирамиды перспективной проекции в левой системе координат с диапазоном отсечения `[0, 1]`.
- [`math\linear\persp_decomp_near`](../../docs/core_catalog/bindings/math.lm2#L13119) — Извлечь ближнюю границу перспективной проекции.
- [`math\linear\persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13124) — Извлечь ближнюю границу перспективной проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13129) — Извлечь ближнюю границу перспективной проекции с угловыми значениями: левая система координат, пространство отсечения [0, 1].
- [`math\linear\persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13134) — Извлечь ближнюю границу перспективной проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13139) — Извлечь ближнюю границу перспективной проекции с угловыми значениями: правая система координат, пространство отсечения [0, 1].
- [`math\linear\persp_decomp_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13312) — Получить параметры усечённой пирамиды перспективной проекции в правой системе координат с диапазоном отсечения `[-1, 1]`.
- [`math\linear\persp_decomp_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13317) — Получить параметры усечённой пирамиды перспективной проекции в правой системе координат с диапазоном отсечения `[0, 1]`.
- [`math\linear\persp_decomp_x`](../../docs/core_catalog/bindings/math.lm2#L13406) — Извлечь левую и правую границы перспективной проекции по оси x.
- [`math\linear\persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13411) — Получить левую и правую границы перспективной проекции вдоль оси X в левой системе координат с диапазоном отсечения `[-1, 1]`.
- [`math\linear\persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13416) — Получить левую и правую границы перспективной проекции вдоль оси X в режиме ZO.
- [`math\linear\persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13421) — Извлечь левую и правую границы перспективной проекции по оси x: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13426) — Получить левую и правую границы перспективной проекции вдоль оси X в режиме ZO.
- [`math\linear\persp_decomp_y`](../../docs/core_catalog/bindings/math.lm2#L13570) — Извлечь верхнюю и нижнюю границы перспективной проекции по оси y.
- [`math\linear\persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13575) — Извлечь верхнюю и нижнюю границы перспективной проекции по оси y: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13580) — Извлечь верхнюю и нижнюю границы перспективной проекции по оси y с угловыми значениями: левая система координат, пространство отсечения [0, 1].
- [`math\linear\persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13585) — Извлечь верхнюю и нижнюю границы перспективной проекции по оси y: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13590) — Извлечь верхнюю и нижнюю границы перспективной проекции по оси y с угловыми значениями: правая система координат, пространство отсечения [0, 1].
- [`math\linear\persp_decomp_z`](../../docs/core_catalog/bindings/math.lm2#L13488) — Извлечь ближнюю и дальнюю границы перспективной проекции по оси z.
- [`math\linear\persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13493) — Извлечь ближнюю и дальнюю границы перспективной проекции по оси z: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13498) — Извлечь ближнюю и дальнюю границы перспективной проекции по оси z с угловыми значениями: левая система координат, пространство отсечения [0, 1].
- [`math\linear\persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13503) — Извлечь ближнюю и дальнюю границы перспективной проекции по оси z: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13508) — Извлечь ближнюю и дальнюю границы перспективной проекции по оси z с угловыми значениями: правая система координат, пространство отсечения [0, 1].
- [`math\linear\persp_decompv`](../../docs/core_catalog/bindings/math.lm2#L12399) — Получить сразу все параметры усечённой пирамиды перспективной проекции.
- [`math\linear\persp_decompv_lh_no`](../../docs/core_catalog/bindings/math.lm2#L12404) — Получить сразу все параметры усечённой пирамиды перспективной проекции в левой системе координат с диапазоном отсечения `[-1, 1]`.
- [`math\linear\persp_decompv_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L12409) — Получить сразу все параметры усечённой пирамиды перспективной проекции в левой системе координат с диапазоном отсечения `[0, 1]`.
- [`math\linear\persp_decompv_rh_no`](../../docs/core_catalog/bindings/math.lm2#L12414) — Получить сразу все параметры усечённой пирамиды перспективной проекции в правой системе координат с диапазоном отсечения `[-1, 1]`.
- [`math\linear\persp_decompv_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L12419) — Получить сразу все параметры усечённой пирамиды перспективной проекции в правой системе координат с диапазоном отсечения `[0, 1]`.
- [`math\linear\persp_fovy`](../../docs/core_catalog/bindings/math.lm2#L19208) — Получить угол обзора по оси Y в радианах.
- [`math\linear\persp_fovy_lh_no`](../../docs/core_catalog/bindings/math.lm2#L19213) — Получить угол обзора по оси Y в радианах: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\persp_fovy_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L19218) — Получить угол обзора по оси Y в радианах: левая система координат, пространство отсечения [0, 1].
- [`math\linear\persp_fovy_rh_no`](../../docs/core_catalog/bindings/math.lm2#L19223) — Получить угол обзора по оси Y в радианах: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\persp_fovy_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L19228) — Получить угол обзора по оси Y в радианах: правая система координат, пространство отсечения [0, 1].
- [`math\linear\persp_sizes`](../../docs/core_catalog/bindings/math.lm2#L11269) — Получить размеры ближней и дальней плоскостей перспективной проекции.
- [`math\linear\persp_sizes_lh_no`](../../docs/core_catalog/bindings/math.lm2#L11274) — Получить размеры ближней и дальней плоскостей перспективной проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\persp_sizes_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L11279) — Получить размеры ближней и дальней плоскостей перспективной проекции: левая система координат, пространство отсечения [0, 1].
- [`math\linear\persp_sizes_rh_no`](../../docs/core_catalog/bindings/math.lm2#L11284) — Получить размеры ближней и дальней плоскостей перспективной проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\persp_sizes_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L11289) — Получить размеры ближней и дальней плоскостей перспективной проекции: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glmc_persp_aspect`](../../docs/core_catalog/bindings/math.lm2#L19083)
- [`math\linear\glmc_persp_aspect_lh_no`](../../docs/core_catalog/bindings/math.lm2#L19088)
- [`math\linear\glmc_persp_aspect_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L19093)
- [`math\linear\glmc_persp_aspect_rh_no`](../../docs/core_catalog/bindings/math.lm2#L19098)
- [`math\linear\glmc_persp_aspect_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L19103)
- [`math\linear\glmc_persp_decomp`](../../docs/core_catalog/bindings/math.lm2#L13247)
- [`math\linear\glmc_persp_decomp_far`](../../docs/core_catalog/bindings/math.lm2#L12988)
- [`math\linear\glmc_persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L12993)
- [`math\linear\glmc_persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L12998)
- [`math\linear\glmc_persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13003)
- [`math\linear\glmc_persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13008)
- [`math\linear\glmc_persp_decomp_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13252)
- [`math\linear\glmc_persp_decomp_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13257)
- [`math\linear\glmc_persp_decomp_near`](../../docs/core_catalog/bindings/math.lm2#L13069)
- [`math\linear\glmc_persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13074)
- [`math\linear\glmc_persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13079)
- [`math\linear\glmc_persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13084)
- [`math\linear\glmc_persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13089)
- [`math\linear\glmc_persp_decomp_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13262)
- [`math\linear\glmc_persp_decomp_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13267)
- [`math\linear\glmc_persp_decomp_x`](../../docs/core_catalog/bindings/math.lm2#L13356)
- [`math\linear\glmc_persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13361)
- [`math\linear\glmc_persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13366)
- [`math\linear\glmc_persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13371)
- [`math\linear\glmc_persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13376)
- [`math\linear\glmc_persp_decomp_y`](../../docs/core_catalog/bindings/math.lm2#L13520)
- [`math\linear\glmc_persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13525)
- [`math\linear\glmc_persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13530)
- [`math\linear\glmc_persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13535)
- [`math\linear\glmc_persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13540)
- [`math\linear\glmc_persp_decomp_z`](../../docs/core_catalog/bindings/math.lm2#L13438)
- [`math\linear\glmc_persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/math.lm2#L13443)
- [`math\linear\glmc_persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L13448)
- [`math\linear\glmc_persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/math.lm2#L13453)
- [`math\linear\glmc_persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L13458)
- [`math\linear\glmc_persp_decompv`](../../docs/core_catalog/bindings/math.lm2#L12349)
- [`math\linear\glmc_persp_decompv_lh_no`](../../docs/core_catalog/bindings/math.lm2#L12354)
- [`math\linear\glmc_persp_decompv_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L12359)
- [`math\linear\glmc_persp_decompv_rh_no`](../../docs/core_catalog/bindings/math.lm2#L12364)
- [`math\linear\glmc_persp_decompv_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L12369)
- [`math\linear\glmc_persp_fovy`](../../docs/core_catalog/bindings/math.lm2#L19108)
- [`math\linear\glmc_persp_fovy_lh_no`](../../docs/core_catalog/bindings/math.lm2#L19113)
- [`math\linear\glmc_persp_fovy_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L19118)
- [`math\linear\glmc_persp_fovy_rh_no`](../../docs/core_catalog/bindings/math.lm2#L19123)
- [`math\linear\glmc_persp_fovy_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L19128)
- [`math\linear\glmc_persp_sizes`](../../docs/core_catalog/bindings/math.lm2#L11244)
- [`math\linear\glmc_persp_sizes_lh_no`](../../docs/core_catalog/bindings/math.lm2#L11249)
- [`math\linear\glmc_persp_sizes_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L11254)
- [`math\linear\glmc_persp_sizes_rh_no`](../../docs/core_catalog/bindings/math.lm2#L11259)
- [`math\linear\glmc_persp_sizes_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L11264)


<a id="family-project"></a>
### Переход между координатами

| Аргументы | Назначение и использование |
| --- | --- |
| `pos`, `v` | Точка из трёх координат: объектные координаты для `project`, оконные — для `unproject`. |
| `m`, `invMat` | Матрица преобразования 4 × 4; `invMat` передаётся уже обращённой. |
| `vp` | Viewport `[x, y, width, height]`. |
| `dest` | Преобразованные координаты; `glms_*` возвращает их значением. |

- [`math\linear\project`](../../docs/core_catalog/bindings/math.lm2#L19058) — Преобразовать координаты объекта в оконные координаты.
- [`math\linear\project_no`](../../docs/core_catalog/bindings/math.lm2#L19063) — Преобразовать координаты объекта в оконные координаты.
- [`math\linear\project_z`](../../docs/core_catalog/bindings/math.lm2#L20971) — Преобразовать координату z объекта в оконные координаты.
- [`math\linear\project_z_no`](../../docs/core_catalog/bindings/math.lm2#L20976) — Преобразовать координату z объекта в оконные координаты.
- [`math\linear\project_z_zo`](../../docs/core_catalog/bindings/math.lm2#L20981) — Преобразовать координату z объекта в оконные координаты.
- [`math\linear\project_zo`](../../docs/core_catalog/bindings/math.lm2#L19068) — Преобразовать координаты объекта в оконные координаты.
- [`math\linear\unproject`](../../docs/core_catalog/bindings/math.lm2#L19073) — Преобразовать заданные координаты области просмотра в указанное пространство. Матрица должна содержать матрицу проекции.
- [`math\linear\unprojecti`](../../docs/core_catalog/bindings/math.lm2#L18967) — Преобразовать заданные координаты области просмотра в указанное пространство. Матрица должна содержать матрицу проекции.
- [`math\linear\unprojecti_no`](../../docs/core_catalog/bindings/math.lm2#L18972) — Преобразовать заданные координаты области просмотра в указанное пространство. Матрица должна содержать матрицу проекции.
- [`math\linear\unprojecti_zo`](../../docs/core_catalog/bindings/math.lm2#L18977) — Преобразовать заданные координаты области просмотра в указанное пространство. Матрица должна содержать матрицу проекции.
- [`math\linear\glmc_project`](../../docs/core_catalog/bindings/math.lm2#L19038)
- [`math\linear\glmc_project_no`](../../docs/core_catalog/bindings/math.lm2#L19043)
- [`math\linear\glmc_project_z`](../../docs/core_catalog/bindings/math.lm2#L18988)
- [`math\linear\glmc_project_z_no`](../../docs/core_catalog/bindings/math.lm2#L18993)
- [`math\linear\glmc_project_z_zo`](../../docs/core_catalog/bindings/math.lm2#L18998)
- [`math\linear\glmc_project_zo`](../../docs/core_catalog/bindings/math.lm2#L19048)
- [`math\linear\glmc_unproject`](../../docs/core_catalog/bindings/math.lm2#L19053)
- [`math\linear\glmc_unprojecti`](../../docs/core_catalog/bindings/math.lm2#L18952)
- [`math\linear\glmc_unprojecti_no`](../../docs/core_catalog/bindings/math.lm2#L18957)
- [`math\linear\glmc_unprojecti_zo`](../../docs/core_catalog/bindings/math.lm2#L18962)


[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
