# Камеры и проекции — 2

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


<a id="family-view"></a>
### Положение камеры и матрица вида

| Аргументы | Назначение и использование |
| --- | --- |
| `eye`, `center` | Положение камеры и точка, на которую она смотрит: два вектора из трёх координат. |
| `dir`, `up` | Направление взгляда вместо целевой точки и направление вверх. |

- [`math\linear\glms_look_anyup_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44574) — Построить матрицу вида: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_look_anyup_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44587) — Построить матрицу вида: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_look_anyup_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44600) — Построить матрицу вида: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_look_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44613) — Построить матрицу вида: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_look_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44627) — Построить матрицу вида: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_look_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44641) — Построить матрицу вида: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_look_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44655) — Построить матрицу вида: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_lookat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44669) — Построить матрицу вида.
- [`math\linear\glms_lookat_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44683) — Построить матрицу вида: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_lookat_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44697) — Построить матрицу вида: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_lookat_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44711) — Построить матрицу вида: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_lookat_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44725) — Построить матрицу вида: правая система координат, пространство отсечения [0, 1].


<a id="family-ortho"></a>
### Ортографическая проекция

| Аргументы | Назначение и использование |
| --- | --- |
| `left`, `right`, `bottom`, `top`, `nearZ`, `farZ` | Границы объёма проекции и расстояния до ближней/дальней плоскости. |
| `aspect` | Вертикальный угол обзора в радианах и отношение ширины к высоте. |
| `box`, `padding`, `size` | `box` содержит минимальный и максимальный углы AABB; `padding` расширяет границы. `size` задаёт размер объёма в формах `_default_s`. |

