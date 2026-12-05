# Кватернионы

Кватернионы — библиотеки cglm, libfixmatrix и linmath.h.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\linear`.

Кватернион задаёт поворот и позволяет составлять повороты умножением. Порядок множителей определяет порядок преобразований. У cglm компоненты `versor` расположены как `(x, y, z, w)`; операции интерполяции используют собственные условия нормализации.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| linmath.h | [Справка](../../docs/core_catalog/bindings/base_linmath.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L40889) | Компактные операции с векторами, матрицами и кватернионами типа float. |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L8117) | Векторы, матрицы, кватернионы и преобразования для графики. |
| libfixmatrix | [Справка](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L39944) | Небольшие матрицы, векторы и кватернионы на значениях libfixmath Q16.16. |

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

- [`math\linear\euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L16656) — Создать кватернион из углов вращения в порядке `x, y, z` — крен, тангаж, рыскание.
- [`math\linear\euler_xyz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L16661) — Создать кватернион из углов вращения в порядке `x, y, z` в левой системе координат — крен, тангаж, рыскание.
- [`math\linear\euler_xyz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L16666) — Создать кватернион из углов вращения в порядке `x, y, z` в правой системе координат — крен, тангаж, рыскание.
- [`math\linear\euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L16676) — Создать кватернион из углов вращения в порядке `x, z, y` — крен, рыскание, тангаж.
- [`math\linear\euler_xzy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L16681) — Создать кватернион из углов вращения в порядке `x, z, y` в левой системе координат — крен, рыскание, тангаж.
- [`math\linear\euler_xzy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L16686) — Создать кватернион из углов вращения в порядке `x, z, y` в правой системе координат — крен, рыскание, тангаж.
- [`math\linear\euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L16696) — Создать кватернион из углов вращения в порядке `y, x, z` — тангаж, крен, рыскание.
- [`math\linear\euler_yxz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L16701) — Создать кватернион из углов вращения в порядке `y, x, z` в левой системе координат — тангаж, крен, рыскание.
- [`math\linear\euler_yxz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L16706) — Создать кватернион из углов вращения в порядке `y, x, z` в правой системе координат — тангаж, крен, рыскание.
- [`math\linear\euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L16716) — Создать кватернион из углов вращения в порядке `y, z, x` — тангаж, рыскание, крен.
- [`math\linear\euler_yzx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L16721) — Создать кватернион из углов вращения в порядке `y, z, x` в левой системе координат — тангаж, рыскание, крен.
- [`math\linear\euler_yzx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L16726) — Создать кватернион из углов вращения в порядке `y, z, x` в правой системе координат — тангаж, рыскание, крен.
- [`math\linear\euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L16736) — Создать кватернион из углов вращения в порядке `z, x, y` — рыскание, крен, тангаж.
- [`math\linear\euler_zxy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L16741) — Создать кватернион из углов вращения в порядке `z, x, y` в левой системе координат — рыскание, крен, тангаж.
- [`math\linear\euler_zxy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L16746) — Создать кватернион из углов вращения в порядке `z, x, y` в правой системе координат — рыскание, крен, тангаж.
- [`math\linear\euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L16756) — Создать кватернион из углов вращения в порядке `z, y, x` — рыскание, тангаж, крен.
- [`math\linear\euler_zyx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L16761) — Создать кватернион из углов вращения в порядке `z, y, x` в левой системе координат — рыскание, тангаж, крен.
- [`math\linear\euler_zyx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L16766) — Создать кватернион из углов вращения в порядке `z, y, x` в правой системе координат — рыскание, тангаж, крен.
- [`math\linear\mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L17992) — Преобразовать `mat3` в кватернион.
- [`math\linear\mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L18002) — Преобразовать часть вращения `mat4` в кватернион.
- [`math\linear\quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L19449) — Преобразовать кватернион в `mat3`.
- [`math\linear\quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L19454) — Преобразовать кватернион в транспонированную `mat3`.
- [`math\linear\quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L19459) — Преобразовать кватернион в `mat4`.
- [`math\linear\quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L19464) — Преобразовать кватернион в транспонированную `mat4`.
- [`math\linear\glmc_euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L16781)
- [`math\linear\glmc_euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L16791)
- [`math\linear\glmc_euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L16801)
- [`math\linear\glmc_euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L16811)
- [`math\linear\glmc_euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L16821)
- [`math\linear\glmc_euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L16831)
- [`math\linear\glmc_mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L17972)
- [`math\linear\glmc_mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L17982)
- [`math\linear\glmc_quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L19394)
- [`math\linear\glmc_quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L19399)
- [`math\linear\glmc_quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L19404)
- [`math\linear\glmc_quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L19409)
- [`math\linear\glms_euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L16513) — Создать кватернион из углов вращения в порядке `x, y, z` — крен, тангаж, рыскание.
- [`math\linear\glms_euler_xyz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L16518) — Создать кватернион из углов вращения в порядке `x, y, z` в левой системе координат — крен, тангаж, рыскание.
- [`math\linear\glms_euler_xyz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L16523) — Создать кватернион из углов вращения в порядке `x, y, z` в правой системе координат — крен, тангаж, рыскание.
- [`math\linear\glms_euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L16533) — Создать кватернион из углов вращения в порядке `x, z, y` — крен, рыскание, тангаж.
- [`math\linear\glms_euler_xzy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L16538) — Создать кватернион из углов вращения в порядке `x, z, y` в левой системе координат — крен, рыскание, тангаж.
- [`math\linear\glms_euler_xzy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L16543) — Создать кватернион из углов вращения в порядке `x, z, y` в правой системе координат — крен, рыскание, тангаж.
- [`math\linear\glms_euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L16553) — Создать кватернион из углов вращения в порядке `y, x, z` — тангаж, крен, рыскание.
- [`math\linear\glms_euler_yxz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L16558) — Создать кватернион из углов вращения в порядке `y, x, z` в левой системе координат — тангаж, крен, рыскание.
- [`math\linear\glms_euler_yxz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L16563) — Создать кватернион из углов вращения в порядке `y, x, z` в правой системе координат — тангаж, крен, рыскание.
- [`math\linear\glms_euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L16573) — Создать кватернион из углов вращения в порядке `y, z, x` — тангаж, рыскание, крен.
- [`math\linear\glms_euler_yzx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L16578) — Создать кватернион из углов вращения в порядке `y, z, x` в левой системе координат — тангаж, рыскание, крен.
- [`math\linear\glms_euler_yzx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L16583) — Создать кватернион из углов вращения в порядке `y, z, x` в правой системе координат — тангаж, рыскание, крен.
- [`math\linear\glms_euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L16593) — Создать кватернион из углов вращения в порядке `z, x, y` — рыскание, крен, тангаж.
- [`math\linear\glms_euler_zxy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L16598) — Создать кватернион из углов вращения в порядке `z, x, y` в левой системе координат — рыскание, крен, тангаж.
- [`math\linear\glms_euler_zxy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L16603) — Создать кватернион из углов вращения в порядке `z, x, y` в правой системе координат — рыскание, крен, тангаж.
- [`math\linear\glms_euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L16613) — Создать кватернион из углов вращения в порядке `z, y, x` — рыскание, тангаж, крен.
- [`math\linear\glms_euler_zyx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L16618) — Создать кватернион из углов вращения в порядке `z, y, x` в левой системе координат — рыскание, тангаж, крен.
- [`math\linear\glms_euler_zyx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L16623) — Создать кватернион из углов вращения в порядке `z, y, x` в правой системе координат — рыскание, тангаж, крен.
- [`math\linear\glms_mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L17623)
- [`math\linear\glms_mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L17648)
- [`math\linear\glms_quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L19298)
- [`math\linear\glms_quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L19303)
- [`math\linear\glms_quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L19308)
- [`math\linear\glms_quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L19313)
- [`math\linear\mat4x4_from_quat`](../../docs/core_catalog/bindings/math.lm2#L41147)
- [`math\linear\mat4x4o_mul_quat`](../../docs/core_catalog/bindings/math.lm2#L41170)
- [`math\linear\qf16_to_matrix`](../../docs/core_catalog/bindings/math.lm2#L40312)
- [`math\linear\quat_from_mat4x4`](../../docs/core_catalog/bindings/math.lm2#L41236)


<a id="family-arithmetic"></a>
### Арифметика

| Аргументы | Назначение и использование |
| --- | --- |
| `p`, `q`, `r` | Кватернионы cglm/linmath имеют порядок `[x, y, z, w]`; `qf16` хранит Q16.16 в полях `a, b, c, d`, где `a` — действительная часть. В linmath `quat_conj`/`quat_mul` аргумент `r` — результат, а в `quat_mul_vec3` — выходной vec3. |
| `dest` | Результат операции; у `glms_*` он возвращается значением. Нормализация без отдельного назначения меняет `q`. |
| `angle`, `axis`, `x`, `y`, `z` | Ось задаётся вектором либо тремя компонентами; угол поворота — в радианах. |
| `s`, `power`, `weight` | Множитель, показатель степени либо вес усреднения; в `qf16_*` эти значения также имеют формат Q16.16. |

- [`math\linear\quat`](../../docs/core_catalog/bindings/math.lm2#L10900) — Создать кватернион по отдельным компонентам оси.
- [`math\linear\quat_add`](../../docs/core_catalog/bindings/math.lm2#L18837) — Сложить кватернионы по компонентам и сохранить в `dest`.
- [`math\linear\quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L19424)
- [`math\linear\quat_dot`](../../docs/core_catalog/bindings/math.lm2#L18810) — Скалярное произведение двух кватернионов.
- [`math\linear\quat_imag`](../../docs/core_catalog/bindings/math.lm2#L19434) — Получить мнимую часть кватерниона.
- [`math\linear\quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L19338) — Получить длину мнимой части кватерниона.
- [`math\linear\quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L19439) — Получить нормализованную мнимую часть кватерниона.
- [`math\linear\quat_inv`](../../docs/core_catalog/bindings/math.lm2#L19444) — Обратить ненулевой кватернион.
- [`math\linear\quat_mul`](../../docs/core_catalog/bindings/math.lm2#L18842) — Перемножить два кватерниона по правилу Гамильтона и записать результат в `dest`.
- [`math\linear\quat_norm`](../../docs/core_catalog/bindings/math.lm2#L19343) — Получить норму кватерниона.
- [`math\linear\quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L19348)
- [`math\linear\quat_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L19469) — Нормализовать кватернион и записать результат в `dest`.
- [`math\linear\quat_real`](../../docs/core_catalog/bindings/math.lm2#L19353) — Получить вещественную часть кватерниона.
- [`math\linear\quat_sub`](../../docs/core_catalog/bindings/math.lm2#L18847) — Покомпонентно вычесть два кватерниона и записать результат в `dest`.
- [`math\linear\quatv`](../../docs/core_catalog/bindings/math.lm2#L11306) — Создать кватернион по вектору оси.
- [`math\linear\versor_print`](../../docs/core_catalog/bindings/math.lm2#L13230)
- [`math\linear\glmc_quat`](../../docs/core_catalog/bindings/math.lm2#L10895)
- [`math\linear\glmc_quat_add`](../../docs/core_catalog/bindings/math.lm2#L18822)
- [`math\linear\glmc_quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L19369)
- [`math\linear\glmc_quat_dot`](../../docs/core_catalog/bindings/math.lm2#L18785)
- [`math\linear\glmc_quat_imag`](../../docs/core_catalog/bindings/math.lm2#L19379)
- [`math\linear\glmc_quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L19248)
- [`math\linear\glmc_quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L19384)
- [`math\linear\glmc_quat_inv`](../../docs/core_catalog/bindings/math.lm2#L19389)
- [`math\linear\glmc_quat_mul`](../../docs/core_catalog/bindings/math.lm2#L18827)
- [`math\linear\glmc_quat_norm`](../../docs/core_catalog/bindings/math.lm2#L19253)
- [`math\linear\glmc_quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L19258)
- [`math\linear\glmc_quat_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L19414)
- [`math\linear\glmc_quat_real`](../../docs/core_catalog/bindings/math.lm2#L19263)
- [`math\linear\glmc_quat_sub`](../../docs/core_catalog/bindings/math.lm2#L18832)
- [`math\linear\glmc_quatv`](../../docs/core_catalog/bindings/math.lm2#L11301)
- [`math\linear\glmc_versor_print`](../../docs/core_catalog/bindings/math.lm2#L13160)
- [`math\linear\glms_quat`](../../docs/core_catalog/bindings/math.lm2#L8157) — Создать кватернион по отдельным компонентам оси.
- [`math\linear\glms_quat_`](../../docs/core_catalog/bindings/math.lm2#L16934)
- [`math\linear\glms_quat_add`](../../docs/core_catalog/bindings/math.lm2#L18790)
- [`math\linear\glms_quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L19278)
- [`math\linear\glms_quat_dot`](../../docs/core_catalog/bindings/math.lm2#L18795)
- [`math\linear\glms_quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L19283)
- [`math\linear\glms_quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L19288)
- [`math\linear\glms_quat_inv`](../../docs/core_catalog/bindings/math.lm2#L19293)
- [`math\linear\glms_quat_mul`](../../docs/core_catalog/bindings/math.lm2#L18800)
- [`math\linear\glms_quat_norm`](../../docs/core_catalog/bindings/math.lm2#L19318)
- [`math\linear\glms_quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L19323)
- [`math\linear\glms_quat_sub`](../../docs/core_catalog/bindings/math.lm2#L18805)
- [`math\linear\glms_quatv`](../../docs/core_catalog/bindings/math.lm2#L9138) — Создать кватернион по вектору оси.
- [`math\linear\glms_versor_print`](../../docs/core_catalog/bindings/math.lm2#L13195)
- [`math\linear\qf16_add`](../../docs/core_catalog/bindings/math.lm2#L40324)
- [`math\linear\qf16_avg`](../../docs/core_catalog/bindings/math.lm2#L40136)
- [`math\linear\qf16_conj`](../../docs/core_catalog/bindings/math.lm2#L40302)
- [`math\linear\qf16_div_s`](../../docs/core_catalog/bindings/math.lm2#L40091)
- [`math\linear\qf16_dot`](../../docs/core_catalog/bindings/math.lm2#L40375)
- [`math\linear\qf16_from_v3d`](../../docs/core_catalog/bindings/math.lm2#L40108)
- [`math\linear\qf16_mul`](../../docs/core_catalog/bindings/math.lm2#L40329)
- [`math\linear\qf16_mul_s`](../../docs/core_catalog/bindings/math.lm2#L40096)
- [`math\linear\qf16_norm`](../../docs/core_catalog/bindings/math.lm2#L40364)
- [`math\linear\qf16_normalize`](../../docs/core_catalog/bindings/math.lm2#L40307)
- [`math\linear\qf16_pow`](../../docs/core_catalog/bindings/math.lm2#L40079)
- [`math\linear\qf16_to_v3d`](../../docs/core_catalog/bindings/math.lm2#L40424)
- [`math\linear\quat_conj`](../../docs/core_catalog/bindings/math.lm2#L41348)
- [`math\linear\linmath\quat_mul`](../../docs/core_catalog/bindings/math.lm2#L41337)
- [`math\linear\quat_mul_vec3`](../../docs/core_catalog/bindings/math.lm2#L41360)


<a id="family-rotation"></a>
### Поворот

| Аргументы | Назначение и использование |
| --- | --- |
| `q`, `ori` | Кватернион поворота `[x, y, z, w]`. |
| `v`, `a`, `b`, `from`, `to`, `dir`, `up`, `eye`, `pivot`, `axis` | Трёхкомпонентные векторы: вращаемый вектор, исходное/целевое направление, направление вверх, положение камеры, центр или ось поворота. |
| `m`, `model` | Матрица преобразования 4 × 4. Формы вращения без отдельного назначения меняют переданную матрицу. |
| `angle` | Угол поворота в радианах. |
| `dest`, `r` | Результирующий вектор, кватернион или матрица соответствующего типа. |

- [`math\linear\quat_angle`](../../docs/core_catalog/bindings/math.lm2#L19328) — Получить угол кватерниона.
- [`math\linear\quat_axis`](../../docs/core_catalog/bindings/math.lm2#L19419)
- [`math\linear\quat_for`](../../docs/core_catalog/bindings/math.lm2#L17012) — Создать кватернион ориентации по направлению взгляда.
- [`math\linear\quat_forp`](../../docs/core_catalog/bindings/math.lm2#L17483) — Создать кватернион ориентации взгляда по исходной и целевой позициям.
- [`math\linear\quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L16147) — Вычислить кватернион поворота вектора `A` в `B`.
- [`math\linear\quat_look`](../../docs/core_catalog/bindings/math.lm2#L17441) — Создать матрицу вида, используя кватернион для ориентации камеры.
- [`math\linear\quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L18040) — Повернуть существующую матрицу преобразования кватернионом.
- [`math\linear\quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L18062) — Повернуть существующую матрицу преобразования кватернионом вокруг опорной точки.
- [`math\linear\quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L18067) — Повернуть новую матрицу преобразования кватернионом вокруг опорной точки.
- [`math\linear\quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L19503) — Повернуть вектор кватернионом.
- [`math\linear\glmc_quat_angle`](../../docs/core_catalog/bindings/math.lm2#L19238)
- [`math\linear\glmc_quat_axis`](../../docs/core_catalog/bindings/math.lm2#L19364)
- [`math\linear\glmc_quat_for`](../../docs/core_catalog/bindings/math.lm2#L17007)
- [`math\linear\glmc_quat_forp`](../../docs/core_catalog/bindings/math.lm2#L17478)
- [`math\linear\glmc_quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L15322)
- [`math\linear\glmc_quat_look`](../../docs/core_catalog/bindings/math.lm2#L17436)
- [`math\linear\glmc_quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L18035)
- [`math\linear\glmc_quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L18744)
- [`math\linear\glmc_quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L18052)
- [`math\linear\glmc_quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L17453)
- [`math\linear\glms_quat_angle`](../../docs/core_catalog/bindings/math.lm2#L19268)
- [`math\linear\glms_quat_axis`](../../docs/core_catalog/bindings/math.lm2#L19273)
- [`math\linear\glms_quat_for`](../../docs/core_catalog/bindings/math.lm2#L16995)
- [`math\linear\glms_quat_forp`](../../docs/core_catalog/bindings/math.lm2#L17465)
- [`math\linear\glms_quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L14678)
- [`math\linear\glms_quat_look`](../../docs/core_catalog/bindings/math.lm2#L17424)
- [`math\linear\glms_quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L18023)
- [`math\linear\glms_quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L18057)
- [`math\linear\glms_quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L19480)
- [`math\linear\glms_quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L19491)
- [`math\linear\qf16_from_axis_angle`](../../docs/core_catalog/bindings/math.lm2#L40050)
- [`math\linear\qf16_rotate`](../../docs/core_catalog/bindings/math.lm2#L40354)
- [`math\linear\linmath\quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L40961)


<a id="family-construction"></a>
### Создание и представление

| Аргументы | Назначение и использование |
| --- | --- |
| `x`, `y`, `z`, `w` | Компоненты кватерниона: векторная часть `x, y, z`, действительная часть `w`. |
| `q`, `src`, `dest` | Исходный кватернион и назначение при копировании; `identity` записывает единичный кватернион. |
| `count` | Число кватернионов в массиве для `identity_array`. |

- [`math\linear\quat_copy`](../../docs/core_catalog/bindings/math.lm2#L19429) — Скопировать один кватернион в другой.
- [`math\linear\quat_identity`](../../docs/core_catalog/bindings/math.lm2#L19333) — Сделать указанный кватернион единичным.
- [`math\linear\quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L13832) — Заполнить массив кватернионов единичными кватернионами.
- [`math\linear\quat_init`](../../docs/core_catalog/bindings/math.lm2#L10919) — Инициализировать кватернион исходными значениями.
- [`math\linear\quat_make`](../../docs/core_catalog/bindings/math.lm2#L13712) — Создать кватернион из данных по указателю.
- [`math\linear\glmc_quat_copy`](../../docs/core_catalog/bindings/math.lm2#L19374)
- [`math\linear\glmc_quat_identity`](../../docs/core_catalog/bindings/math.lm2#L19243)
- [`math\linear\glmc_quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L13822)
- [`math\linear\glmc_quat_init`](../../docs/core_catalog/bindings/math.lm2#L10914)
- [`math\linear\glmc_quat_make`](../../docs/core_catalog/bindings/math.lm2#L13647)
- [`math\linear\glms_quat_identity`](../../docs/core_catalog/bindings/math.lm2#L13932)
- [`math\linear\glms_quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L13827)
- [`math\linear\glms_quat_init`](../../docs/core_catalog/bindings/math.lm2#L8734)
- [`math\linear\glms_quat_make`](../../docs/core_catalog/bindings/math.lm2#L21151)
- [`math\linear\linmath\quat_identity`](../../docs/core_catalog/bindings/math.lm2#L41225)


<a id="family-interpolate"></a>
### Интерполяция

| Аргументы | Назначение и использование |
| --- | --- |
| `from`, `to`, `q`, `r` | Два кватерниона, между которыми выполняется интерполяция. |
| `t` | Параметр интерполяции: 0 соответствует первому, 1 — второму кватерниону. |
| `dest` | Результат интерполяции; `glms_*` возвращает его значением. |

- [`math\linear\quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L12508) — Выполнить линейную интерполяцию LERP между двумя кватернионами.
- [`math\linear\quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L12513) — Выполнить линейную интерполяцию LERP между двумя кватернионами.
- [`math\linear\quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L12518) — Интерполировать два кватерниона по кратчайшему пути вращения нормализованной линейной интерполяцией NLERP.
- [`math\linear\quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L12523) — Выполнить сферическую линейную интерполяцию SLERP между двумя кватернионами.
- [`math\linear\quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L12528) — Выполнить сферическую линейную интерполяцию SLERP между двумя кватернионами по длинному пути.
- [`math\linear\glmc_quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L12433)
- [`math\linear\glmc_quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L12438)
- [`math\linear\glmc_quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L12690)
- [`math\linear\glmc_quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L12695)
- [`math\linear\glmc_quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L12700)
- [`math\linear\glms_quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L12775)
- [`math\linear\glms_quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L12780)
- [`math\linear\glms_quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L12785)
- [`math\linear\glms_quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L12790)
- [`math\linear\glms_quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L12795)


[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
