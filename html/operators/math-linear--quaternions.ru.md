# Кватернионы

Кватернионы — библиотеки cglm, libfixmatrix и linmath.h.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Группа: `math\linear`.

Кватернион задаёт поворот и позволяет составлять повороты умножением. Порядок множителей определяет порядок преобразований. У cglm компоненты `versor` расположены как `(x, y, z, w)`; операции интерполяции используют собственные условия нормализации.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| linmath.h | [Справка](../../docs/core_catalog/bindings/base_linmath.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_linmath.lm3) | Компактные операции с векторами, матрицами и кватернионами типа float. |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/extras_cglm.lm3) | Векторы, матрицы, кватернионы и преобразования для графики. |
| libfixmatrix | [Справка](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3) | Небольшие матрицы, векторы и кватернионы на значениях libfixmath Q16.16. |

<a id="purpose-quaternions"></a>
## Кватернионы

Представление поворотов, композиция и интерполяция кватернионов.


<a id="family-project"></a>
### Переход между координатами

- `math\linear\glm_euler_xyz_quat` — Создать кватернион из углов вращения в порядке `x, y, z` — крен, тангаж, рыскание.
- `math\linear\glm_euler_xyz_quat_lh` — Создать кватернион из углов вращения в порядке `x, y, z` в левой системе координат — крен, тангаж, рыскание.
- `math\linear\glm_euler_xyz_quat_rh` — Создать кватернион из углов вращения в порядке `x, y, z` в правой системе координат — крен, тангаж, рыскание.
- `math\linear\glm_euler_xzy_quat` — Создать кватернион из углов вращения в порядке `x, z, y` — крен, рыскание, тангаж.
- `math\linear\glm_euler_xzy_quat_lh` — Создать кватернион из углов вращения в порядке `x, z, y` в левой системе координат — крен, рыскание, тангаж.
- `math\linear\glm_euler_xzy_quat_rh` — Создать кватернион из углов вращения в порядке `x, z, y` в правой системе координат — крен, рыскание, тангаж.
- `math\linear\glm_euler_yxz_quat` — Создать кватернион из углов вращения в порядке `y, x, z` — тангаж, крен, рыскание.
- `math\linear\glm_euler_yxz_quat_lh` — Создать кватернион из углов вращения в порядке `y, x, z` в левой системе координат — тангаж, крен, рыскание.
- `math\linear\glm_euler_yxz_quat_rh` — Создать кватернион из углов вращения в порядке `y, x, z` в правой системе координат — тангаж, крен, рыскание.
- `math\linear\glm_euler_yzx_quat` — Создать кватернион из углов вращения в порядке `y, z, x` — тангаж, рыскание, крен.
- `math\linear\glm_euler_yzx_quat_lh` — Создать кватернион из углов вращения в порядке `y, z, x` в левой системе координат — тангаж, рыскание, крен.
- `math\linear\glm_euler_yzx_quat_rh` — Создать кватернион из углов вращения в порядке `y, z, x` в правой системе координат — тангаж, рыскание, крен.
- `math\linear\glm_euler_zxy_quat` — Создать кватернион из углов вращения в порядке `z, x, y` — рыскание, крен, тангаж.
- `math\linear\glm_euler_zxy_quat_lh` — Создать кватернион из углов вращения в порядке `z, x, y` в левой системе координат — рыскание, крен, тангаж.
- `math\linear\glm_euler_zxy_quat_rh` — Создать кватернион из углов вращения в порядке `z, x, y` в правой системе координат — рыскание, крен, тангаж.
- `math\linear\glm_euler_zyx_quat` — Создать кватернион из углов вращения в порядке `z, y, x` — рыскание, тангаж, крен.
- `math\linear\glm_euler_zyx_quat_lh` — Создать кватернион из углов вращения в порядке `z, y, x` в левой системе координат — рыскание, тангаж, крен.
- `math\linear\glm_euler_zyx_quat_rh` — Создать кватернион из углов вращения в порядке `z, y, x` в правой системе координат — рыскание, тангаж, крен.
- `math\linear\glm_mat3_quat` — Преобразовать `mat3` в кватернион.
- `math\linear\glm_mat4_quat` — Преобразовать часть вращения `mat4` в кватернион.
- `math\linear\glm_quat_mat3` — Преобразовать кватернион в `mat3`.
- `math\linear\glm_quat_mat3t` — Преобразовать кватернион в транспонированную `mat3`.
- `math\linear\glm_quat_mat4` — Преобразовать кватернион в `mat4`.
- `math\linear\glm_quat_mat4t` — Преобразовать кватернион в транспонированную `mat4`.
- `math\linear\glmc_euler_xyz_quat`
- `math\linear\glmc_euler_xzy_quat`
- `math\linear\glmc_euler_yxz_quat`
- `math\linear\glmc_euler_yzx_quat`
- `math\linear\glmc_euler_zxy_quat`
- `math\linear\glmc_euler_zyx_quat`
- `math\linear\glmc_mat3_quat`
- `math\linear\glmc_mat4_quat`
- `math\linear\glmc_quat_mat3`
- `math\linear\glmc_quat_mat3t`
- `math\linear\glmc_quat_mat4`
- `math\linear\glmc_quat_mat4t`
- `math\linear\glms_euler_xyz_quat` — Создать кватернион из углов вращения в порядке `x, y, z` — крен, тангаж, рыскание.
- `math\linear\glms_euler_xyz_quat_lh` — Создать кватернион из углов вращения в порядке `x, y, z` в левой системе координат — крен, тангаж, рыскание.
- `math\linear\glms_euler_xyz_quat_rh` — Создать кватернион из углов вращения в порядке `x, y, z` в правой системе координат — крен, тангаж, рыскание.
- `math\linear\glms_euler_xzy_quat` — Создать кватернион из углов вращения в порядке `x, z, y` — крен, рыскание, тангаж.
- `math\linear\glms_euler_xzy_quat_lh` — Создать кватернион из углов вращения в порядке `x, z, y` в левой системе координат — крен, рыскание, тангаж.
- `math\linear\glms_euler_xzy_quat_rh` — Создать кватернион из углов вращения в порядке `x, z, y` в правой системе координат — крен, рыскание, тангаж.
- `math\linear\glms_euler_yxz_quat` — Создать кватернион из углов вращения в порядке `y, x, z` — тангаж, крен, рыскание.
- `math\linear\glms_euler_yxz_quat_lh` — Создать кватернион из углов вращения в порядке `y, x, z` в левой системе координат — тангаж, крен, рыскание.
- `math\linear\glms_euler_yxz_quat_rh` — Создать кватернион из углов вращения в порядке `y, x, z` в правой системе координат — тангаж, крен, рыскание.
- `math\linear\glms_euler_yzx_quat` — Создать кватернион из углов вращения в порядке `y, z, x` — тангаж, рыскание, крен.
- `math\linear\glms_euler_yzx_quat_lh` — Создать кватернион из углов вращения в порядке `y, z, x` в левой системе координат — тангаж, рыскание, крен.
- `math\linear\glms_euler_yzx_quat_rh` — Создать кватернион из углов вращения в порядке `y, z, x` в правой системе координат — тангаж, рыскание, крен.
- `math\linear\glms_euler_zxy_quat` — Создать кватернион из углов вращения в порядке `z, x, y` — рыскание, крен, тангаж.
- `math\linear\glms_euler_zxy_quat_lh` — Создать кватернион из углов вращения в порядке `z, x, y` в левой системе координат — рыскание, крен, тангаж.
- `math\linear\glms_euler_zxy_quat_rh` — Создать кватернион из углов вращения в порядке `z, x, y` в правой системе координат — рыскание, крен, тангаж.
- `math\linear\glms_euler_zyx_quat` — Создать кватернион из углов вращения в порядке `z, y, x` — рыскание, тангаж, крен.
- `math\linear\glms_euler_zyx_quat_lh` — Создать кватернион из углов вращения в порядке `z, y, x` в левой системе координат — рыскание, тангаж, крен.
- `math\linear\glms_euler_zyx_quat_rh` — Создать кватернион из углов вращения в порядке `z, y, x` в правой системе координат — рыскание, тангаж, крен.
- `math\linear\glms_mat3_quat`
- `math\linear\glms_mat4_quat`
- `math\linear\glms_quat_mat3`
- `math\linear\glms_quat_mat3t`
- `math\linear\glms_quat_mat4`
- `math\linear\glms_quat_mat4t`
- `math\linear\mat4x4_from_quat`
- `math\linear\mat4x4o_mul_quat`
- `math\linear\qf16_to_matrix`
- `math\linear\quat_from_mat4x4`


