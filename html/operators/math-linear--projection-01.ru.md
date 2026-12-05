# Камеры и проекции — 1

Камеры и проекции — библиотека cglm.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\linear`.

Матрица вида задаёт положение камеры, матрица проекции — преобразование её пространства в clip space. Суффиксы `lh` и `rh` выбирают левую и правую системы координат; `zo` и `no` — диапазон глубины `[0, 1]` или `[-1, 1]`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L9029) | Векторы, матрицы, кватернионы и преобразования для графики. |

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

- [`math\linear\aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L47792) — Проверить пересечение AABB с плоскостями усечённой пирамиды видимости.
- [`math\linear\frustum`](../../docs/core_catalog/bindings/math.lm2#L47877) — Построить матрицу перспективной проекции.
- [`math\linear\frustum_box`](../../docs/core_catalog/bindings/math.lm2#L47878) — Найти ограничивающий параллелепипед объёма видимости относительно заданной матрицы, например матрицы вида.
- [`math\linear\frustum_center`](../../docs/core_catalog/bindings/math.lm2#L47879) — Найти центр объёма видимости.
- [`math\linear\frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L47880) — Извлечь углы объёма видимости по координатам пространства отсечения.
- [`math\linear\frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L47881) — Найти углы плоскости между ближней и дальней плоскостями, параллельной им.
- [`math\linear\frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L47882) — Построить матрицу перспективной проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L47883) — Построить матрицу перспективной проекции: левая система координат, пространство отсечения [0, 1].
- [`math\linear\frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L47884) — Извлечь плоскости объёма видимости.
- [`math\linear\frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L47885) — Построить матрицу перспективной проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L47886) — Построить матрицу перспективной проекции: правая система координат, пространство отсечения [0, 1].
- [`math\linear\persp_move_far`](../../docs/core_catalog/bindings/math.lm2#L49759) — Увеличить дальнюю границу матрицы перспективной проекции.
- [`math\linear\persp_move_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49760) — Увеличить дальнюю границу матрицы перспективной проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\persp_move_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49761) — Увеличить дальнюю границу матрицы перспективной проекции: левая система координат, глубина пространства отсечения от 0 до 1.
- [`math\linear\persp_move_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49762) — Увеличить дальнюю границу матрицы перспективной проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\persp_move_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49763) — Увеличить дальнюю границу матрицы перспективной проекции: правая система координат, пространство отсечения [0, 1].
- [`math\linear\perspective`](../../docs/core_catalog/bindings/math.lm2#L49769) — Построить матрицу перспективной проекции.
- [`math\linear\perspective_default`](../../docs/core_catalog/bindings/math.lm2#L49770) — Построить матрицу перспективной проекции с ближней и дальней границами и углом по умолчанию.
- [`math\linear\perspective_default_infinite`](../../docs/core_catalog/bindings/math.lm2#L49771) — Построить матрицу перспективной проекции с бесконечной дальней границей и ближней границей и углом по умолчанию.
- [`math\linear\perspective_default_infinite_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49772) — Построить матрицу перспективной проекции с бесконечной дальней границей и ближней границей и углом по умолчанию: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\perspective_default_infinite_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49773) — Построить матрицу перспективной проекции с бесконечной дальней границей и ближней границей и углом по умолчанию: левая система координат, пространство отсечения [0, 1].
- [`math\linear\perspective_default_infinite_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49774) — Построить матрицу перспективной проекции с бесконечной дальней границей и ближней границей и углом по умолчанию: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\perspective_default_infinite_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49775) — Построить матрицу перспективной проекции с бесконечной дальней границей и ближней границей и углом по умолчанию: правая система координат, пространство отсечения [0, 1].
- [`math\linear\perspective_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49776) — Построить матрицу перспективной проекции с ближней и дальней границами и углом по умолчанию: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\perspective_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49777) — Построить матрицу перспективной проекции с ближней и дальней границами и углом по умолчанию: левая система координат, пространство отсечения [0, 1].
- [`math\linear\perspective_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49778) — Построить матрицу перспективной проекции с ближней и дальней границами и углом по умолчанию: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\perspective_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49779) — Построить матрицу перспективной проекции с ближней и дальней границами и углом по умолчанию: правая система координат, пространство отсечения [0, 1].
- [`math\linear\perspective_infinite`](../../docs/core_catalog/bindings/math.lm2#L49780) — Построить матрицу перспективной проекции с бесконечной дальней границей.
- [`math\linear\perspective_infinite_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49781) — Построить матрицу перспективной проекции с бесконечной дальней границей: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\perspective_infinite_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49782) — Построить матрицу перспективной проекции с бесконечной дальней границей: левая система координат, пространство отсечения [0, 1].
- [`math\linear\perspective_infinite_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49783) — Построить матрицу перспективной проекции с бесконечной дальней границей: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\perspective_infinite_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49784) — Построить матрицу перспективной проекции с бесконечной дальней границей: правая система координат, пространство отсечения [0, 1].
- [`math\linear\perspective_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49785) — Построить матрицу перспективной проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\perspective_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49786) — Построить матрицу перспективной проекции: левая система координат, пространство отсечения [0, 1].
- [`math\linear\perspective_resize`](../../docs/core_catalog/bindings/math.lm2#L49787) — Изменить матрицу перспективной проекции по соотношению сторон `width / height`, например при изменении размера окна или области просмотра.
- [`math\linear\perspective_resize_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49788) — Изменить матрицу перспективной проекции по `width / height`: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\perspective_resize_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49789) — Изменить матрицу перспективной проекции по соотношению сторон `width / height`, например при изменении размера окна или области просмотра.
- [`math\linear\perspective_resize_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49790) — Изменить матрицу перспективной проекции по `width / height`: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\perspective_resize_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49791) — Изменить матрицу перспективной проекции по `width / height`: правая система координат, пространство отсечения [0, 1].
- [`math\linear\perspective_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49792) — Построить матрицу перспективной проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\perspective_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49793) — Построить матрицу перспективной проекции: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glmc_aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L47908)
- [`math\linear\glmc_frustum`](../../docs/core_catalog/bindings/math.lm2#L47968)
- [`math\linear\glmc_frustum_box`](../../docs/core_catalog/bindings/math.lm2#L47969)
- [`math\linear\glmc_frustum_center`](../../docs/core_catalog/bindings/math.lm2#L47970)
- [`math\linear\glmc_frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L47971)
- [`math\linear\glmc_frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L47972)
- [`math\linear\glmc_frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L47973)
- [`math\linear\glmc_frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L47974)
- [`math\linear\glmc_frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L47975)
- [`math\linear\glmc_frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L47976)
- [`math\linear\glmc_frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L47977)
- [`math\linear\glmc_persp_move_far`](../../docs/core_catalog/bindings/math.lm2#L48294)
- [`math\linear\glmc_persp_move_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48295)
- [`math\linear\glmc_persp_move_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48296)
- [`math\linear\glmc_persp_move_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48297)
- [`math\linear\glmc_persp_move_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48298)
- [`math\linear\glmc_perspective`](../../docs/core_catalog/bindings/math.lm2#L48304)
- [`math\linear\glmc_perspective_default`](../../docs/core_catalog/bindings/math.lm2#L48305)
- [`math\linear\glmc_perspective_default_infinite`](../../docs/core_catalog/bindings/math.lm2#L48306)
- [`math\linear\glmc_perspective_infinite`](../../docs/core_catalog/bindings/math.lm2#L48307)
- [`math\linear\glmc_perspective_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48308)
- [`math\linear\glmc_perspective_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48309)
- [`math\linear\glmc_perspective_resize`](../../docs/core_catalog/bindings/math.lm2#L48310)
- [`math\linear\glmc_perspective_resize_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48311)
- [`math\linear\glmc_perspective_resize_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48312)
- [`math\linear\glmc_perspective_resize_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48313)
- [`math\linear\glmc_perspective_resize_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48314)
- [`math\linear\glmc_perspective_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48315)
- [`math\linear\glmc_perspective_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48316)
- [`math\linear\glms_aabb_frustum`](../../docs/core_catalog/bindings/math.lm2#L48651)
- [`math\linear\glms_frustum`](../../docs/core_catalog/bindings/math.lm2#L48692) — Построить матрицу перспективной проекции.
- [`math\linear\glms_frustum_box`](../../docs/core_catalog/bindings/math.lm2#L48693) — Найти ограничивающий параллелепипед объёма видимости относительно заданной матрицы, например матрицы вида.
- [`math\linear\glms_frustum_center`](../../docs/core_catalog/bindings/math.lm2#L48694) — Найти центр объёма видимости.
- [`math\linear\glms_frustum_corners`](../../docs/core_catalog/bindings/math.lm2#L48695) — Извлечь углы объёма видимости по координатам пространства отсечения.
- [`math\linear\glms_frustum_corners_at`](../../docs/core_catalog/bindings/math.lm2#L48696) — Найти углы плоскости между ближней и дальней плоскостями, параллельной им.
- [`math\linear\glms_frustum_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48697) — Построить матрицу перспективной проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_frustum_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48698) — Построить матрицу перспективной проекции: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_frustum_planes`](../../docs/core_catalog/bindings/math.lm2#L48699) — Извлечь плоскости объёма видимости.
- [`math\linear\glms_frustum_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48700) — Построить матрицу перспективной проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_frustum_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48701) — Построить матрицу перспективной проекции: правая система координат, пространство отсечения [0, 1].


<a id="family-view"></a>
### Положение камеры и матрица вида

| Аргументы | Назначение и использование |
| --- | --- |
| `eye`, `center` | Положение камеры и точка, на которую она смотрит: два вектора из трёх координат. |
| `dir`, `up` | Направление взгляда вместо целевой точки и направление вверх. |
| `dest` | Матрица вида 4 × 4; `glms_*` возвращает её значением. |

- [`math\linear\look`](../../docs/core_catalog/bindings/math.lm2#L49500) — Построить матрицу вида.
- [`math\linear\look_anyup`](../../docs/core_catalog/bindings/math.lm2#L49501) — Построить матрицу вида.
- [`math\linear\look_anyup_lh`](../../docs/core_catalog/bindings/math.lm2#L49502) — Построить матрицу вида в левой системе координат.
- [`math\linear\look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49503) — Построить матрицу вида в левой системе координат.
- [`math\linear\look_anyup_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49504) — Построить матрицу вида в левой системе координат.
- [`math\linear\look_anyup_rh`](../../docs/core_catalog/bindings/math.lm2#L49505) — Построить матрицу вида в правой системе координат.
- [`math\linear\look_anyup_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49506) — Построить матрицу вида в правой системе координат.
- [`math\linear\look_anyup_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49507) — Построить матрицу вида в правой системе координат.
- [`math\linear\look_lh`](../../docs/core_catalog/bindings/math.lm2#L49508) — Построить матрицу вида в левой системе координат.
- [`math\linear\look_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49509) — Построить матрицу вида в левой системе координат.
- [`math\linear\look_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49510) — Построить матрицу вида в левой системе координат.
- [`math\linear\look_rh`](../../docs/core_catalog/bindings/math.lm2#L49511) — Построить матрицу вида в правой системе координат.
- [`math\linear\look_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49512) — Построить матрицу вида в правой системе координат.
- [`math\linear\look_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49513) — Построить матрицу вида в правой системе координат.
- [`math\linear\lookat`](../../docs/core_catalog/bindings/math.lm2#L49514) — Построить матрицу вида.
- [`math\linear\lookat_lh`](../../docs/core_catalog/bindings/math.lm2#L49515) — Построить матрицу вида в левой системе координат.
- [`math\linear\lookat_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49516) — Построить матрицу вида в левой системе координат.
- [`math\linear\lookat_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49517) — Построить матрицу вида в левой системе координат.
- [`math\linear\lookat_rh`](../../docs/core_catalog/bindings/math.lm2#L49518) — Построить матрицу вида в правой системе координат.
- [`math\linear\lookat_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49519) — Построить матрицу вида в правой системе координат.
- [`math\linear\lookat_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49520) — Построить матрицу вида в правой системе координат.
- [`math\linear\glmc_look`](../../docs/core_catalog/bindings/math.lm2#L48093)
- [`math\linear\glmc_look_anyup`](../../docs/core_catalog/bindings/math.lm2#L48094)
- [`math\linear\glmc_look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48095)
- [`math\linear\glmc_look_anyup_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48096)
- [`math\linear\glmc_look_anyup_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48097)
- [`math\linear\glmc_look_anyup_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48098)
- [`math\linear\glmc_look_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48099)
- [`math\linear\glmc_look_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48100)
- [`math\linear\glmc_look_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48101)
- [`math\linear\glmc_look_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48102)
- [`math\linear\glmc_lookat`](../../docs/core_catalog/bindings/math.lm2#L48103)
- [`math\linear\glmc_lookat_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48104)
- [`math\linear\glmc_lookat_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48105)
- [`math\linear\glmc_lookat_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48106)
- [`math\linear\glmc_lookat_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48107)
- [`math\linear\glms_look`](../../docs/core_catalog/bindings/math.lm2#L48825) — Построить матрицу вида.
- [`math\linear\glms_look_anyup`](../../docs/core_catalog/bindings/math.lm2#L48826) — Построить матрицу вида.
- [`math\linear\glms_look_anyup_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48827) — Построить матрицу вида: левая система координат, пространство отсечения [-1, 1].


<a id="family-ortho"></a>
### Ортографическая проекция

| Аргументы | Назначение и использование |
| --- | --- |
| `left`, `right`, `bottom`, `top`, `nearZ`, `farZ` | Границы объёма проекции и расстояния до ближней/дальней плоскости. |
| `aspect` | Вертикальный угол обзора в радианах и отношение ширины к высоте. |
| `box`, `padding`, `size` | `box` содержит минимальный и максимальный углы AABB; `padding` расширяет границы. `size` задаёт размер объёма в формах `_default_s`. |
| `dest` | Матрица или массив результата; `glms_*` возвращает соответствующую структуру значением. |

- [`math\linear\ortho`](../../docs/core_catalog/bindings/math.lm2#L49679) — Построить матрицу ортографической проекции.
- [`math\linear\ortho_aabb`](../../docs/core_catalog/bindings/math.lm2#L49680) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду.
- [`math\linear\ortho_aabb_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49681) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49682) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: левая система координат, пространство отсечения [0, 1].
- [`math\linear\ortho_aabb_p`](../../docs/core_catalog/bindings/math.lm2#L49683) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду.
- [`math\linear\ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49684) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49685) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: левая система координат, пространство отсечения [0, 1].
- [`math\linear\ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49686) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49687) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: правая система координат, глубина пространства отсечения от 0 до 1.
- [`math\linear\ortho_aabb_pz`](../../docs/core_catalog/bindings/math.lm2#L49688) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду.
- [`math\linear\ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49689) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49690) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: левая система координат, пространство отсечения [0, 1].
- [`math\linear\ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49691) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49692) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: правая система координат, глубина пространства отсечения от 0 до 1.
- [`math\linear\ortho_aabb_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49693) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49694) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: правая система координат, глубина пространства отсечения от 0 до 1.
- [`math\linear\ortho_default`](../../docs/core_catalog/bindings/math.lm2#L49695) — Построить единичную матрицу ортографической проекции.
- [`math\linear\ortho_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49696) — Построить единичную матрицу ортографической проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\ortho_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49697) — Построить единичную матрицу ортографической проекции: левая система координат, пространство отсечения [0, 1].
- [`math\linear\ortho_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49698) — Построить единичную матрицу ортографической проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\ortho_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49699) — Построить единичную матрицу ортографической проекции: правая система координат, пространство отсечения [0, 1].
- [`math\linear\ortho_default_s`](../../docs/core_catalog/bindings/math.lm2#L49700) — Построить матрицу ортографической проекции по заданному размеру куба.
- [`math\linear\ortho_default_s_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49701) — Построить матрицу ортографической проекции по заданному размеру куба: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49702) — Построить матрицу ортографической проекции по заданному размеру куба: левая система координат, пространство отсечения [0, 1].
- [`math\linear\ortho_default_s_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49703) — Построить матрицу ортографической проекции по заданному размеру куба: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49704) — Построить матрицу ортографической проекции по заданному размеру куба: правая система координат, глубина пространства отсечения от 0 до 1.
- [`math\linear\ortho_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49705) — Построить матрицу ортографической проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\ortho_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49706) — Построить матрицу ортографической проекции: левая система координат, пространство отсечения [0, 1].
- [`math\linear\ortho_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49707) — Построить матрицу ортографической проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\ortho_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49708) — Построить матрицу ортографической проекции: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glmc_ortho`](../../docs/core_catalog/bindings/math.lm2#L48216)
- [`math\linear\glmc_ortho_aabb`](../../docs/core_catalog/bindings/math.lm2#L48217)
- [`math\linear\glmc_ortho_aabb_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48218)
- [`math\linear\glmc_ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48219)
- [`math\linear\glmc_ortho_aabb_p`](../../docs/core_catalog/bindings/math.lm2#L48220)
- [`math\linear\glmc_ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48221)
- [`math\linear\glmc_ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48222)
- [`math\linear\glmc_ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48223)
- [`math\linear\glmc_ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48224)
- [`math\linear\glmc_ortho_aabb_pz`](../../docs/core_catalog/bindings/math.lm2#L48225)
- [`math\linear\glmc_ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48226)
- [`math\linear\glmc_ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48227)
- [`math\linear\glmc_ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48228)
- [`math\linear\glmc_ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48229)
- [`math\linear\glmc_ortho_aabb_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48230)
- [`math\linear\glmc_ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48231)
- [`math\linear\glmc_ortho_default`](../../docs/core_catalog/bindings/math.lm2#L48232)
- [`math\linear\glmc_ortho_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48233)
- [`math\linear\glmc_ortho_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48234)
- [`math\linear\glmc_ortho_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48235)
- [`math\linear\glmc_ortho_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48236)
- [`math\linear\glmc_ortho_default_s`](../../docs/core_catalog/bindings/math.lm2#L48237)
- [`math\linear\glmc_ortho_default_s_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48238)
- [`math\linear\glmc_ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48239)
- [`math\linear\glmc_ortho_default_s_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48240)
- [`math\linear\glmc_ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48241)
- [`math\linear\glmc_ortho_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48242)
- [`math\linear\glmc_ortho_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48243)
- [`math\linear\glmc_ortho_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48244)
- [`math\linear\glmc_ortho_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48245)


<a id="family-decompose"></a>
### Параметры готового преобразования

| Аргументы | Назначение и использование |
| --- | --- |
| `proj` | Готовая матрица проекции 4 × 4, из которой извлекают параметры. |
| `nearZ`, `farZ`, `top`, `bottom`, `left`, `right`, `dest` | Выходные места для расстояний до плоскостей или массива параметров разложения. |
| `fovy` | Вертикальный угол обзора в радианах при вычислении размеров плоскостей. |

- [`math\linear\persp_aspect`](../../docs/core_catalog/bindings/math.lm2#L49714) — Получить соотношение сторон перспективной проекции.
- [`math\linear\persp_aspect_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49715) — Получить соотношение сторон перспективной проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\persp_aspect_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49716) — Получить соотношение сторон перспективной проекции: левая система координат, пространство отсечения [0, 1].
- [`math\linear\persp_aspect_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49717) — Получить соотношение сторон перспективной проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\persp_aspect_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49718) — Получить соотношение сторон перспективной проекции: правая система координат, пространство отсечения [0, 1].
- [`math\linear\persp_decomp`](../../docs/core_catalog/bindings/math.lm2#L49719) — Получить параметры усечённой пирамиды перспективной проекции.
- [`math\linear\persp_decomp_far`](../../docs/core_catalog/bindings/math.lm2#L49720) — Получить дальнюю границу перспективной проекции.
- [`math\linear\persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49721) — Получить дальнюю границу перспективной проекции в левой системе координат с диапазоном отсечения `[-1, 1]`.
- [`math\linear\persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49722) — Получить дальнюю границу перспективной проекции в левой системе координат с диапазоном отсечения `[0, 1]`.
- [`math\linear\persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49723) — Получить дальнюю границу перспективной проекции в правой системе координат с диапазоном отсечения `[-1, 1]`.
- [`math\linear\persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49724) — Получить дальнюю границу перспективной проекции в правой системе координат с диапазоном отсечения `[0, 1]`.
- [`math\linear\persp_decomp_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49725) — Получить параметры усечённой пирамиды перспективной проекции в левой системе координат с диапазоном отсечения `[-1, 1]`.
- [`math\linear\persp_decomp_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49726) — Получить параметры усечённой пирамиды перспективной проекции в левой системе координат с диапазоном отсечения `[0, 1]`.
- [`math\linear\persp_decomp_near`](../../docs/core_catalog/bindings/math.lm2#L49727) — Извлечь ближнюю границу перспективной проекции.
- [`math\linear\persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49728) — Извлечь ближнюю границу перспективной проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49729) — Извлечь ближнюю границу перспективной проекции с угловыми значениями: левая система координат, пространство отсечения [0, 1].
- [`math\linear\persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49730) — Извлечь ближнюю границу перспективной проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49731) — Извлечь ближнюю границу перспективной проекции с угловыми значениями: правая система координат, пространство отсечения [0, 1].
- [`math\linear\persp_decomp_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49732) — Получить параметры усечённой пирамиды перспективной проекции в правой системе координат с диапазоном отсечения `[-1, 1]`.
- [`math\linear\persp_decomp_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49733) — Получить параметры усечённой пирамиды перспективной проекции в правой системе координат с диапазоном отсечения `[0, 1]`.
- [`math\linear\persp_decomp_x`](../../docs/core_catalog/bindings/math.lm2#L49734) — Извлечь левую и правую границы перспективной проекции по оси x.
- [`math\linear\persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49735) — Получить левую и правую границы перспективной проекции вдоль оси X в левой системе координат с диапазоном отсечения `[-1, 1]`.
- [`math\linear\persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49736) — Получить левую и правую границы перспективной проекции вдоль оси X в режиме ZO.
- [`math\linear\persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49737) — Извлечь левую и правую границы перспективной проекции по оси x: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49738) — Получить левую и правую границы перспективной проекции вдоль оси X в режиме ZO.
- [`math\linear\persp_decomp_y`](../../docs/core_catalog/bindings/math.lm2#L49739) — Извлечь верхнюю и нижнюю границы перспективной проекции по оси y.
- [`math\linear\persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49740) — Извлечь верхнюю и нижнюю границы перспективной проекции по оси y: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49741) — Извлечь верхнюю и нижнюю границы перспективной проекции по оси y с угловыми значениями: левая система координат, пространство отсечения [0, 1].
- [`math\linear\persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49742) — Извлечь верхнюю и нижнюю границы перспективной проекции по оси y: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49743) — Извлечь верхнюю и нижнюю границы перспективной проекции по оси y с угловыми значениями: правая система координат, пространство отсечения [0, 1].
- [`math\linear\persp_decomp_z`](../../docs/core_catalog/bindings/math.lm2#L49744) — Извлечь ближнюю и дальнюю границы перспективной проекции по оси z.
- [`math\linear\persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49745) — Извлечь ближнюю и дальнюю границы перспективной проекции по оси z: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49746) — Извлечь ближнюю и дальнюю границы перспективной проекции по оси z с угловыми значениями: левая система координат, пространство отсечения [0, 1].
- [`math\linear\persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49747) — Извлечь ближнюю и дальнюю границы перспективной проекции по оси z: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49748) — Извлечь ближнюю и дальнюю границы перспективной проекции по оси z с угловыми значениями: правая система координат, пространство отсечения [0, 1].
- [`math\linear\persp_decompv`](../../docs/core_catalog/bindings/math.lm2#L49749) — Получить сразу все параметры усечённой пирамиды перспективной проекции.
- [`math\linear\persp_decompv_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49750) — Получить сразу все параметры усечённой пирамиды перспективной проекции в левой системе координат с диапазоном отсечения `[-1, 1]`.
- [`math\linear\persp_decompv_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49751) — Получить сразу все параметры усечённой пирамиды перспективной проекции в левой системе координат с диапазоном отсечения `[0, 1]`.
- [`math\linear\persp_decompv_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49752) — Получить сразу все параметры усечённой пирамиды перспективной проекции в правой системе координат с диапазоном отсечения `[-1, 1]`.
- [`math\linear\persp_decompv_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49753) — Получить сразу все параметры усечённой пирамиды перспективной проекции в правой системе координат с диапазоном отсечения `[0, 1]`.
- [`math\linear\persp_fovy`](../../docs/core_catalog/bindings/math.lm2#L49754) — Получить угол обзора по оси Y в радианах.
- [`math\linear\persp_fovy_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49755) — Получить угол обзора по оси Y в радианах: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\persp_fovy_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49756) — Получить угол обзора по оси Y в радианах: левая система координат, пространство отсечения [0, 1].
- [`math\linear\persp_fovy_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49757) — Получить угол обзора по оси Y в радианах: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\persp_fovy_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49758) — Получить угол обзора по оси Y в радианах: правая система координат, пространство отсечения [0, 1].
- [`math\linear\persp_sizes`](../../docs/core_catalog/bindings/math.lm2#L49764) — Получить размеры ближней и дальней плоскостей перспективной проекции.
- [`math\linear\persp_sizes_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49765) — Получить размеры ближней и дальней плоскостей перспективной проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\persp_sizes_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49766) — Получить размеры ближней и дальней плоскостей перспективной проекции: левая система координат, пространство отсечения [0, 1].
- [`math\linear\persp_sizes_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49767) — Получить размеры ближней и дальней плоскостей перспективной проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\persp_sizes_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49768) — Получить размеры ближней и дальней плоскостей перспективной проекции: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glmc_persp_aspect`](../../docs/core_catalog/bindings/math.lm2#L48249)
- [`math\linear\glmc_persp_aspect_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48250)
- [`math\linear\glmc_persp_aspect_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48251)
- [`math\linear\glmc_persp_aspect_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48252)
- [`math\linear\glmc_persp_aspect_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48253)
- [`math\linear\glmc_persp_decomp`](../../docs/core_catalog/bindings/math.lm2#L48254)
- [`math\linear\glmc_persp_decomp_far`](../../docs/core_catalog/bindings/math.lm2#L48255)
- [`math\linear\glmc_persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48256)
- [`math\linear\glmc_persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48257)
- [`math\linear\glmc_persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48258)
- [`math\linear\glmc_persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48259)
- [`math\linear\glmc_persp_decomp_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48260)
- [`math\linear\glmc_persp_decomp_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48261)
- [`math\linear\glmc_persp_decomp_near`](../../docs/core_catalog/bindings/math.lm2#L48262)
- [`math\linear\glmc_persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48263)
- [`math\linear\glmc_persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48264)
- [`math\linear\glmc_persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48265)
- [`math\linear\glmc_persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48266)
- [`math\linear\glmc_persp_decomp_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48267)
- [`math\linear\glmc_persp_decomp_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48268)
- [`math\linear\glmc_persp_decomp_x`](../../docs/core_catalog/bindings/math.lm2#L48269)
- [`math\linear\glmc_persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48270)
- [`math\linear\glmc_persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48271)
- [`math\linear\glmc_persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48272)
- [`math\linear\glmc_persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48273)
- [`math\linear\glmc_persp_decomp_y`](../../docs/core_catalog/bindings/math.lm2#L48274)
- [`math\linear\glmc_persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48275)
- [`math\linear\glmc_persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48276)
- [`math\linear\glmc_persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48277)
- [`math\linear\glmc_persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48278)
- [`math\linear\glmc_persp_decomp_z`](../../docs/core_catalog/bindings/math.lm2#L48279)
- [`math\linear\glmc_persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48280)
- [`math\linear\glmc_persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48281)
- [`math\linear\glmc_persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48282)
- [`math\linear\glmc_persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48283)
- [`math\linear\glmc_persp_decompv`](../../docs/core_catalog/bindings/math.lm2#L48284)
- [`math\linear\glmc_persp_decompv_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48285)
- [`math\linear\glmc_persp_decompv_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48286)
- [`math\linear\glmc_persp_decompv_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48287)
- [`math\linear\glmc_persp_decompv_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48288)
- [`math\linear\glmc_persp_fovy`](../../docs/core_catalog/bindings/math.lm2#L48289)
- [`math\linear\glmc_persp_fovy_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48290)
- [`math\linear\glmc_persp_fovy_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48291)
- [`math\linear\glmc_persp_fovy_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48292)
- [`math\linear\glmc_persp_fovy_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48293)
- [`math\linear\glmc_persp_sizes`](../../docs/core_catalog/bindings/math.lm2#L48299)
- [`math\linear\glmc_persp_sizes_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48300)
- [`math\linear\glmc_persp_sizes_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48301)
- [`math\linear\glmc_persp_sizes_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48302)
- [`math\linear\glmc_persp_sizes_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48303)


<a id="family-project"></a>
### Переход между координатами

| Аргументы | Назначение и использование |
| --- | --- |
| `pos`, `v` | Точка из трёх координат: объектные координаты для `project`, оконные — для `unproject`. |
| `m`, `invMat` | Матрица преобразования 4 × 4; `invMat` передаётся уже обращённой. |
| `vp` | Viewport `[x, y, width, height]`. |
| `dest` | Преобразованные координаты; `glms_*` возвращает их значением. |

- [`math\linear\project`](../../docs/core_catalog/bindings/math.lm2#L49802) — Преобразовать координаты объекта в оконные координаты.
- [`math\linear\project_no`](../../docs/core_catalog/bindings/math.lm2#L49803) — Преобразовать координаты объекта в оконные координаты.
- [`math\linear\project_z`](../../docs/core_catalog/bindings/math.lm2#L49804) — Преобразовать координату z объекта в оконные координаты.
- [`math\linear\project_z_no`](../../docs/core_catalog/bindings/math.lm2#L49805) — Преобразовать координату z объекта в оконные координаты.
- [`math\linear\project_z_zo`](../../docs/core_catalog/bindings/math.lm2#L49806) — Преобразовать координату z объекта в оконные координаты.
- [`math\linear\project_zo`](../../docs/core_catalog/bindings/math.lm2#L49807) — Преобразовать координаты объекта в оконные координаты.
- [`math\linear\unproject`](../../docs/core_catalog/bindings/math.lm2#L49931) — Преобразовать заданные координаты области просмотра в указанное пространство. Матрица должна содержать матрицу проекции.
- [`math\linear\unprojecti`](../../docs/core_catalog/bindings/math.lm2#L49932) — Преобразовать заданные координаты области просмотра в указанное пространство. Матрица должна содержать матрицу проекции.
- [`math\linear\unprojecti_no`](../../docs/core_catalog/bindings/math.lm2#L49933) — Преобразовать заданные координаты области просмотра в указанное пространство. Матрица должна содержать матрицу проекции.
- [`math\linear\unprojecti_zo`](../../docs/core_catalog/bindings/math.lm2#L49934) — Преобразовать заданные координаты области просмотра в указанное пространство. Матрица должна содержать матрицу проекции.
- [`math\linear\glmc_project`](../../docs/core_catalog/bindings/math.lm2#L48319)
- [`math\linear\glmc_project_no`](../../docs/core_catalog/bindings/math.lm2#L48320)
- [`math\linear\glmc_project_z`](../../docs/core_catalog/bindings/math.lm2#L48321)
- [`math\linear\glmc_project_z_no`](../../docs/core_catalog/bindings/math.lm2#L48322)
- [`math\linear\glmc_project_z_zo`](../../docs/core_catalog/bindings/math.lm2#L48323)
- [`math\linear\glmc_project_zo`](../../docs/core_catalog/bindings/math.lm2#L48324)
- [`math\linear\glmc_unproject`](../../docs/core_catalog/bindings/math.lm2#L48415)
- [`math\linear\glmc_unprojecti`](../../docs/core_catalog/bindings/math.lm2#L48416)
- [`math\linear\glmc_unprojecti_no`](../../docs/core_catalog/bindings/math.lm2#L48417)
- [`math\linear\glmc_unprojecti_zo`](../../docs/core_catalog/bindings/math.lm2#L48418)


[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
