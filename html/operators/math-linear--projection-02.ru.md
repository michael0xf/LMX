# Камеры и проекции — 2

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


<a id="family-view"></a>
### Положение камеры и матрица вида

| Аргументы | Назначение и использование |
| --- | --- |
| `eye`, `center` | Положение камеры и точка, на которую она смотрит: два вектора из трёх координат. |
| `dir`, `up` | Направление взгляда вместо целевой точки и направление вверх. |

- [`math\linear\glms_look_anyup_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48828) — Построить матрицу вида: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_look_anyup_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48829) — Построить матрицу вида: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_look_anyup_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48830) — Построить матрицу вида: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_look_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48831) — Построить матрицу вида: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_look_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48832) — Построить матрицу вида: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_look_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48833) — Построить матрицу вида: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_look_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48834) — Построить матрицу вида: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_lookat`](../../docs/core_catalog/bindings/math.lm2#L48835) — Построить матрицу вида.
- [`math\linear\glms_lookat_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48836) — Построить матрицу вида: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_lookat_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48837) — Построить матрицу вида: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_lookat_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48838) — Построить матрицу вида: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_lookat_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48839) — Построить матрицу вида: правая система координат, пространство отсечения [0, 1].


<a id="family-ortho"></a>
### Ортографическая проекция

| Аргументы | Назначение и использование |
| --- | --- |
| `left`, `right`, `bottom`, `top`, `nearZ`, `farZ` | Границы объёма проекции и расстояния до ближней/дальней плоскости. |
| `aspect` | Вертикальный угол обзора в радианах и отношение ширины к высоте. |
| `box`, `padding`, `size` | `box` содержит минимальный и максимальный углы AABB; `padding` расширяет границы. `size` задаёт размер объёма в формах `_default_s`. |

- [`math\linear\glms_ortho`](../../docs/core_catalog/bindings/math.lm2#L48948) — Построить матрицу ортографической проекции.
- [`math\linear\glms_ortho_aabb`](../../docs/core_catalog/bindings/math.lm2#L48949) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду.
- [`math\linear\glms_ortho_aabb_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48950) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_ortho_aabb_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48951) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_ortho_aabb_p`](../../docs/core_catalog/bindings/math.lm2#L48952) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду.
- [`math\linear\glms_ortho_aabb_p_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48953) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_ortho_aabb_p_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48954) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_ortho_aabb_p_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48955) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_ortho_aabb_p_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48956) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_ortho_aabb_pz`](../../docs/core_catalog/bindings/math.lm2#L48957) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду.
- [`math\linear\glms_ortho_aabb_pz_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48958) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_ortho_aabb_pz_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48959) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_ortho_aabb_pz_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48960) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_ortho_aabb_pz_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48961) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_ortho_aabb_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48962) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_ortho_aabb_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48963) — Построить матрицу ортографической проекции по ограничивающему параллелепипеду: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_ortho_default`](../../docs/core_catalog/bindings/math.lm2#L48964) — Построить единичную матрицу ортографической проекции.
- [`math\linear\glms_ortho_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48965) — Построить единичную матрицу ортографической проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_ortho_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48966) — Построить единичную матрицу ортографической проекции: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_ortho_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48967) — Построить единичную матрицу ортографической проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_ortho_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48968) — Построить единичную матрицу ортографической проекции: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_ortho_default_s`](../../docs/core_catalog/bindings/math.lm2#L48969) — Построить матрицу ортографической проекции по заданному размеру куба.
- [`math\linear\glms_ortho_default_s_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48970) — Построить матрицу ортографической проекции по заданному размеру куба: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_ortho_default_s_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48971) — Построить матрицу ортографической проекции по заданному размеру куба: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_ortho_default_s_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48972) — Построить матрицу ортографической проекции по заданному размеру куба: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_ortho_default_s_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48973) — Построить матрицу ортографической проекции по заданному размеру куба: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_ortho_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48974) — Построить матрицу ортографической проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_ortho_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48975) — Построить матрицу ортографической проекции: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_ortho_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48976) — Построить матрицу ортографической проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_ortho_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48977) — Построить матрицу ортографической проекции: правая система координат, пространство отсечения [0, 1].


<a id="family-decompose"></a>
### Параметры готового преобразования