<a id="family-arithmetic"></a>
### Арифметика

- `math\linear\glm_quat` — Создать кватернион по отдельным компонентам оси.
- `math\linear\glm_quat_add` — Сложить кватернионы по компонентам и сохранить в `dest`.
- `math\linear\glm_quat_conjugate`
- `math\linear\glm_quat_dot` — Скалярное произведение двух кватернионов.
- `math\linear\glm_quat_imag` — Получить мнимую часть кватерниона.
- `math\linear\glm_quat_imaglen` — Получить длину мнимой части кватерниона.
- `math\linear\glm_quat_imagn` — Получить нормализованную мнимую часть кватерниона.
- `math\linear\glm_quat_inv` — Обратить ненулевой кватернион.
- `math\linear\glm_quat_mul` — Перемножить два кватерниона по правилу Гамильтона и записать результат в `dest`.
- `math\linear\glm_quat_norm` — Получить норму кватерниона.
- `math\linear\glm_quat_normalize`
- `math\linear\glm_quat_normalize_to` — Нормализовать кватернион и записать результат в `dest`.
- `math\linear\glm_quat_real` — Получить вещественную часть кватерниона.
- `math\linear\glm_quat_sub` — Покомпонентно вычесть два кватерниона и записать результат в `dest`.
- `math\linear\glm_quatv` — Создать кватернион по вектору оси.
- `math\linear\glm_versor_print`
- `math\linear\glmc_quat`
- `math\linear\glmc_quat_add`
- `math\linear\glmc_quat_conjugate`
- `math\linear\glmc_quat_dot`
- `math\linear\glmc_quat_imag`
- `math\linear\glmc_quat_imaglen`
- `math\linear\glmc_quat_imagn`
- `math\linear\glmc_quat_inv`
- `math\linear\glmc_quat_mul`
- `math\linear\glmc_quat_norm`
- `math\linear\glmc_quat_normalize`
- `math\linear\glmc_quat_normalize_to`
- `math\linear\glmc_quat_real`
- `math\linear\glmc_quat_sub`
- `math\linear\glmc_quatv`
- `math\linear\glmc_versor_print`
- `math\linear\glms_quat` — Создать кватернион по отдельным компонентам оси.
- `math\linear\glms_quat_`
- `math\linear\glms_quat_add`
- `math\linear\glms_quat_conjugate`
- `math\linear\glms_quat_dot`
- `math\linear\glms_quat_imaglen`
- `math\linear\glms_quat_imagn`
- `math\linear\glms_quat_inv`
- `math\linear\glms_quat_mul`
- `math\linear\glms_quat_norm`
- `math\linear\glms_quat_normalize`
- `math\linear\glms_quat_sub`
- `math\linear\glms_quatv` — Создать кватернион по вектору оси.
- `math\linear\glms_versor_print`
- `math\linear\qf16_add`
- `math\linear\qf16_avg`
- `math\linear\qf16_conj`
- `math\linear\qf16_div_s`
- `math\linear\qf16_dot`
- `math\linear\qf16_from_v3d`
- `math\linear\qf16_mul`
- `math\linear\qf16_mul_s`
- `math\linear\qf16_norm`
- `math\linear\qf16_normalize`
- `math\linear\qf16_pow`
- `math\linear\qf16_to_v3d`
- `math\linear\quat_conj`
- `math\linear\quat_mul`
- `math\linear\quat_mul_vec3`


