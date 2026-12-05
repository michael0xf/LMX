# Кватернионы

Кватернионы — библиотеки cglm, libfixmatrix и linmath.h.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Группа: `math\linear`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| linmath.h | [Справка](../../docs/core_catalog/bindings/base_linmath.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_linmath.lm3) | [Каталог](../../docs/core_catalog/catalog/base_linmath.lmx) |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/extras_cglm.lm3) | [Каталог](../../docs/core_catalog/catalog/extras_cglm.lmx) |
| libfixmatrix | [Справка](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3) | [Каталог](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx) |

<a id="purpose-quaternions"></a>
## Кватернионы

Представление поворотов, композиция и интерполяция кватернионов.

- [`math\linear\glm_euler_xyz_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L388) — Создать кватернион из углов вращения в порядке `x, y, z` — крен, тангаж, рыскание.
- [`math\linear\glm_euler_xyz_quat_lh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L389) — Создать кватернион из углов вращения в порядке `x, y, z` в левой системе координат — крен, тангаж, рыскание.
- [`math\linear\glm_euler_xyz_quat_rh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L390) — Создать кватернион из углов вращения в порядке `x, y, z` в правой системе координат — крен, тангаж, рыскание.
- [`math\linear\glm_euler_xzy_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L392) — Создать кватернион из углов вращения в порядке `x, z, y` — крен, рыскание, тангаж.
- [`math\linear\glm_euler_xzy_quat_lh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L393) — Создать кватернион из углов вращения в порядке `x, z, y` в левой системе координат — крен, рыскание, тангаж.
- [`math\linear\glm_euler_xzy_quat_rh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L394) — Создать кватернион из углов вращения в порядке `x, z, y` в правой системе координат — крен, рыскание, тангаж.
- [`math\linear\glm_euler_yxz_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L396) — Создать кватернион из углов вращения в порядке `y, x, z` — тангаж, крен, рыскание.
- [`math\linear\glm_euler_yxz_quat_lh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L397) — Создать кватернион из углов вращения в порядке `y, x, z` в левой системе координат — тангаж, крен, рыскание.
- [`math\linear\glm_euler_yxz_quat_rh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L398) — Создать кватернион из углов вращения в порядке `y, x, z` в правой системе координат — тангаж, крен, рыскание.
- [`math\linear\glm_euler_yzx_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L400) — Создать кватернион из углов вращения в порядке `y, z, x` — тангаж, рыскание, крен.
- [`math\linear\glm_euler_yzx_quat_lh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L401) — Создать кватернион из углов вращения в порядке `y, z, x` в левой системе координат — тангаж, рыскание, крен.
- [`math\linear\glm_euler_yzx_quat_rh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L402) — Создать кватернион из углов вращения в порядке `y, z, x` в правой системе координат — тангаж, рыскание, крен.
- [`math\linear\glm_euler_zxy_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L404) — Создать кватернион из углов вращения в порядке `z, x, y` — рыскание, крен, тангаж.
- [`math\linear\glm_euler_zxy_quat_lh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L405) — Создать кватернион из углов вращения в порядке `z, x, y` в левой системе координат — рыскание, крен, тангаж.
- [`math\linear\glm_euler_zxy_quat_rh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L406) — Создать кватернион из углов вращения в порядке `z, x, y` в правой системе координат — рыскание, крен, тангаж.
- [`math\linear\glm_euler_zyx_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L408) — Создать кватернион из углов вращения в порядке `z, y, x` — рыскание, тангаж, крен.
- [`math\linear\glm_euler_zyx_quat_lh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L409) — Создать кватернион из углов вращения в порядке `z, y, x` в левой системе координат — рыскание, тангаж, крен.
- [`math\linear\glm_euler_zyx_quat_rh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L410) — Создать кватернион из углов вращения в порядке `z, y, x` в правой системе координат — рыскание, тангаж, крен.
- [`math\linear\glm_mat3_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L624) — Преобразовать `mat3` в кватернион.
- [`math\linear\glm_mat4_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L684) — Преобразовать часть вращения `mat4` в кватернион.
- [`math\linear\glm_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L857) — Создать кватернион по отдельным компонентам оси.
- [`math\linear\glm_quat_add`](../../docs/core_catalog/catalog/extras_cglm.lmx#L858) — Сложить кватернионы по компонентам и сохранить в `dest`.
- [`math\linear\glm_quat_angle`](../../docs/core_catalog/catalog/extras_cglm.lmx#L859) — Получить угол кватерниона.
- [`math\linear\glm_quat_axis`](../../docs/core_catalog/catalog/extras_cglm.lmx#L860)
- [`math\linear\glm_quat_conjugate`](../../docs/core_catalog/catalog/extras_cglm.lmx#L861)
- [`math\linear\glm_quat_copy`](../../docs/core_catalog/catalog/extras_cglm.lmx#L862) — Скопировать один кватернион в другой.
- [`math\linear\glm_quat_dot`](../../docs/core_catalog/catalog/extras_cglm.lmx#L863) — Скалярное произведение двух кватернионов.
- [`math\linear\glm_quat_for`](../../docs/core_catalog/catalog/extras_cglm.lmx#L864) — Создать кватернион ориентации по направлению взгляда.
- [`math\linear\glm_quat_forp`](../../docs/core_catalog/catalog/extras_cglm.lmx#L865) — Создать кватернион ориентации взгляда по исходной и целевой позициям.
- [`math\linear\glm_quat_from_vecs`](../../docs/core_catalog/catalog/extras_cglm.lmx#L866) — Вычислить кватернион поворота вектора `A` в `B`.
- [`math\linear\glm_quat_identity`](../../docs/core_catalog/catalog/extras_cglm.lmx#L867) — Сделать указанный кватернион единичным.
- [`math\linear\glm_quat_identity_array`](../../docs/core_catalog/catalog/extras_cglm.lmx#L868) — Заполнить массив кватернионов единичными кватернионами.
- [`math\linear\glm_quat_imag`](../../docs/core_catalog/catalog/extras_cglm.lmx#L869) — Получить мнимую часть кватерниона.
- [`math\linear\glm_quat_imaglen`](../../docs/core_catalog/catalog/extras_cglm.lmx#L870) — Получить длину мнимой части кватерниона.
- [`math\linear\glm_quat_imagn`](../../docs/core_catalog/catalog/extras_cglm.lmx#L871) — Получить нормализованную мнимую часть кватерниона.
- [`math\linear\glm_quat_init`](../../docs/core_catalog/catalog/extras_cglm.lmx#L872) — Инициализировать кватернион исходными значениями.
- [`math\linear\glm_quat_inv`](../../docs/core_catalog/catalog/extras_cglm.lmx#L873) — Обратить ненулевой кватернион.
- [`math\linear\glm_quat_lerp`](../../docs/core_catalog/catalog/extras_cglm.lmx#L874) — Выполнить линейную интерполяцию LERP между двумя кватернионами.
- [`math\linear\glm_quat_lerpc`](../../docs/core_catalog/catalog/extras_cglm.lmx#L875) — Выполнить линейную интерполяцию LERP между двумя кватернионами.
- [`math\linear\glm_quat_look`](../../docs/core_catalog/catalog/extras_cglm.lmx#L876) — Создать матрицу вида, используя кватернион для ориентации камеры.
- [`math\linear\glm_quat_make`](../../docs/core_catalog/catalog/extras_cglm.lmx#L877) — Создать кватернион из данных по указателю.
- [`math\linear\glm_quat_mat3`](../../docs/core_catalog/catalog/extras_cglm.lmx#L878) — Преобразовать кватернион в `mat3`.
- [`math\linear\glm_quat_mat3t`](../../docs/core_catalog/catalog/extras_cglm.lmx#L879) — Преобразовать кватернион в транспонированную `mat3`.
- [`math\linear\glm_quat_mat4`](../../docs/core_catalog/catalog/extras_cglm.lmx#L880) — Преобразовать кватернион в `mat4`.
- [`math\linear\glm_quat_mat4t`](../../docs/core_catalog/catalog/extras_cglm.lmx#L881) — Преобразовать кватернион в транспонированную `mat4`.
- [`math\linear\glm_quat_mul`](../../docs/core_catalog/catalog/extras_cglm.lmx#L882) — Перемножить два кватерниона по правилу Гамильтона и записать результат в `dest`.
- [`math\linear\glm_quat_nlerp`](../../docs/core_catalog/catalog/extras_cglm.lmx#L886) — Интерполировать два кватерниона по кратчайшему пути вращения нормализованной линейной интерполяцией NLERP.
- [`math\linear\glm_quat_norm`](../../docs/core_catalog/catalog/extras_cglm.lmx#L887) — Получить норму кватерниона.
- [`math\linear\glm_quat_normalize`](../../docs/core_catalog/catalog/extras_cglm.lmx#L888)
- [`math\linear\glm_quat_normalize_to`](../../docs/core_catalog/catalog/extras_cglm.lmx#L889) — Нормализовать кватернион и записать результат в `dest`.
- [`math\linear\glm_quat_real`](../../docs/core_catalog/catalog/extras_cglm.lmx#L890) — Получить вещественную часть кватерниона.
- [`math\linear\glm_quat_rotate`](../../docs/core_catalog/catalog/extras_cglm.lmx#L891) — Повернуть существующую матрицу преобразования кватернионом.
- [`math\linear\glm_quat_rotate_at`](../../docs/core_catalog/catalog/extras_cglm.lmx#L892) — Повернуть существующую матрицу преобразования кватернионом вокруг опорной точки.
- [`math\linear\glm_quat_rotate_atm`](../../docs/core_catalog/catalog/extras_cglm.lmx#L893) — Повернуть новую матрицу преобразования кватернионом вокруг опорной точки.
- [`math\linear\glm_quat_rotatev`](../../docs/core_catalog/catalog/extras_cglm.lmx#L894) — Повернуть вектор кватернионом.
- [`math\linear\glm_quat_slerp`](../../docs/core_catalog/catalog/extras_cglm.lmx#L895) — Выполнить сферическую линейную интерполяцию SLERP между двумя кватернионами.
- [`math\linear\glm_quat_slerp_longest`](../../docs/core_catalog/catalog/extras_cglm.lmx#L896) — Выполнить сферическую линейную интерполяцию SLERP между двумя кватернионами по длинному пути.
- [`math\linear\glm_quat_sub`](../../docs/core_catalog/catalog/extras_cglm.lmx#L897) — Покомпонентно вычесть два кватерниона и записать результат в `dest`.
- [`math\linear\glm_quatv`](../../docs/core_catalog/catalog/extras_cglm.lmx#L898) — Создать кватернион по вектору оси.
- [`math\linear\glm_versor_print`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1223)
- [`math\linear\glmc_euler_xyz_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1295)
- [`math\linear\glmc_euler_xzy_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1297)
- [`math\linear\glmc_euler_yxz_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1299)
- [`math\linear\glmc_euler_yzx_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1301)
- [`math\linear\glmc_euler_zxy_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1303)
- [`math\linear\glmc_euler_zyx_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1305)
- [`math\linear\glmc_mat3_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1486)
- [`math\linear\glmc_mat4_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1527)
- [`math\linear\glmc_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1666)
- [`math\linear\glmc_quat_add`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1667)
- [`math\linear\glmc_quat_angle`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1668)
- [`math\linear\glmc_quat_axis`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1669)
- [`math\linear\glmc_quat_conjugate`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1670)
- [`math\linear\glmc_quat_copy`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1671)
- [`math\linear\glmc_quat_dot`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1672)
- [`math\linear\glmc_quat_for`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1673)
- [`math\linear\glmc_quat_forp`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1674)
- [`math\linear\glmc_quat_from_vecs`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1675)
- [`math\linear\glmc_quat_identity`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1676)
- [`math\linear\glmc_quat_identity_array`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1677)
- [`math\linear\glmc_quat_imag`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1678)
- [`math\linear\glmc_quat_imaglen`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1679)
- [`math\linear\glmc_quat_imagn`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1680)
- [`math\linear\glmc_quat_init`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1681)
- [`math\linear\glmc_quat_inv`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1682)
- [`math\linear\glmc_quat_lerp`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1683)
- [`math\linear\glmc_quat_lerpc`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1684)
- [`math\linear\glmc_quat_look`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1685)
- [`math\linear\glmc_quat_make`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1686)
- [`math\linear\glmc_quat_mat3`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1687)
- [`math\linear\glmc_quat_mat3t`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1688)
- [`math\linear\glmc_quat_mat4`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1689)
- [`math\linear\glmc_quat_mat4t`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1690)
- [`math\linear\glmc_quat_mul`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1691)
- [`math\linear\glmc_quat_nlerp`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1692)
- [`math\linear\glmc_quat_norm`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1693)
- [`math\linear\glmc_quat_normalize`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1694)
- [`math\linear\glmc_quat_normalize_to`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1695)
- [`math\linear\glmc_quat_real`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1696)
- [`math\linear\glmc_quat_rotate`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1697)
- [`math\linear\glmc_quat_rotate_at`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1698)
- [`math\linear\glmc_quat_rotate_atm`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1699)
- [`math\linear\glmc_quat_rotatev`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1700)
- [`math\linear\glmc_quat_slerp`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1701)
- [`math\linear\glmc_quat_slerp_longest`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1702)
- [`math\linear\glmc_quat_sub`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1703)
- [`math\linear\glmc_quatv`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1704)
- [`math\linear\glmc_versor_print`](../../docs/core_catalog/catalog/extras_cglm.lmx#L1997)
- [`math\linear\glms_euler_xyz_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2076) — Создать кватернион из углов вращения в порядке `x, y, z` — крен, тангаж, рыскание.
- [`math\linear\glms_euler_xyz_quat_lh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2077) — Создать кватернион из углов вращения в порядке `x, y, z` в левой системе координат — крен, тангаж, рыскание.
- [`math\linear\glms_euler_xyz_quat_rh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2078) — Создать кватернион из углов вращения в порядке `x, y, z` в правой системе координат — крен, тангаж, рыскание.
- [`math\linear\glms_euler_xzy_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2080) — Создать кватернион из углов вращения в порядке `x, z, y` — крен, рыскание, тангаж.
- [`math\linear\glms_euler_xzy_quat_lh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2081) — Создать кватернион из углов вращения в порядке `x, z, y` в левой системе координат — крен, рыскание, тангаж.
- [`math\linear\glms_euler_xzy_quat_rh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2082) — Создать кватернион из углов вращения в порядке `x, z, y` в правой системе координат — крен, рыскание, тангаж.
- [`math\linear\glms_euler_yxz_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2084) — Создать кватернион из углов вращения в порядке `y, x, z` — тангаж, крен, рыскание.
- [`math\linear\glms_euler_yxz_quat_lh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2085) — Создать кватернион из углов вращения в порядке `y, x, z` в левой системе координат — тангаж, крен, рыскание.
- [`math\linear\glms_euler_yxz_quat_rh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2086) — Создать кватернион из углов вращения в порядке `y, x, z` в правой системе координат — тангаж, крен, рыскание.
- [`math\linear\glms_euler_yzx_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2088) — Создать кватернион из углов вращения в порядке `y, z, x` — тангаж, рыскание, крен.
- [`math\linear\glms_euler_yzx_quat_lh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2089) — Создать кватернион из углов вращения в порядке `y, z, x` в левой системе координат — тангаж, рыскание, крен.
- [`math\linear\glms_euler_yzx_quat_rh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2090) — Создать кватернион из углов вращения в порядке `y, z, x` в правой системе координат — тангаж, рыскание, крен.
- [`math\linear\glms_euler_zxy_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2092) — Создать кватернион из углов вращения в порядке `z, x, y` — рыскание, крен, тангаж.
- [`math\linear\glms_euler_zxy_quat_lh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2093) — Создать кватернион из углов вращения в порядке `z, x, y` в левой системе координат — рыскание, крен, тангаж.
- [`math\linear\glms_euler_zxy_quat_rh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2094) — Создать кватернион из углов вращения в порядке `z, x, y` в правой системе координат — рыскание, крен, тангаж.
- [`math\linear\glms_euler_zyx_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2096) — Создать кватернион из углов вращения в порядке `z, y, x` — рыскание, тангаж, крен.
- [`math\linear\glms_euler_zyx_quat_lh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2097) — Создать кватернион из углов вращения в порядке `z, y, x` в левой системе координат — рыскание, тангаж, крен.
- [`math\linear\glms_euler_zyx_quat_rh`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2098) — Создать кватернион из углов вращения в порядке `z, y, x` в правой системе координат — рыскание, тангаж, крен.
- [`math\linear\glms_mat3_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2294)
- [`math\linear\glms_mat4_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2336)
- [`math\linear\glms_quat`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2478) — Создать кватернион по отдельным компонентам оси.
- [`math\linear\glms_quat_`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2480)
- [`math\linear\glms_quat_add`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2481)
- [`math\linear\glms_quat_angle`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2482)
- [`math\linear\glms_quat_axis`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2483)
- [`math\linear\glms_quat_conjugate`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2484)
- [`math\linear\glms_quat_dot`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2485)
- [`math\linear\glms_quat_for`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2486)
- [`math\linear\glms_quat_forp`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2487)
- [`math\linear\glms_quat_from_vecs`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2488)
- [`math\linear\glms_quat_identity`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2489)
- [`math\linear\glms_quat_identity_array`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2490)
- [`math\linear\glms_quat_imaglen`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2491)
- [`math\linear\glms_quat_imagn`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2492)
- [`math\linear\glms_quat_init`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2493)
- [`math\linear\glms_quat_inv`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2494)
- [`math\linear\glms_quat_lerp`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2495)
- [`math\linear\glms_quat_lerpc`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2496)
- [`math\linear\glms_quat_look`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2497)
- [`math\linear\glms_quat_make`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2498)
- [`math\linear\glms_quat_mat3`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2499)
- [`math\linear\glms_quat_mat3t`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2500)
- [`math\linear\glms_quat_mat4`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2501)
- [`math\linear\glms_quat_mat4t`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2502)
- [`math\linear\glms_quat_mul`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2503)
- [`math\linear\glms_quat_nlerp`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2504)
- [`math\linear\glms_quat_norm`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2505)
- [`math\linear\glms_quat_normalize`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2506)
- [`math\linear\glms_quat_rotate`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2507)
- [`math\linear\glms_quat_rotate_at`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2508)
- [`math\linear\glms_quat_rotate_atm`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2509)
- [`math\linear\glms_quat_rotatev`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2510)
- [`math\linear\glms_quat_slerp`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2511)
- [`math\linear\glms_quat_slerp_longest`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2512)
- [`math\linear\glms_quat_sub`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2513)
- [`math\linear\glms_quatv`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2514) — Создать кватернион по вектору оси.
- [`math\linear\glms_versor_print`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2803)
- [`math\linear\mat4x4_from_quat`](../../docs/core_catalog/catalog/base_linmath.lmx#L54)
- [`math\linear\mat4x4o_mul_quat`](../../docs/core_catalog/catalog/base_linmath.lmx#L76)
- [`math\linear\qf16_add`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L65)
- [`math\linear\qf16_avg`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L66)
- [`math\linear\qf16_conj`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L67)
- [`math\linear\qf16_div_s`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L68)
- [`math\linear\qf16_dot`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L69)
- [`math\linear\qf16_from_axis_angle`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L70)
- [`math\linear\qf16_from_v3d`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L71)
- [`math\linear\qf16_mul`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L72)
- [`math\linear\qf16_mul_s`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L73)
- [`math\linear\qf16_norm`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L74)
- [`math\linear\qf16_normalize`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L75)
- [`math\linear\qf16_pow`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L76)
- [`math\linear\qf16_rotate`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L77)
- [`math\linear\qf16_to_matrix`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L78)
- [`math\linear\qf16_to_v3d`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L79)
- [`math\linear\quat_conj`](../../docs/core_catalog/catalog/base_linmath.lmx#L77)
- [`math\linear\quat_from_mat4x4`](../../docs/core_catalog/catalog/base_linmath.lmx#L78)
- [`math\linear\quat_identity`](../../docs/core_catalog/catalog/base_linmath.lmx#L79)
- [`math\linear\quat_mul`](../../docs/core_catalog/catalog/base_linmath.lmx#L80)
- [`math\linear\quat_mul_vec3`](../../docs/core_catalog/catalog/base_linmath.lmx#L81)
- [`math\linear\quat_rotate`](../../docs/core_catalog/catalog/base_linmath.lmx#L82)

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
