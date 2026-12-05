# Кватернионы

Кватернионы — библиотеки cglm, libfixmatrix и linmath.h.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

| Аргументы | Назначение и использование |
| --- | --- |
| `angles` | Три угла Euler в радианах. Порядок осей указан в имени операции (`xyz`, `zyx` и другие). |
| `q` | Кватернион `[x, y, z, w]`: источник при построении матрицы и результат в `quat_from_mat4x4`. |
| `m`, `M` | Матрица поворота; `m` — вход cglm-преобразования, в linmath `M` бывает назначением `mat4x4_from_quat` или источником `quat_from_mat4x4`. |
| `dest`, `R` | Место для результата; у `glms_*` соответствующая структура возвращается значением. |

- [`math\linear\glm_euler_xyz_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22006) — Создать кватернион из углов вращения в порядке `x, y, z` — крен, тангаж, рыскание.
- [`math\linear\glm_euler_xyz_quat_lh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22019) — Создать кватернион из углов вращения в порядке `x, y, z` в левой системе координат — крен, тангаж, рыскание.
- [`math\linear\glm_euler_xyz_quat_rh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22032) — Создать кватернион из углов вращения в порядке `x, y, z` в правой системе координат — крен, тангаж, рыскание.
- [`math\linear\glm_euler_xzy_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22058) — Создать кватернион из углов вращения в порядке `x, z, y` — крен, рыскание, тангаж.
- [`math\linear\glm_euler_xzy_quat_lh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22071) — Создать кватернион из углов вращения в порядке `x, z, y` в левой системе координат — крен, рыскание, тангаж.
- [`math\linear\glm_euler_xzy_quat_rh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22084) — Создать кватернион из углов вращения в порядке `x, z, y` в правой системе координат — крен, рыскание, тангаж.
- [`math\linear\glm_euler_yxz_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22110) — Создать кватернион из углов вращения в порядке `y, x, z` — тангаж, крен, рыскание.
- [`math\linear\glm_euler_yxz_quat_lh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22123) — Создать кватернион из углов вращения в порядке `y, x, z` в левой системе координат — тангаж, крен, рыскание.
- [`math\linear\glm_euler_yxz_quat_rh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22136) — Создать кватернион из углов вращения в порядке `y, x, z` в правой системе координат — тангаж, крен, рыскание.
- [`math\linear\glm_euler_yzx_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22162) — Создать кватернион из углов вращения в порядке `y, z, x` — тангаж, рыскание, крен.
- [`math\linear\glm_euler_yzx_quat_lh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22175) — Создать кватернион из углов вращения в порядке `y, z, x` в левой системе координат — тангаж, рыскание, крен.
- [`math\linear\glm_euler_yzx_quat_rh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22188) — Создать кватернион из углов вращения в порядке `y, z, x` в правой системе координат — тангаж, рыскание, крен.
- [`math\linear\glm_euler_zxy_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22214) — Создать кватернион из углов вращения в порядке `z, x, y` — рыскание, крен, тангаж.
- [`math\linear\glm_euler_zxy_quat_lh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22227) — Создать кватернион из углов вращения в порядке `z, x, y` в левой системе координат — рыскание, крен, тангаж.
- [`math\linear\glm_euler_zxy_quat_rh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22240) — Создать кватернион из углов вращения в порядке `z, x, y` в правой системе координат — рыскание, крен, тангаж.
- [`math\linear\glm_euler_zyx_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22266) — Создать кватернион из углов вращения в порядке `z, y, x` — рыскание, тангаж, крен.
- [`math\linear\glm_euler_zyx_quat_lh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22279) — Создать кватернион из углов вращения в порядке `z, y, x` в левой системе координат — рыскание, тангаж, крен.
- [`math\linear\glm_euler_zyx_quat_rh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22292) — Создать кватернион из углов вращения в порядке `z, y, x` в правой системе координат — рыскание, тангаж, крен.
- [`math\linear\glm_mat3_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25005) — Преобразовать `mat3` в кватернион.
- [`math\linear\glm_mat4_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25533) — Преобразовать часть вращения `mat4` в кватернион.
- [`math\linear\glm_quat_mat3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27971) — Преобразовать кватернион в `mat3`.
- [`math\linear\glm_quat_mat3t`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27984) — Преобразовать кватернион в транспонированную `mat3`.
- [`math\linear\glm_quat_mat4`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27997) — Преобразовать кватернион в `mat4`.
- [`math\linear\glm_quat_mat4t`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28010) — Преобразовать кватернион в транспонированную `mat4`.
- [`math\linear\glmc_euler_xyz_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32819)
- [`math\linear\glmc_euler_xzy_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32845)
- [`math\linear\glmc_euler_yxz_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32871)
- [`math\linear\glmc_euler_yzx_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32897)
- [`math\linear\glmc_euler_zxy_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32923)
- [`math\linear\glmc_euler_zyx_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32949)
- [`math\linear\glmc_mat3_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35404)
- [`math\linear\glmc_mat4_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35933)
- [`math\linear\glmc_quat_mat3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38116)
- [`math\linear\glmc_quat_mat3t`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38129)
- [`math\linear\glmc_quat_mat4`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38142)
- [`math\linear\glmc_quat_mat4t`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38155)
- [`math\linear\glms_euler_xyz_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42475) — Создать кватернион из углов вращения в порядке `x, y, z` — крен, тангаж, рыскание.
- [`math\linear\glms_euler_xyz_quat_lh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42487) — Создать кватернион из углов вращения в порядке `x, y, z` в левой системе координат — крен, тангаж, рыскание.
- [`math\linear\glms_euler_xyz_quat_rh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42499) — Создать кватернион из углов вращения в порядке `x, y, z` в правой системе координат — крен, тангаж, рыскание.
- [`math\linear\glms_euler_xzy_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42523) — Создать кватернион из углов вращения в порядке `x, z, y` — крен, рыскание, тангаж.
- [`math\linear\glms_euler_xzy_quat_lh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42535) — Создать кватернион из углов вращения в порядке `x, z, y` в левой системе координат — крен, рыскание, тангаж.
- [`math\linear\glms_euler_xzy_quat_rh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42547) — Создать кватернион из углов вращения в порядке `x, z, y` в правой системе координат — крен, рыскание, тангаж.
- [`math\linear\glms_euler_yxz_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42571) — Создать кватернион из углов вращения в порядке `y, x, z` — тангаж, крен, рыскание.
- [`math\linear\glms_euler_yxz_quat_lh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42583) — Создать кватернион из углов вращения в порядке `y, x, z` в левой системе координат — тангаж, крен, рыскание.
- [`math\linear\glms_euler_yxz_quat_rh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42595) — Создать кватернион из углов вращения в порядке `y, x, z` в правой системе координат — тангаж, крен, рыскание.
- [`math\linear\glms_euler_yzx_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42619) — Создать кватернион из углов вращения в порядке `y, z, x` — тангаж, рыскание, крен.
- [`math\linear\glms_euler_yzx_quat_lh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42631) — Создать кватернион из углов вращения в порядке `y, z, x` в левой системе координат — тангаж, рыскание, крен.
- [`math\linear\glms_euler_yzx_quat_rh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42643) — Создать кватернион из углов вращения в порядке `y, z, x` в правой системе координат — тангаж, рыскание, крен.
- [`math\linear\glms_euler_zxy_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42667) — Создать кватернион из углов вращения в порядке `z, x, y` — рыскание, крен, тангаж.
- [`math\linear\glms_euler_zxy_quat_lh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42679) — Создать кватернион из углов вращения в порядке `z, x, y` в левой системе координат — рыскание, крен, тангаж.
- [`math\linear\glms_euler_zxy_quat_rh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42691) — Создать кватернион из углов вращения в порядке `z, x, y` в правой системе координат — рыскание, крен, тангаж.
- [`math\linear\glms_euler_zyx_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42715) — Создать кватернион из углов вращения в порядке `z, y, x` — рыскание, тангаж, крен.
- [`math\linear\glms_euler_zyx_quat_lh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42727) — Создать кватернион из углов вращения в порядке `z, y, x` в левой системе координат — рыскание, тангаж, крен.
- [`math\linear\glms_euler_zyx_quat_rh`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42739) — Создать кватернион из углов вращения в порядке `z, y, x` в правой системе координат — рыскание, тангаж, крен.
- [`math\linear\glms_mat3_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45234)
- [`math\linear\glms_mat4_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45723)
- [`math\linear\glms_quat_mat3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47833)
- [`math\linear\glms_quat_mat3t`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47845)
- [`math\linear\glms_quat_mat4`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47857)
- [`math\linear\glms_quat_mat4t`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47869)
- [`math\linear\mat4x4_from_quat`](../../docs/core_catalog/bindings/base_linmath.lm3#L642)
- [`math\linear\mat4x4o_mul_quat`](../../docs/core_catalog/bindings/base_linmath.lm3#L962)
- [`math\linear\qf16_to_matrix`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L970)
- [`math\linear\quat_from_mat4x4`](../../docs/core_catalog/bindings/base_linmath.lm3#L989)


<a id="family-arithmetic"></a>
### Арифметика

| Аргументы | Назначение и использование |
| --- | --- |
| `p`, `q`, `r` | Кватернионы cglm/linmath имеют порядок `[x, y, z, w]`; `qf16` хранит Q16.16 в полях `a, b, c, d`, где `a` — действительная часть. В linmath `quat_conj`/`quat_mul` аргумент `r` — результат, а в `quat_mul_vec3` — выходной vec3. |
| `dest` | Результат операции; у `glms_*` он возвращается значением. Нормализация без отдельного назначения меняет `q`. |
| `angle`, `axis`, `x`, `y`, `z` | Ось задаётся вектором либо тремя компонентами; угол поворота — в радианах. |
| `s`, `power`, `weight` | Множитель, показатель степени либо вес усреднения; в `qf16_*` эти значения также имеют формат Q16.16. |

- [`math\linear\glm_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27685) — Создать кватернион по отдельным компонентам оси.
- [`math\linear\glm_quat_add`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27701) — Сложить кватернионы по компонентам и сохранить в `dest`.
- [`math\linear\glm_quat_conjugate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27740)
- [`math\linear\glm_quat_dot`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27766) — Скалярное произведение двух кватернионов.
- [`math\linear\glm_quat_imag`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27847) — Получить мнимую часть кватерниона.
- [`math\linear\glm_quat_imaglen`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27860) — Получить длину мнимой части кватерниона.
- [`math\linear\glm_quat_imagn`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27872) — Получить нормализованную мнимую часть кватерниона.
- [`math\linear\glm_quat_inv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27901) — Обратить ненулевой кватернион.
- [`math\linear\glm_quat_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28023) — Перемножить два кватерниона по правилу Гамильтона и записать результат в `dest`.
- [`math\linear\glm_quat_norm`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28052) — Получить норму кватерниона.
- [`math\linear\glm_quat_normalize`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28064)
- [`math\linear\glm_quat_normalize_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28076) — Нормализовать кватернион и записать результат в `dest`.
- [`math\linear\glm_quat_real`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28089) — Получить вещественную часть кватерниона.
- [`math\linear\glm_quat_sub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28187) — Покомпонентно вычесть два кватерниона и записать результат в `dest`.
- [`math\linear\glm_quatv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28201) — Создать кватернион по вектору оси.
- [`math\linear\glm_versor_print`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32320)
- [`math\linear\glmc_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37830)
- [`math\linear\glmc_quat_add`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37846)
- [`math\linear\glmc_quat_conjugate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37885)
- [`math\linear\glmc_quat_dot`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37911)
- [`math\linear\glmc_quat_imag`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37992)
- [`math\linear\glmc_quat_imaglen`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38005)
- [`math\linear\glmc_quat_imagn`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38017)
- [`math\linear\glmc_quat_inv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38046)
- [`math\linear\glmc_quat_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38168)
- [`math\linear\glmc_quat_norm`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38197)
- [`math\linear\glmc_quat_normalize`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38209)
- [`math\linear\glmc_quat_normalize_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38221)
- [`math\linear\glmc_quat_real`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38234)
- [`math\linear\glmc_quat_sub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38332)
- [`math\linear\glmc_quatv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38346)
- [`math\linear\glmc_versor_print`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42138)
- [`math\linear\glms_quat`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47576) — Создать кватернион по отдельным компонентам оси.
- [`math\linear\glms_quat_`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47591)
- [`math\linear\glms_quat_add`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47603)
- [`math\linear\glms_quat_conjugate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47640)
- [`math\linear\glms_quat_dot`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47652)
- [`math\linear\glms_quat_imaglen`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47729)
- [`math\linear\glms_quat_imagn`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47741)
- [`math\linear\glms_quat_inv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47768)
- [`math\linear\glms_quat_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47881)
- [`math\linear\glms_quat_norm`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47908)
- [`math\linear\glms_quat_normalize`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47920)
- [`math\linear\glms_quat_sub`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48013)
- [`math\linear\glms_quatv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48026) — Создать кватернион по вектору оси.
- [`math\linear\glms_versor_print`](../../docs/core_catalog/bindings/extras_cglm.lm3#L51709)
- [`math\linear\qf16_add`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L792)
- [`math\linear\qf16_avg`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L806)
- [`math\linear\qf16_conj`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L821)
- [`math\linear\qf16_div_s`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L834)
- [`math\linear\qf16_dot`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L848)
- [`math\linear\qf16_from_v3d`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L875)
- [`math\linear\qf16_mul`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L889)
- [`math\linear\qf16_mul_s`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L903)
- [`math\linear\qf16_norm`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L917)
- [`math\linear\qf16_normalize`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L929)
- [`math\linear\qf16_pow`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L942)
- [`math\linear\qf16_to_v3d`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L983)
- [`math\linear\quat_conj`](../../docs/core_catalog/bindings/base_linmath.lm3#L976)
- [`math\linear\quat_mul`](../../docs/core_catalog/bindings/base_linmath.lm3#L1014)
- [`math\linear\quat_mul_vec3`](../../docs/core_catalog/bindings/base_linmath.lm3#L1028)


<a id="family-rotation"></a>
### Поворот

| Аргументы | Назначение и использование |
| --- | --- |
| `q`, `ori` | Кватернион поворота `[x, y, z, w]`. |
| `v`, `a`, `b`, `from`, `to`, `dir`, `up`, `eye`, `pivot`, `axis` | Трёхкомпонентные векторы: вращаемый вектор, исходное/целевое направление, направление вверх, положение камеры, центр или ось поворота. |
| `m`, `model` | Матрица преобразования 4 × 4. Формы вращения без отдельного назначения меняют переданную матрицу. |
| `angle` | Угол поворота в радианах. |
| `dest`, `r` | Результирующий вектор, кватернион или матрица соответствующего типа. |

- [`math\linear\glm_quat_angle`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27715) — Получить угол кватерниона.
- [`math\linear\glm_quat_axis`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27727)
- [`math\linear\glm_quat_for`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27779) — Создать кватернион ориентации по направлению взгляда.
- [`math\linear\glm_quat_forp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27793) — Создать кватернион ориентации взгляда по исходной и целевой позициям.
- [`math\linear\glm_quat_from_vecs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27808) — Вычислить кватернион поворота вектора `A` в `B`.
- [`math\linear\glm_quat_look`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27944) — Создать матрицу вида, используя кватернион для ориентации камеры.
- [`math\linear\glm_quat_rotate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28101) — Повернуть существующую матрицу преобразования кватернионом.
- [`math\linear\glm_quat_rotate_at`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28115) — Повернуть существующую матрицу преобразования кватернионом вокруг опорной точки.
- [`math\linear\glm_quat_rotate_atm`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28129) — Повернуть новую матрицу преобразования кватернионом вокруг опорной точки.
- [`math\linear\glm_quat_rotatev`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28143) — Повернуть вектор кватернионом.
- [`math\linear\glmc_quat_angle`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37860)
- [`math\linear\glmc_quat_axis`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37872)
- [`math\linear\glmc_quat_for`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37924)
- [`math\linear\glmc_quat_forp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37938)
- [`math\linear\glmc_quat_from_vecs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37953)
- [`math\linear\glmc_quat_look`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38089)
- [`math\linear\glmc_quat_rotate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38246)
- [`math\linear\glmc_quat_rotate_at`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38260)
- [`math\linear\glmc_quat_rotate_atm`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38274)
- [`math\linear\glmc_quat_rotatev`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38288)
- [`math\linear\glms_quat_angle`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47616)
- [`math\linear\glms_quat_axis`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47628)
- [`math\linear\glms_quat_for`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47665)
- [`math\linear\glms_quat_forp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47678)
- [`math\linear\glms_quat_from_vecs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47692)
- [`math\linear\glms_quat_look`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47808)
- [`math\linear\glms_quat_rotate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47932)
- [`math\linear\glms_quat_rotate_at`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47945)
- [`math\linear\glms_quat_rotate_atm`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47959)
- [`math\linear\glms_quat_rotatev`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47972)
- [`math\linear\qf16_from_axis_angle`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L861)
- [`math\linear\qf16_rotate`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L956)
- [`math\linear\quat_rotate`](../../docs/core_catalog/bindings/base_linmath.lm3#L1042)


<a id="family-construction"></a>
### Создание и представление

| Аргументы | Назначение и использование |
| --- | --- |
| `x`, `y`, `z`, `w` | Компоненты кватерниона: векторная часть `x, y, z`, действительная часть `w`. |
| `q`, `src`, `dest` | Исходный кватернион и назначение при копировании; `identity` записывает единичный кватернион. |
| `count` | Число кватернионов в массиве для `identity_array`. |

- [`math\linear\glm_quat_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27753) — Скопировать один кватернион в другой.
- [`math\linear\glm_quat_identity`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27822) — Сделать указанный кватернион единичным.
- [`math\linear\glm_quat_identity_array`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27834) — Заполнить массив кватернионов единичными кватернионами.
- [`math\linear\glm_quat_init`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27885) — Инициализировать кватернион исходными значениями.
- [`math\linear\glm_quat_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27958) — Создать кватернион из данных по указателю.
- [`math\linear\glmc_quat_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37898)
- [`math\linear\glmc_quat_identity`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37967)
- [`math\linear\glmc_quat_identity_array`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37979)
- [`math\linear\glmc_quat_init`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38030)
- [`math\linear\glmc_quat_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38103)
- [`math\linear\glms_quat_identity`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47705)
- [`math\linear\glms_quat_identity_array`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47716)
- [`math\linear\glms_quat_init`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47753)
- [`math\linear\glms_quat_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47821)
- [`math\linear\quat_identity`](../../docs/core_catalog/bindings/base_linmath.lm3#L1002)


<a id="family-interpolate"></a>
### Интерполяция

| Аргументы | Назначение и использование |
| --- | --- |
| `from`, `to`, `q`, `r` | Два кватерниона, между которыми выполняется интерполяция. |
| `t` | Параметр интерполяции: 0 соответствует первому, 1 — второму кватерниону. |
| `dest` | Результат интерполяции; `glms_*` возвращает его значением. |

- [`math\linear\glm_quat_lerp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27914) — Выполнить линейную интерполяцию LERP между двумя кватернионами.
- [`math\linear\glm_quat_lerpc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27929) — Выполнить линейную интерполяцию LERP между двумя кватернионами.
- [`math\linear\glm_quat_nlerp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28037) — Интерполировать два кватерниона по кратчайшему пути вращения нормализованной линейной интерполяцией NLERP.
- [`math\linear\glm_quat_slerp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28157) — Выполнить сферическую линейную интерполяцию SLERP между двумя кватернионами.
- [`math\linear\glm_quat_slerp_longest`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28172) — Выполнить сферическую линейную интерполяцию SLERP между двумя кватернионами по длинному пути.
- [`math\linear\glmc_quat_lerp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38059)
- [`math\linear\glmc_quat_lerpc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38074)
- [`math\linear\glmc_quat_nlerp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38182)
- [`math\linear\glmc_quat_slerp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38302)
- [`math\linear\glmc_quat_slerp_longest`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38317)
- [`math\linear\glms_quat_lerp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47780)
- [`math\linear\glms_quat_lerpc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47794)
- [`math\linear\glms_quat_nlerp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47894)
- [`math\linear\glms_quat_slerp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47985)
- [`math\linear\glms_quat_slerp_longest`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47999)


[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