<a id="family-rotation"></a>
### Поворот

- `math\linear\glm_quat_angle` — Получить угол кватерниона.
- `math\linear\glm_quat_axis`
- `math\linear\glm_quat_for` — Создать кватернион ориентации по направлению взгляда.
- `math\linear\glm_quat_forp` — Создать кватернион ориентации взгляда по исходной и целевой позициям.
- `math\linear\glm_quat_from_vecs` — Вычислить кватернион поворота вектора `A` в `B`.
- `math\linear\glm_quat_look` — Создать матрицу вида, используя кватернион для ориентации камеры.
- `math\linear\glm_quat_rotate` — Повернуть существующую матрицу преобразования кватернионом.
- `math\linear\glm_quat_rotate_at` — Повернуть существующую матрицу преобразования кватернионом вокруг опорной точки.
- `math\linear\glm_quat_rotate_atm` — Повернуть новую матрицу преобразования кватернионом вокруг опорной точки.
- `math\linear\glm_quat_rotatev` — Повернуть вектор кватернионом.
- `math\linear\glmc_quat_angle`
- `math\linear\glmc_quat_axis`
- `math\linear\glmc_quat_for`
- `math\linear\glmc_quat_forp`
- `math\linear\glmc_quat_from_vecs`
- `math\linear\glmc_quat_look`
- `math\linear\glmc_quat_rotate`
- `math\linear\glmc_quat_rotate_at`
- `math\linear\glmc_quat_rotate_atm`
- `math\linear\glmc_quat_rotatev`
- `math\linear\glms_quat_angle`
- `math\linear\glms_quat_axis`
- `math\linear\glms_quat_for`
- `math\linear\glms_quat_forp`
- `math\linear\glms_quat_from_vecs`
- `math\linear\glms_quat_look`
- `math\linear\glms_quat_rotate`
- `math\linear\glms_quat_rotate_at`
- `math\linear\glms_quat_rotate_atm`
- `math\linear\glms_quat_rotatev`
- `math\linear\qf16_from_axis_angle`
- `math\linear\qf16_rotate`
- `math\linear\quat_rotate`


