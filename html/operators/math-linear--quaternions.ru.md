# Кватернионы

Кватернионы — библиотеки cglm, libfixmatrix и linmath.h.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\linear`.

Кватернион задаёт поворот и позволяет составлять повороты умножением. Порядок множителей определяет порядок преобразований. У cglm компоненты `versor` расположены как `(x, y, z, w)`; операции интерполяции используют собственные условия нормализации.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| linmath.h | [Справка](../../docs/core_catalog/bindings/base_linmath.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L46539) | Компактные операции с векторами, матрицами и кватернионами типа float. |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L9029) | Векторы, матрицы, кватернионы и преобразования для графики. |
| libfixmatrix | [Справка](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L45488) | Небольшие матрицы, векторы и кватернионы на значениях libfixmath Q16.16. |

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

- [`math\linear\euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L47851) — Создать кватернион из углов вращения в порядке `x, y, z` — крен, тангаж, рыскание.
- [`math\linear\euler_xyz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L47852) — Создать кватернион из углов вращения в порядке `x, y, z` в левой системе координат — крен, тангаж, рыскание.
- [`math\linear\euler_xyz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L47853) — Создать кватернион из углов вращения в порядке `x, y, z` в правой системе координат — крен, тангаж, рыскание.
- [`math\linear\euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L47855) — Создать кватернион из углов вращения в порядке `x, z, y` — крен, рыскание, тангаж.
- [`math\linear\euler_xzy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L47856) — Создать кватернион из углов вращения в порядке `x, z, y` в левой системе координат — крен, рыскание, тангаж.
- [`math\linear\euler_xzy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L47857) — Создать кватернион из углов вращения в порядке `x, z, y` в правой системе координат — крен, рыскание, тангаж.
- [`math\linear\euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L47859) — Создать кватернион из углов вращения в порядке `y, x, z` — тангаж, крен, рыскание.
- [`math\linear\euler_yxz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L47860) — Создать кватернион из углов вращения в порядке `y, x, z` в левой системе координат — тангаж, крен, рыскание.
- [`math\linear\euler_yxz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L47861) — Создать кватернион из углов вращения в порядке `y, x, z` в правой системе координат — тангаж, крен, рыскание.
- [`math\linear\euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L47863) — Создать кватернион из углов вращения в порядке `y, z, x` — тангаж, рыскание, крен.
- [`math\linear\euler_yzx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L47864) — Создать кватернион из углов вращения в порядке `y, z, x` в левой системе координат — тангаж, рыскание, крен.
- [`math\linear\euler_yzx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L47865) — Создать кватернион из углов вращения в порядке `y, z, x` в правой системе координат — тангаж, рыскание, крен.
- [`math\linear\euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L47867) — Создать кватернион из углов вращения в порядке `z, x, y` — рыскание, крен, тангаж.
- [`math\linear\euler_zxy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L47868) — Создать кватернион из углов вращения в порядке `z, x, y` в левой системе координат — рыскание, крен, тангаж.
- [`math\linear\euler_zxy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L47869) — Создать кватернион из углов вращения в порядке `z, x, y` в правой системе координат — рыскание, крен, тангаж.
- [`math\linear\euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L47871) — Создать кватернион из углов вращения в порядке `z, y, x` — рыскание, тангаж, крен.
- [`math\linear\euler_zyx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L47872) — Создать кватернион из углов вращения в порядке `z, y, x` в левой системе координат — рыскание, тангаж, крен.
- [`math\linear\euler_zyx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L47873) — Создать кватернион из углов вращения в порядке `z, y, x` в правой системе координат — рыскание, тангаж, крен.
- [`math\linear\mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L49565) — Преобразовать `mat3` в кватернион.
- [`math\linear\mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L49605) — Преобразовать часть вращения `mat4` в кватернион.
- [`math\linear\quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L49846) — Преобразовать кватернион в `mat3`.
- [`math\linear\quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L49847) — Преобразовать кватернион в транспонированную `mat3`.
- [`math\linear\quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L49848) — Преобразовать кватернион в `mat4`.
- [`math\linear\quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L49849) — Преобразовать кватернион в транспонированную `mat4`.
- [`math\linear\glmc_euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L47957)
- [`math\linear\glmc_euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L47959)
- [`math\linear\glmc_euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L47961)
- [`math\linear\glmc_euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L47963)
- [`math\linear\glmc_euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L47965)
- [`math\linear\glmc_euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L47967)
- [`math\linear\glmc_mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L48147)
- [`math\linear\glmc_mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L48187)
- [`math\linear\glmc_quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L48346)
- [`math\linear\glmc_quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L48347)
- [`math\linear\glmc_quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L48348)
- [`math\linear\glmc_quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L48349)
- [`math\linear\glms_euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L48669) — Создать кватернион из углов вращения в порядке `x, y, z` — крен, тангаж, рыскание.
- [`math\linear\glms_euler_xyz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L48670) — Создать кватернион из углов вращения в порядке `x, y, z` в левой системе координат — крен, тангаж, рыскание.
- [`math\linear\glms_euler_xyz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L48671) — Создать кватернион из углов вращения в порядке `x, y, z` в правой системе координат — крен, тангаж, рыскание.
- [`math\linear\glms_euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L48673) — Создать кватернион из углов вращения в порядке `x, z, y` — крен, рыскание, тангаж.
- [`math\linear\glms_euler_xzy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L48674) — Создать кватернион из углов вращения в порядке `x, z, y` в левой системе координат — крен, рыскание, тангаж.
- [`math\linear\glms_euler_xzy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L48675) — Создать кватернион из углов вращения в порядке `x, z, y` в правой системе координат — крен, рыскание, тангаж.
- [`math\linear\glms_euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L48677) — Создать кватернион из углов вращения в порядке `y, x, z` — тангаж, крен, рыскание.
- [`math\linear\glms_euler_yxz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L48678) — Создать кватернион из углов вращения в порядке `y, x, z` в левой системе координат — тангаж, крен, рыскание.
- [`math\linear\glms_euler_yxz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L48679) — Создать кватернион из углов вращения в порядке `y, x, z` в правой системе координат — тангаж, крен, рыскание.
- [`math\linear\glms_euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L48681) — Создать кватернион из углов вращения в порядке `y, z, x` — тангаж, рыскание, крен.
- [`math\linear\glms_euler_yzx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L48682) — Создать кватернион из углов вращения в порядке `y, z, x` в левой системе координат — тангаж, рыскание, крен.
- [`math\linear\glms_euler_yzx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L48683) — Создать кватернион из углов вращения в порядке `y, z, x` в правой системе координат — тангаж, рыскание, крен.
- [`math\linear\glms_euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L48685) — Создать кватернион из углов вращения в порядке `z, x, y` — рыскание, крен, тангаж.
- [`math\linear\glms_euler_zxy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L48686) — Создать кватернион из углов вращения в порядке `z, x, y` в левой системе координат — рыскание, крен, тангаж.
- [`math\linear\glms_euler_zxy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L48687) — Создать кватернион из углов вращения в порядке `z, x, y` в правой системе координат — рыскание, крен, тангаж.
- [`math\linear\glms_euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L48689) — Создать кватернион из углов вращения в порядке `z, y, x` — рыскание, тангаж, крен.
- [`math\linear\glms_euler_zyx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L48690) — Создать кватернион из углов вращения в порядке `z, y, x` в левой системе координат — рыскание, тангаж, крен.
- [`math\linear\glms_euler_zyx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L48691) — Создать кватернион из углов вращения в порядке `z, y, x` в правой системе координат — рыскание, тангаж, крен.
- [`math\linear\glms_mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L48880)
- [`math\linear\glms_mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L48919)
- [`math\linear\glms_quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L49079)
- [`math\linear\glms_quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L49080)
- [`math\linear\glms_quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L49081)
- [`math\linear\glms_quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L49082)
- [`math\linear\mat4x4_from_quat`](../../docs/core_catalog/bindings/math.lm2#L49636)
- [`math\linear\mat4x4o_mul_quat`](../../docs/core_catalog/bindings/math.lm2#L49658)
- [`math\linear\qf16_to_matrix`](../../docs/core_catalog/bindings/math.lm2#L49821)
- [`math\linear\quat_from_mat4x4`](../../docs/core_catalog/bindings/math.lm2#L49833)


<a id="family-arithmetic"></a>
### Арифметика

| Аргументы | Назначение и использование |
| --- | --- |
| `p`, `q`, `r` | Кватернионы cglm/linmath имеют порядок `[x, y, z, w]`; `qf16` хранит Q16.16 в полях `a, b, c, d`, где `a` — действительная часть. В linmath `quat_conj`/`quat_mul` аргумент `r` — результат, а в `quat_mul_vec3` — выходной vec3. |
| `dest` | Результат операции; у `glms_*` он возвращается значением. Нормализация без отдельного назначения меняет `q`. |
| `angle`, `axis`, `x`, `y`, `z` | Ось задаётся вектором либо тремя компонентами; угол поворота — в радианах. |
| `s`, `power`, `weight` | Множитель, показатель степени либо вес усреднения; в `qf16_*` эти значения также имеют формат Q16.16. |

- [`math\linear\quat`](../../docs/core_catalog/bindings/math.lm2#L49823) — Создать кватернион по отдельным компонентам оси.
- [`math\linear\quat_add`](../../docs/core_catalog/bindings/math.lm2#L49824) — Сложить кватернионы по компонентам и сохранить в `dest`.
- [`math\linear\quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L49828)
- [`math\linear\quat_dot`](../../docs/core_catalog/bindings/math.lm2#L49830) — Скалярное произведение двух кватернионов.
- [`math\linear\quat_imag`](../../docs/core_catalog/bindings/math.lm2#L49837) — Получить мнимую часть кватерниона.
- [`math\linear\quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L49838) — Получить длину мнимой части кватерниона.
- [`math\linear\quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L49839) — Получить нормализованную мнимую часть кватерниона.
- [`math\linear\quat_inv`](../../docs/core_catalog/bindings/math.lm2#L49841) — Обратить ненулевой кватернион.
- [`math\linear\quat_mul`](../../docs/core_catalog/bindings/math.lm2#L49850) — Перемножить два кватерниона по правилу Гамильтона и записать результат в `dest`.
- [`math\linear\quat_norm`](../../docs/core_catalog/bindings/math.lm2#L49853) — Получить норму кватерниона.
- [`math\linear\quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L49854)
- [`math\linear\quat_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L49855) — Нормализовать кватернион и записать результат в `dest`.
- [`math\linear\quat_real`](../../docs/core_catalog/bindings/math.lm2#L49856) — Получить вещественную часть кватерниона.
- [`math\linear\quat_sub`](../../docs/core_catalog/bindings/math.lm2#L49863) — Покомпонентно вычесть два кватерниона и записать результат в `dest`.
- [`math\linear\quatv`](../../docs/core_catalog/bindings/math.lm2#L49864) — Создать кватернион по вектору оси.
- [`math\linear\versor_print`](../../docs/core_catalog/bindings/math.lm2#L50197)
- [`math\linear\glmc_quat`](../../docs/core_catalog/bindings/math.lm2#L48325)
- [`math\linear\glmc_quat_add`](../../docs/core_catalog/bindings/math.lm2#L48326)
- [`math\linear\glmc_quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L48329)
- [`math\linear\glmc_quat_dot`](../../docs/core_catalog/bindings/math.lm2#L48331)
- [`math\linear\glmc_quat_imag`](../../docs/core_catalog/bindings/math.lm2#L48337)
- [`math\linear\glmc_quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L48338)
- [`math\linear\glmc_quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L48339)
- [`math\linear\glmc_quat_inv`](../../docs/core_catalog/bindings/math.lm2#L48341)
- [`math\linear\glmc_quat_mul`](../../docs/core_catalog/bindings/math.lm2#L48350)
- [`math\linear\glmc_quat_norm`](../../docs/core_catalog/bindings/math.lm2#L48352)
- [`math\linear\glmc_quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L48353)
- [`math\linear\glmc_quat_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L48354)
- [`math\linear\glmc_quat_real`](../../docs/core_catalog/bindings/math.lm2#L48355)
- [`math\linear\glmc_quat_sub`](../../docs/core_catalog/bindings/math.lm2#L48362)
- [`math\linear\glmc_quatv`](../../docs/core_catalog/bindings/math.lm2#L48363)
- [`math\linear\glmc_versor_print`](../../docs/core_catalog/bindings/math.lm2#L48643)
- [`math\linear\glms_quat`](../../docs/core_catalog/bindings/math.lm2#L49059) — Создать кватернион по отдельным компонентам оси.
- [`math\linear\glms_quat_`](../../docs/core_catalog/bindings/math.lm2#L49060)
- [`math\linear\glms_quat_add`](../../docs/core_catalog/bindings/math.lm2#L49061)
- [`math\linear\glms_quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L49064)
- [`math\linear\glms_quat_dot`](../../docs/core_catalog/bindings/math.lm2#L49065)
- [`math\linear\glms_quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L49071)
- [`math\linear\glms_quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L49072)
- [`math\linear\glms_quat_inv`](../../docs/core_catalog/bindings/math.lm2#L49074)
- [`math\linear\glms_quat_mul`](../../docs/core_catalog/bindings/math.lm2#L49083)
- [`math\linear\glms_quat_norm`](../../docs/core_catalog/bindings/math.lm2#L49085)
- [`math\linear\glms_quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L49086)
- [`math\linear\glms_quat_sub`](../../docs/core_catalog/bindings/math.lm2#L49093)
- [`math\linear\glms_quatv`](../../docs/core_catalog/bindings/math.lm2#L49094) — Создать кватернион по вектору оси.
- [`math\linear\glms_versor_print`](../../docs/core_catalog/bindings/math.lm2#L49377)
- [`math\linear\qf16_add`](../../docs/core_catalog/bindings/math.lm2#L49808)
- [`math\linear\qf16_avg`](../../docs/core_catalog/bindings/math.lm2#L49809)
- [`math\linear\qf16_conj`](../../docs/core_catalog/bindings/math.lm2#L49810)
- [`math\linear\qf16_div_s`](../../docs/core_catalog/bindings/math.lm2#L49811)
- [`math\linear\qf16_dot`](../../docs/core_catalog/bindings/math.lm2#L49812)
- [`math\linear\qf16_from_v3d`](../../docs/core_catalog/bindings/math.lm2#L49814)
- [`math\linear\qf16_mul`](../../docs/core_catalog/bindings/math.lm2#L49815)
- [`math\linear\qf16_mul_s`](../../docs/core_catalog/bindings/math.lm2#L49816)
- [`math\linear\qf16_norm`](../../docs/core_catalog/bindings/math.lm2#L49817)
- [`math\linear\qf16_normalize`](../../docs/core_catalog/bindings/math.lm2#L49818)
- [`math\linear\qf16_pow`](../../docs/core_catalog/bindings/math.lm2#L49819)
- [`math\linear\qf16_to_v3d`](../../docs/core_catalog/bindings/math.lm2#L49822)
- [`math\linear\quat_conj`](../../docs/core_catalog/bindings/math.lm2#L49827)
- [`math\linear\linmath\quat_mul`](../../docs/core_catalog/bindings/math.lm2#L47737)
- [`math\linear\quat_mul_vec3`](../../docs/core_catalog/bindings/math.lm2#L49851)


<a id="family-rotation"></a>
### Поворот

| Аргументы | Назначение и использование |
| --- | --- |
| `q`, `ori` | Кватернион поворота `[x, y, z, w]`. |
| `v`, `a`, `b`, `from`, `to`, `dir`, `up`, `eye`, `pivot`, `axis` | Трёхкомпонентные векторы: вращаемый вектор, исходное/целевое направление, направление вверх, положение камеры, центр или ось поворота. |
| `m`, `model` | Матрица преобразования 4 × 4. Формы вращения без отдельного назначения меняют переданную матрицу. |
| `angle` | Угол поворота в радианах. |
| `dest`, `r` | Результирующий вектор, кватернион или матрица соответствующего типа. |

- [`math\linear\quat_angle`](../../docs/core_catalog/bindings/math.lm2#L49825) — Получить угол кватерниона.
- [`math\linear\quat_axis`](../../docs/core_catalog/bindings/math.lm2#L49826)
- [`math\linear\quat_for`](../../docs/core_catalog/bindings/math.lm2#L49831) — Создать кватернион ориентации по направлению взгляда.
- [`math\linear\quat_forp`](../../docs/core_catalog/bindings/math.lm2#L49832) — Создать кватернион ориентации взгляда по исходной и целевой позициям.
- [`math\linear\quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L49834) — Вычислить кватернион поворота вектора `A` в `B`.
- [`math\linear\quat_look`](../../docs/core_catalog/bindings/math.lm2#L49844) — Создать матрицу вида, используя кватернион для ориентации камеры.
- [`math\linear\quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L49857) — Повернуть существующую матрицу преобразования кватернионом.
- [`math\linear\quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L49858) — Повернуть существующую матрицу преобразования кватернионом вокруг опорной точки.
- [`math\linear\quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L49859) — Повернуть новую матрицу преобразования кватернионом вокруг опорной точки.
- [`math\linear\quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L49860) — Повернуть вектор кватернионом.
- [`math\linear\glmc_quat_angle`](../../docs/core_catalog/bindings/math.lm2#L48327)
- [`math\linear\glmc_quat_axis`](../../docs/core_catalog/bindings/math.lm2#L48328)
- [`math\linear\glmc_quat_for`](../../docs/core_catalog/bindings/math.lm2#L48332)
- [`math\linear\glmc_quat_forp`](../../docs/core_catalog/bindings/math.lm2#L48333)
- [`math\linear\glmc_quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L48334)
- [`math\linear\glmc_quat_look`](../../docs/core_catalog/bindings/math.lm2#L48344)
- [`math\linear\glmc_quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L48356)
- [`math\linear\glmc_quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L48357)
- [`math\linear\glmc_quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L48358)
- [`math\linear\glmc_quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L48359)
- [`math\linear\glms_quat_angle`](../../docs/core_catalog/bindings/math.lm2#L49062)
- [`math\linear\glms_quat_axis`](../../docs/core_catalog/bindings/math.lm2#L49063)
- [`math\linear\glms_quat_for`](../../docs/core_catalog/bindings/math.lm2#L49066)
- [`math\linear\glms_quat_forp`](../../docs/core_catalog/bindings/math.lm2#L49067)
- [`math\linear\glms_quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L49068)
- [`math\linear\glms_quat_look`](../../docs/core_catalog/bindings/math.lm2#L49077)
- [`math\linear\glms_quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L49087)
- [`math\linear\glms_quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L49088)
- [`math\linear\glms_quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L49089)
- [`math\linear\glms_quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L49090)
- [`math\linear\qf16_from_axis_angle`](../../docs/core_catalog/bindings/math.lm2#L49813)
- [`math\linear\qf16_rotate`](../../docs/core_catalog/bindings/math.lm2#L49820)
- [`math\linear\linmath\quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L47739)


<a id="family-construction"></a>
### Создание и представление

| Аргументы | Назначение и использование |
| --- | --- |
| `x`, `y`, `z`, `w` | Компоненты кватерниона: векторная часть `x, y, z`, действительная часть `w`. |
| `q`, `src`, `dest` | Исходный кватернион и назначение при копировании; `identity` записывает единичный кватернион. |
| `count` | Число кватернионов в массиве для `identity_array`. |

- [`math\linear\quat_copy`](../../docs/core_catalog/bindings/math.lm2#L49829) — Скопировать один кватернион в другой.
- [`math\linear\quat_identity`](../../docs/core_catalog/bindings/math.lm2#L49835) — Сделать указанный кватернион единичным.
- [`math\linear\quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L49836) — Заполнить массив кватернионов единичными кватернионами.
- [`math\linear\quat_init`](../../docs/core_catalog/bindings/math.lm2#L49840) — Инициализировать кватернион исходными значениями.
- [`math\linear\quat_make`](../../docs/core_catalog/bindings/math.lm2#L49845) — Создать кватернион из данных по указателю.
- [`math\linear\glmc_quat_copy`](../../docs/core_catalog/bindings/math.lm2#L48330)
- [`math\linear\glmc_quat_identity`](../../docs/core_catalog/bindings/math.lm2#L48335)
- [`math\linear\glmc_quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L48336)
- [`math\linear\glmc_quat_init`](../../docs/core_catalog/bindings/math.lm2#L48340)
- [`math\linear\glmc_quat_make`](../../docs/core_catalog/bindings/math.lm2#L48345)
- [`math\linear\glms_quat_identity`](../../docs/core_catalog/bindings/math.lm2#L49069)
- [`math\linear\glms_quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L49070)
- [`math\linear\glms_quat_init`](../../docs/core_catalog/bindings/math.lm2#L49073)
- [`math\linear\glms_quat_make`](../../docs/core_catalog/bindings/math.lm2#L49078)
- [`math\linear\linmath\quat_identity`](../../docs/core_catalog/bindings/math.lm2#L47736)


<a id="family-interpolate"></a>
### Интерполяция

| Аргументы | Назначение и использование |
| --- | --- |
| `from`, `to`, `q`, `r` | Два кватерниона, между которыми выполняется интерполяция. |
| `t` | Параметр интерполяции: 0 соответствует первому, 1 — второму кватерниону. |
| `dest` | Результат интерполяции; `glms_*` возвращает его значением. |

- [`math\linear\quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L49842) — Выполнить линейную интерполяцию LERP между двумя кватернионами.
- [`math\linear\quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L49843) — Выполнить линейную интерполяцию LERP между двумя кватернионами.
- [`math\linear\quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L49852) — Интерполировать два кватерниона по кратчайшему пути вращения нормализованной линейной интерполяцией NLERP.
- [`math\linear\quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L49861) — Выполнить сферическую линейную интерполяцию SLERP между двумя кватернионами.
- [`math\linear\quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L49862) — Выполнить сферическую линейную интерполяцию SLERP между двумя кватернионами по длинному пути.
- [`math\linear\glmc_quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L48342)
- [`math\linear\glmc_quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L48343)
- [`math\linear\glmc_quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L48351)
- [`math\linear\glmc_quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L48360)
- [`math\linear\glmc_quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L48361)
- [`math\linear\glms_quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L49075)
- [`math\linear\glms_quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L49076)
- [`math\linear\glms_quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L49084)
- [`math\linear\glms_quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L49091)
- [`math\linear\glms_quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L49092)


[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