- [`math\linear\glms_ortho`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46088) — Построить матрицу ортографической проекции.
- [`math\linear\glms_ortho_aabb`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46105) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду.
- [`math\linear\glms_ortho_aabb_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46117) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46129) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_ortho_aabb_p`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46141) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду.
- [`math\linear\glms_ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46154) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46167) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46180) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46193) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_ortho_aabb_pz`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46206) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду.
- [`math\linear\glms_ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46219) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46232) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46245) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46258) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_ortho_aabb_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46271) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46283) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_ortho_default`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46295) — Построить единичную матрицу ортографической проекции.
- [`math\linear\glms_ortho_default_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46307) — Построить единичную матрицу ортографической проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_ortho_default_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46319) — Построить единичную матрицу ортографической проекции: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_ortho_default_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46331) — Построить единичную матрицу ортографической проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_ortho_default_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46343) — Построить единичную матрицу ортографической проекции: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_ortho_default_s`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46355) — Построить матрицу ортографической проекции по заданному размеру куба.
- [`math\linear\glms_ortho_default_s_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46368) — Построить матрицу ортографической проекции по заданному размеру куба: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46381) — Построить матрицу ортографической проекции по заданному размеру куба: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_ortho_default_s_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46394) — Построить матрицу ортографической проекции по заданному размеру куба: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46407) — Построить матрицу ортографической проекции по заданному размеру куба: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_ortho_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46420) — Построить матрицу ортографической проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_ortho_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46437) — Построить матрицу ортографической проекции: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_ortho_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46454) — Построить матрицу ортографической проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_ortho_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46471) — Построить матрицу ортографической проекции: правая система координат, пространство отсечения [0, 1].


<a id="family-decompose"></a>
### Параметры готового преобразования

| Аргументы | Назначение и использование |
| --- | --- |
| `proj` | Готовая матрица проекции 4 × 4, из которой извлекают параметры. |
| `nearZ`, `farZ`, `top`, `bottom`, `left`, `right`, `dest` | Выходные места для расстояний до плоскостей или массива параметров разложения. |
| `fovy` | Вертикальный угол обзора в радианах при вычислении размеров плоскостей. |

- [`math\linear\glms_persp_aspect`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46524) — Получить соотношение сторон перспективной проекции.
- [`math\linear\glms_persp_aspect_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46536) — Получить соотношение сторон перспективной проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_persp_aspect_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46548) — Получить соотношение сторон перспективной проекции: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_persp_aspect_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46560) — Получить соотношение сторон перспективной проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_persp_aspect_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46572) — Получить соотношение сторон перспективной проекции: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_persp_decomp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46584) — Получить параметры усечённой пирамиды перспективной проекции.
- [`math\linear\glms_persp_decomp_far`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46602) — Получить дальнюю границу перспективной проекции.
- [`math\linear\glms_persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46615) — Получить дальнюю границу перспективной проекции в левой системе координат с диапазоном отсечения `[-1, 1]`.
- [`math\linear\glms_persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46628) — Получить дальнюю границу перспективной проекции в левой системе координат с диапазоном отсечения `[0, 1]`.
- [`math\linear\glms_persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46641) — Получить дальнюю границу перспективной проекции в правой системе координат с диапазоном отсечения `[-1, 1]`.
- [`math\linear\glms_persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46654) — Получить дальнюю границу перспективной проекции в правой системе координат с диапазоном отсечения `[0, 1]`.
- [`math\linear\glms_persp_decomp_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46667) — Получить параметры усечённой пирамиды перспективной проекции в левой системе координат с диапазоном отсечения `[-1, 1]`.
- [`math\linear\glms_persp_decomp_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46685) — Получить параметры усечённой пирамиды перспективной проекции в левой системе координат с диапазоном отсечения `[0, 1]`.
- [`math\linear\glms_persp_decomp_near`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46703) — Извлечь ближнюю границу перспективной проекции.
- [`math\linear\glms_persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46716) — Извлечь ближнюю границу перспективной проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46729) — Извлечь ближнюю границу перспективной проекции: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46742) — Извлечь ближнюю границу перспективной проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46755) — Извлечь ближнюю границу перспективной проекции: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_persp_decomp_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46768) — Получить параметры усечённой пирамиды перспективной проекции в правой системе координат с диапазоном отсечения `[-1, 1]`.
- [`math\linear\glms_persp_decomp_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46786) — Получить параметры усечённой пирамиды перспективной проекции в правой системе координат с диапазоном отсечения `[0, 1]`.
- [`math\linear\glms_persp_decomp_x`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46804) — Извлечь левую и правую границы перспективной проекции по оси x.
- [`math\linear\glms_persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46818) — Получить левую и правую границы перспективной проекции вдоль оси X в левой системе координат с диапазоном отсечения `[-1, 1]`.
- [`math\linear\glms_persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46832) — Извлечь левую и правую границы перспективной проекции по оси x: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46846) — Извлечь левую и правую границы перспективной проекции по оси x: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46860) — Извлечь левую и правую границы перспективной проекции по оси x: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_persp_decomp_y`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46874) — Извлечь верхнюю и нижнюю границы перспективной проекции по оси y.
- [`math\linear\glms_persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46888) — Извлечь верхнюю и нижнюю границы перспективной проекции по оси y: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46902) — Извлечь верхнюю и нижнюю границы перспективной проекции по оси y: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46916) — Извлечь верхнюю и нижнюю границы перспективной проекции по оси y: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46930) — Извлечь верхнюю и нижнюю границы перспективной проекции по оси y: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_persp_decomp_z`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46944) — Извлечь ближнюю и дальнюю границы перспективной проекции по оси z.
- [`math\linear\glms_persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46958) — Извлечь ближнюю и дальнюю границы перспективной проекции по оси z: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46972) — Извлечь ближнюю и дальнюю границы перспективной проекции по оси z: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46986) — Извлечь ближнюю и дальнюю границы перспективной проекции по оси z: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47000) — Извлечь ближнюю и дальнюю границы перспективной проекции по оси z: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_persp_decompv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47014) — Получить сразу все параметры усечённой пирамиды перспективной проекции.
- [`math\linear\glms_persp_decompv_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47027) — Получить сразу все параметры усечённой пирамиды перспективной проекции в левой системе координат с диапазоном отсечения `[-1, 1]`.
- [`math\linear\glms_persp_decompv_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47040) — Получить сразу все параметры усечённой пирамиды перспективной проекции в левой системе координат с диапазоном отсечения `[0, 1]`.
- [`math\linear\glms_persp_decompv_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47053) — Получить сразу все параметры усечённой пирамиды перспективной проекции в правой системе координат с диапазоном отсечения `[-1, 1]`.
- [`math\linear\glms_persp_decompv_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47066) — Получить сразу все параметры усечённой пирамиды перспективной проекции в правой системе координат с диапазоном отсечения `[0, 1]`.
- [`math\linear\glms_persp_fovy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47079) — Получить угол обзора по оси Y в радианах.
- [`math\linear\glms_persp_fovy_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47091) — Получить угол обзора по оси Y в радианах: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_persp_fovy_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47103) — Получить угол обзора по оси Y в радианах: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_persp_fovy_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47115) — Получить угол обзора по оси Y в радианах: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_persp_fovy_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47127) — Получить угол обзора по оси Y в радианах: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_persp_sizes`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47204) — Получить размеры ближней и дальней плоскостей перспективной проекции.
- [`math\linear\glms_persp_sizes_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47217) — Получить размеры ближней и дальней плоскостей перспективной проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_persp_sizes_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47230) — Получить размеры ближней и дальней плоскостей перспективной проекции: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_persp_sizes_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47243) — Получить размеры ближней и дальней плоскостей перспективной проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_persp_sizes_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47256) — Получить размеры ближней и дальней плоскостей перспективной проекции: правая система координат, пространство отсечения [0, 1].