<a id="family-construction"></a>
### Создание и представление

- `math\linear\glm_quat_copy` — Скопировать один кватернион в другой.
- `math\linear\glm_quat_identity` — Сделать указанный кватернион единичным.
- `math\linear\glm_quat_identity_array` — Заполнить массив кватернионов единичными кватернионами.
- `math\linear\glm_quat_init` — Инициализировать кватернион исходными значениями.
- `math\linear\glm_quat_make` — Создать кватернион из данных по указателю.
- `math\linear\glmc_quat_copy`
- `math\linear\glmc_quat_identity`
- `math\linear\glmc_quat_identity_array`
- `math\linear\glmc_quat_init`
- `math\linear\glmc_quat_make`
- `math\linear\glms_quat_identity`
- `math\linear\glms_quat_identity_array`
- `math\linear\glms_quat_init`
- `math\linear\glms_quat_make`
- `math\linear\quat_identity`


<a id="family-interpolate"></a>
### Интерполяция

- `math\linear\glm_quat_lerp` — Выполнить линейную интерполяцию LERP между двумя кватернионами.
- `math\linear\glm_quat_lerpc` — Выполнить линейную интерполяцию LERP между двумя кватернионами.
- `math\linear\glm_quat_nlerp` — Интерполировать два кватерниона по кратчайшему пути вращения нормализованной линейной интерполяцией NLERP.
- `math\linear\glm_quat_slerp` — Выполнить сферическую линейную интерполяцию SLERP между двумя кватернионами.
- `math\linear\glm_quat_slerp_longest` — Выполнить сферическую линейную интерполяцию SLERP между двумя кватернионами по длинному пути.
- `math\linear\glmc_quat_lerp`
- `math\linear\glmc_quat_lerpc`
- `math\linear\glmc_quat_nlerp`
- `math\linear\glmc_quat_slerp`
- `math\linear\glmc_quat_slerp_longest`
- `math\linear\glms_quat_lerp`
- `math\linear\glms_quat_lerpc`
- `math\linear\glms_quat_nlerp`
- `math\linear\glms_quat_slerp`
- `math\linear\glms_quat_slerp_longest`


[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