| Аргументы | Назначение и использование |
| --- | --- |
| `proj` | Готовая матрица проекции 4 × 4, из которой извлекают параметры. |
| `nearZ`, `farZ`, `top`, `bottom`, `left`, `right`, `dest` | Выходные места для расстояний до плоскостей или массива параметров разложения. |
| `fovy` | Вертикальный угол обзора в радианах при вычислении размеров плоскостей. |

- [`math\linear\glms_persp_aspect`](../../docs/core_catalog/bindings/math.lm2#L48981) — Получить соотношение сторон перспективной проекции.
- [`math\linear\glms_persp_aspect_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48982) — Получить соотношение сторон перспективной проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_persp_aspect_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48983) — Получить соотношение сторон перспективной проекции: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_persp_aspect_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48984) — Получить соотношение сторон перспективной проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_persp_aspect_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48985) — Получить соотношение сторон перспективной проекции: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_persp_decomp`](../../docs/core_catalog/bindings/math.lm2#L48986) — Получить параметры усечённой пирамиды перспективной проекции.
- [`math\linear\glms_persp_decomp_far`](../../docs/core_catalog/bindings/math.lm2#L48987) — Получить дальнюю границу перспективной проекции.
- [`math\linear\glms_persp_decomp_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48988) — Получить дальнюю границу перспективной проекции в левой системе координат с диапазоном отсечения `[-1, 1]`.
- [`math\linear\glms_persp_decomp_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48989) — Получить дальнюю границу перспективной проекции в левой системе координат с диапазоном отсечения `[0, 1]`.
- [`math\linear\glms_persp_decomp_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48990) — Получить дальнюю границу перспективной проекции в правой системе координат с диапазоном отсечения `[-1, 1]`.
- [`math\linear\glms_persp_decomp_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48991) — Получить дальнюю границу перспективной проекции в правой системе координат с диапазоном отсечения `[0, 1]`.
- [`math\linear\glms_persp_decomp_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48992) — Получить параметры усечённой пирамиды перспективной проекции в левой системе координат с диапазоном отсечения `[-1, 1]`.
- [`math\linear\glms_persp_decomp_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48993) — Получить параметры усечённой пирамиды перспективной проекции в левой системе координат с диапазоном отсечения `[0, 1]`.
- [`math\linear\glms_persp_decomp_near`](../../docs/core_catalog/bindings/math.lm2#L48994) — Извлечь ближнюю границу перспективной проекции.
- [`math\linear\glms_persp_decomp_near_lh_no`](../../docs/core_catalog/bindings/math.lm2#L48995) — Извлечь ближнюю границу перспективной проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_persp_decomp_near_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L48996) — Извлечь ближнюю границу перспективной проекции: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_persp_decomp_near_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48997) — Извлечь ближнюю границу перспективной проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_persp_decomp_near_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L48998) — Извлечь ближнюю границу перспективной проекции: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_persp_decomp_rh_no`](../../docs/core_catalog/bindings/math.lm2#L48999) — Получить параметры усечённой пирамиды перспективной проекции в правой системе координат с диапазоном отсечения `[-1, 1]`.
- [`math\linear\glms_persp_decomp_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49000) — Получить параметры усечённой пирамиды перспективной проекции в правой системе координат с диапазоном отсечения `[0, 1]`.
- [`math\linear\glms_persp_decomp_x`](../../docs/core_catalog/bindings/math.lm2#L49001) — Извлечь левую и правую границы перспективной проекции по оси x.
- [`math\linear\glms_persp_decomp_x_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49002) — Получить левую и правую границы перспективной проекции вдоль оси X в левой системе координат с диапазоном отсечения `[-1, 1]`.
- [`math\linear\glms_persp_decomp_x_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49003) — Извлечь левую и правую границы перспективной проекции по оси x: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_persp_decomp_x_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49004) — Извлечь левую и правую границы перспективной проекции по оси x: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_persp_decomp_x_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49005) — Извлечь левую и правую границы перспективной проекции по оси x: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_persp_decomp_y`](../../docs/core_catalog/bindings/math.lm2#L49006) — Извлечь верхнюю и нижнюю границы перспективной проекции по оси y.
- [`math\linear\glms_persp_decomp_y_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49007) — Извлечь верхнюю и нижнюю границы перспективной проекции по оси y: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_persp_decomp_y_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49008) — Извлечь верхнюю и нижнюю границы перспективной проекции по оси y: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_persp_decomp_y_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49009) — Извлечь верхнюю и нижнюю границы перспективной проекции по оси y: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_persp_decomp_y_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49010) — Извлечь верхнюю и нижнюю границы перспективной проекции по оси y: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_persp_decomp_z`](../../docs/core_catalog/bindings/math.lm2#L49011) — Извлечь ближнюю и дальнюю границы перспективной проекции по оси z.
- [`math\linear\glms_persp_decomp_z_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49012) — Извлечь ближнюю и дальнюю границы перспективной проекции по оси z: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_persp_decomp_z_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49013) — Извлечь ближнюю и дальнюю границы перспективной проекции по оси z: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_persp_decomp_z_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49014) — Извлечь ближнюю и дальнюю границы перспективной проекции по оси z: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_persp_decomp_z_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49015) — Извлечь ближнюю и дальнюю границы перспективной проекции по оси z: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_persp_decompv`](../../docs/core_catalog/bindings/math.lm2#L49016) — Получить сразу все параметры усечённой пирамиды перспективной проекции.
- [`math\linear\glms_persp_decompv_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49017) — Получить сразу все параметры усечённой пирамиды перспективной проекции в левой системе координат с диапазоном отсечения `[-1, 1]`.
- [`math\linear\glms_persp_decompv_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49018) — Получить сразу все параметры усечённой пирамиды перспективной проекции в левой системе координат с диапазоном отсечения `[0, 1]`.
- [`math\linear\glms_persp_decompv_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49019) — Получить сразу все параметры усечённой пирамиды перспективной проекции в правой системе координат с диапазоном отсечения `[-1, 1]`.
- [`math\linear\glms_persp_decompv_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49020) — Получить сразу все параметры усечённой пирамиды перспективной проекции в правой системе координат с диапазоном отсечения `[0, 1]`.
- [`math\linear\glms_persp_fovy`](../../docs/core_catalog/bindings/math.lm2#L49021) — Получить угол обзора по оси Y в радианах.
- [`math\linear\glms_persp_fovy_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49022) — Получить угол обзора по оси Y в радианах: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_persp_fovy_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49023) — Получить угол обзора по оси Y в радианах: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_persp_fovy_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49024) — Получить угол обзора по оси Y в радианах: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_persp_fovy_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49025) — Получить угол обзора по оси Y в радианах: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_persp_sizes`](../../docs/core_catalog/bindings/math.lm2#L49031) — Получить размеры ближней и дальней плоскостей перспективной проекции.
- [`math\linear\glms_persp_sizes_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49032) — Получить размеры ближней и дальней плоскостей перспективной проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_persp_sizes_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49033) — Получить размеры ближней и дальней плоскостей перспективной проекции: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_persp_sizes_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49034) — Получить размеры ближней и дальней плоскостей перспективной проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_persp_sizes_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49035) — Получить размеры ближней и дальней плоскостей перспективной проекции: правая система координат, пространство отсечения [0, 1].


<a id="family-perspective"></a>
### Перспективная проекция

| Аргументы | Назначение и использование |
| --- | --- |
| `nearZ`, `farZ` | Границы объёма проекции и расстояния до ближней/дальней плоскости. |
| `fovy`, `aspect` | Вертикальный угол обзора в радианах и отношение ширины к высоте. |
| `proj`, `deltaFar` | Готовая матрица проекции и изменение расстояния до дальней плоскости в `persp_move_far`. |

- [`math\linear\glms_persp_move_far`](../../docs/core_catalog/bindings/math.lm2#L49026) — Увеличить дальнюю границу матрицы перспективной проекции.
- [`math\linear\glms_persp_move_far_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49027) — Увеличить дальнюю границу матрицы перспективной проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_persp_move_far_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49028) — Увеличить дальнюю границу матрицы перспективной проекции: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_persp_move_far_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49029) — Увеличить дальнюю границу матрицы перспективной проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_persp_move_far_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49030) — Увеличить дальнюю границу матрицы перспективной проекции: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_perspective`](../../docs/core_catalog/bindings/math.lm2#L49036) — Построить матрицу перспективной проекции.
- [`math\linear\glms_perspective_default`](../../docs/core_catalog/bindings/math.lm2#L49037) — Построить матрицу перспективной проекции с ближней и дальней границами и углом по умолчанию.
- [`math\linear\glms_perspective_default_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49038) — Построить матрицу перспективной проекции с ближней и дальней границами и углом по умолчанию: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_perspective_default_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49039) — Построить матрицу перспективной проекции с ближней и дальней границами и углом по умолчанию: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_perspective_default_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49040) — Построить матрицу перспективной проекции с ближней и дальней границами и углом по умолчанию: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_perspective_default_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49041) — Построить матрицу перспективной проекции с ближней и дальней границами и углом по умолчанию: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_perspective_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49042) — Построить матрицу перспективной проекции: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_perspective_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49043) — Построить матрицу перспективной проекции: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_perspective_resize`](../../docs/core_catalog/bindings/math.lm2#L49044) — Изменить матрицу перспективной проекции по соотношению сторон `width / height`, например при изменении размера окна или области просмотра.
- [`math\linear\glms_perspective_resize_lh_no`](../../docs/core_catalog/bindings/math.lm2#L49045) — Изменить матрицу перспективной проекции по `width / height`: левая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_perspective_resize_lh_zo`](../../docs/core_catalog/bindings/math.lm2#L49046) — Изменить матрицу перспективной проекции по `width / height`: левая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_perspective_resize_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49047) — Изменить матрицу перспективной проекции по `width / height`: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_perspective_resize_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49048) — Изменить матрицу перспективной проекции по `width / height`: правая система координат, пространство отсечения [0, 1].
- [`math\linear\glms_perspective_rh_no`](../../docs/core_catalog/bindings/math.lm2#L49049) — Построить матрицу перспективной проекции: правая система координат, пространство отсечения [-1, 1].
- [`math\linear\glms_perspective_rh_zo`](../../docs/core_catalog/bindings/math.lm2#L49050) — Построить матрицу перспективной проекции: правая система координат, пространство отсечения [0, 1].


<a id="family-project"></a>
### Переход между координатами

| Аргументы | Назначение и использование |
| --- | --- |
| `pos`, `v` | Точка из трёх координат: объектные координаты для `project`, оконные — для `unproject`. |
| `m`, `invMat` | Матрица преобразования 4 × 4; `invMat` передаётся уже обращённой. |
| `vp` | Viewport `[x, y, width, height]`. |

- [`math\linear\glms_project`](../../docs/core_catalog/bindings/math.lm2#L49053) — Преобразовать координаты объекта в оконные координаты.
- [`math\linear\glms_project_no`](../../docs/core_catalog/bindings/math.lm2#L49054) — Преобразовать координаты объекта в оконные координаты.
- [`math\linear\glms_project_z`](../../docs/core_catalog/bindings/math.lm2#L49055) — Преобразовать координату z объекта в оконные координаты.
- [`math\linear\glms_project_z_no`](../../docs/core_catalog/bindings/math.lm2#L49056) — Преобразовать координату z объекта в оконные координаты.
- [`math\linear\glms_project_z_zo`](../../docs/core_catalog/bindings/math.lm2#L49057) — Преобразовать координату z объекта в оконные координаты.
- [`math\linear\glms_project_zo`](../../docs/core_catalog/bindings/math.lm2#L49058) — Преобразовать координаты объекта в оконные координаты.
- [`math\linear\glms_unproject`](../../docs/core_catalog/bindings/math.lm2#L49142) — Преобразовать заданные координаты области просмотра в указанное пространство. Матрица должна содержать матрицу проекции.
- [`math\linear\glms_unprojecti`](../../docs/core_catalog/bindings/math.lm2#L49143) — Преобразовать заданные координаты области просмотра в указанное пространство. Матрица должна содержать матрицу проекции.
- [`math\linear\glms_unprojecti_no`](../../docs/core_catalog/bindings/math.lm2#L49144) — Преобразовать заданные координаты области просмотра в указанное пространство. Матрица должна содержать матрицу проекции.
- [`math\linear\glms_unprojecti_zo`](../../docs/core_catalog/bindings/math.lm2#L49145) — Преобразовать заданные координаты области просмотра в указанное пространство. Матрица должна содержать матрицу проекции.


[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