<a id="family-perspective"></a>
### Перспективная проекция

| Аргументы | Назначение и использование |
| --- | --- |
| `nearZ`, `farZ` | Границы объёма проекции и расстояния до ближней/дальней плоскости. |
| `fovy`, `aspect` | Вертикальный угол обзора в радианах и отношение ширины к высоте. |
| `proj`, `deltaFar` | Готовая матрица проекции и изменение расстояния до дальней плоскости в `persp_move_far`. |

- [`math\linear\glms_persp_move_far`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47139) — Увеличить дальнюю границу матрицы перспективной проекции.
- [`math\linear\glms_persp_move_far_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47152) — Увеличить дальнюю границу матрицы перспективной проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_persp_move_far_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47165) — Увеличить дальнюю границу матрицы перспективной проекции: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_persp_move_far_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47178) — Увеличить дальнюю границу матрицы перспективной проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_persp_move_far_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47191) — Увеличить дальнюю границу матрицы перспективной проекции: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_perspective`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47269) — Построить матрицу перспективной проекции.
- [`math\linear\glms_perspective_default`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47284) — Построить матрицу перспективной проекции с ближней и дальней границами и углом по умолчанию.
- [`math\linear\glms_perspective_default_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47296) — Построить матрицу перспективной проекции с ближней и дальней границами и углом по умолчанию: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_perspective_default_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47308) — Построить матрицу перспективной проекции с ближней и дальней границами и углом по умолчанию: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_perspective_default_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47320) — Построить матрицу перспективной проекции с ближней и дальней границами и углом по умолчанию: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_perspective_default_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47332) — Построить матрицу перспективной проекции с ближней и дальней границами и углом по умолчанию: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_perspective_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47344) — Построить матрицу перспективной проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_perspective_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47359) — Построить матрицу перспективной проекции: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_perspective_resize`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47374) — Изменить матрицу перспективной проекции по соотношению сторон `width / height`, например при изменении размера окна или области просмотра.
- [`math\linear\glms_perspective_resize_lh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47387) — Изменить матрицу перспективной проекции по `width / height`: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_perspective_resize_lh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47400) — Изменить матрицу перспективной проекции по `width / height`: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_perspective_resize_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47413) — Изменить матрицу перспективной проекции по `width / height`: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_perspective_resize_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47426) — Изменить матрицу перспективной проекции по `width / height`: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_perspective_rh_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47439) — Построить матрицу перспективной проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_perspective_rh_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47454) — Построить матрицу перспективной проекции: правая система координат, пространство отсечения [0, 1].


<a id="family-project"></a>
### Переход между координатами

| Аргументы | Назначение и использование |
| --- | --- |
| `pos`, `v` | Точка из трёх координат: объектные координаты для `project`, оконные — для `unproject`. |
| `m`, `invMat` | Матрица преобразования 4 × 4; `invMat` передаётся уже обращённой. |
| `vp` | Viewport `[x, y, width, height]`. |

- [`math\linear\glms_project`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47495) — Преобразовать координаты объекта в оконные координаты.
- [`math\linear\glms_project_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47509) — Преобразовать координаты объекта в оконные координаты.
- [`math\linear\glms_project_z`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47523) — Преобразовать координату z объекта в оконные координаты.
- [`math\linear\glms_project_z_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47536) — Преобразовать координату z объекта в оконные координаты.
- [`math\linear\glms_project_z_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47549) — Преобразовать координату z объекта в оконные координаты.
- [`math\linear\glms_project_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47562) — Преобразовать координаты объекта в оконные координаты.
- [`math\linear\glms_unproject`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48660) — Преобразовать заданные координаты области просмотра в указанное пространство. Матрица должна содержать матрицу проекции.
- [`math\linear\glms_unprojecti`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48674) — Преобразовать заданные координаты области просмотра в указанное пространство. Матрица должна содержать матрицу проекции.
- [`math\linear\glms_unprojecti_no`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48688) — Преобразовать заданные координаты области просмотра в указанное пространство. Матрица должна содержать матрицу проекции.
- [`math\linear\glms_unprojecti_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48702) — Преобразовать заданные координаты области просмотра в указанное пространство. Матрица должна содержать матрицу проекции.


[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
