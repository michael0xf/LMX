# Перенос, поворот и масштаб

Перенос, поворот и масштаб — библиотека cglm.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\linear`.

Перенос, поворот и масштаб строят или изменяют матрицу преобразования. Операции с суффиксом `_to` записывают результат в отдельное назначение. При составлении преобразований порядок умножения определяет конечное положение точки.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L9029) | Векторы, матрицы, кватернионы и преобразования для графики. |

<a id="purpose-transforms"></a>
## Перенос, поворот и масштаб

Аффинные преобразования и разложение преобразования на перенос, поворот и масштаб.


<a id="family-decompose"></a>
### Параметры готового преобразования

| Аргументы | Назначение и использование |
| --- | --- |
| `m` | Исходная матрица преобразования 4 × 4. |
| `t`, `r`, `s` | Выходные компоненты разложения: перенос, поворот и масштаб; `s` содержит три коэффициента масштаба. |

- [`math\linear\decompose`](../../docs/core_catalog/bindings/math.lm2#L47809) — Разложить аффинное преобразование.
- [`math\linear\decompose_rs`](../../docs/core_catalog/bindings/math.lm2#L47810) — Выделить матрицу вращения `mat4` и вектор масштаба `[Sx, Sy, Sz]`; входная матрица должна быть без проекции.
- [`math\linear\decompose_scalev`](../../docs/core_catalog/bindings/math.lm2#L47811)
- [`math\linear\glmc_decompose`](../../docs/core_catalog/bindings/math.lm2#L47919)
- [`math\linear\glmc_decompose_rs`](../../docs/core_catalog/bindings/math.lm2#L47920)
- [`math\linear\glmc_decompose_scalev`](../../docs/core_catalog/bindings/math.lm2#L47921)
- [`math\linear\glms_decompose`](../../docs/core_catalog/bindings/math.lm2#L48662) — Разложить аффинное преобразование.
- [`math\linear\glms_decompose_rs`](../../docs/core_catalog/bindings/math.lm2#L48663) — Выделить матрицу вращения `mat4` и вектор масштаба `[Sx, Sy, Sz]`; входная матрица должна быть без проекции.
- [`math\linear\glms_decompose_scalev`](../../docs/core_catalog/bindings/math.lm2#L48664)


<a id="family-rotation"></a>
### Поворот

| Аргументы | Назначение и использование |
| --- | --- |
| `m` | Матрица 4 × 4 (для `rotate2d` — 3 × 3). В формах без отдельного назначения поворот меняет её на месте. |
| `angle`, `rad`, `angles` | Угол или три угла Euler в радианах. |
| `axis`, `pivot` | Трёхкомпонентная ось и центр поворота. |
| `ord` | Порядок осей Euler для операции с явным выбором порядка. |
| `dest` | Место для результирующей матрицы; `glms_*` возвращает её значением. |

- [`math\linear\euler`](../../docs/core_catalog/bindings/math.lm2#L47846) — Построить матрицу вращения из углов Euler.
- [`math\linear\euler_angles`](../../docs/core_catalog/bindings/math.lm2#L47847) — Извлечь углы Эйлера в радианах в порядке xyz.
- [`math\linear\euler_by_order`](../../docs/core_catalog/bindings/math.lm2#L47848) — Построить матрицу вращения из углов Euler.
- [`math\linear\euler_order`](../../docs/core_catalog/bindings/math.lm2#L47849)
- [`math\linear\euler_xyz`](../../docs/core_catalog/bindings/math.lm2#L47850) — Построить матрицу вращения из углов Euler.
- [`math\linear\euler_xzy`](../../docs/core_catalog/bindings/math.lm2#L47854) — Построить матрицу вращения из углов Euler.
- [`math\linear\euler_yxz`](../../docs/core_catalog/bindings/math.lm2#L47858) — Построить матрицу вращения из углов Euler.
- [`math\linear\euler_yzx`](../../docs/core_catalog/bindings/math.lm2#L47862) — Построить матрицу вращения из углов Euler.
- [`math\linear\euler_zxy`](../../docs/core_catalog/bindings/math.lm2#L47866) — Построить матрицу вращения из углов Euler.
- [`math\linear\euler_zyx`](../../docs/core_catalog/bindings/math.lm2#L47870) — Построить матрицу вращения из углов Euler.
- [`math\linear\rotate`](../../docs/core_catalog/bindings/math.lm2#L49869) — Повернуть существующую матрицу преобразования вокруг заданной оси на заданный угол с центром в начале координат (0,0,0).
- [`math\linear\rotate2d`](../../docs/core_catalog/bindings/math.lm2#L49870) — Повернуть существующую матрицу 2D-преобразования вокруг оси Z на заданный угол на месте.
- [`math\linear\rotate2d_make`](../../docs/core_catalog/bindings/math.lm2#L49871) — Создать матрицу вращения на заданный угол вокруг оси Z.
- [`math\linear\rotate2d_to`](../../docs/core_catalog/bindings/math.lm2#L49872) — Повернуть существующую матрицу 2D-преобразования вокруг оси Z на заданный угол и записать результат в `dest`.
- [`math\linear\rotate_at`](../../docs/core_catalog/bindings/math.lm2#L49873) — Повернуть существующее преобразование вокруг заданной оси на заданный угол с указанным центром вращения.
- [`math\linear\rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L49874) — Создать матрицу вращения по углу и оси вокруг заданной точки.
- [`math\linear\rotate_make`](../../docs/core_catalog/bindings/math.lm2#L49875) — Создать матрицу вращения по углу и оси.
- [`math\linear\rotate_x`](../../docs/core_catalog/bindings/math.lm2#L49876) — Повернуть существующую матрицу преобразования вокруг оси X на заданный угол и записать результат в `dest`.
- [`math\linear\rotate_y`](../../docs/core_catalog/bindings/math.lm2#L49877) — Повернуть существующую матрицу преобразования вокруг оси Y на заданный угол и записать результат в `dest`.
- [`math\linear\rotate_z`](../../docs/core_catalog/bindings/math.lm2#L49878) — Повернуть существующую матрицу преобразования вокруг оси Z на заданный угол и записать результат в `dest`.
- [`math\linear\rotated`](../../docs/core_catalog/bindings/math.lm2#L49879) — Повернуть существующую матрицу преобразования вокруг заданной оси на заданный угол.
- [`math\linear\rotated2d`](../../docs/core_catalog/bindings/math.lm2#L49880) — Повернуть существующую матрицу преобразования на заданный угол.
- [`math\linear\rotated_at`](../../docs/core_catalog/bindings/math.lm2#L49881) — Повернуть существующее преобразование вокруг заданной оси на заданный угол с указанным центром вращения.
- [`math\linear\rotated_x`](../../docs/core_catalog/bindings/math.lm2#L49882) — Повернуть существующую матрицу преобразования вокруг оси X на заданный угол и записать результат в `dest`.
- [`math\linear\rotated_y`](../../docs/core_catalog/bindings/math.lm2#L49883) — Повернуть существующую матрицу преобразования вокруг оси Y на заданный угол и записать результат в `dest`.
- [`math\linear\rotated_z`](../../docs/core_catalog/bindings/math.lm2#L49884) — Повернуть существующую матрицу преобразования вокруг оси Z на заданный угол и записать результат в `dest`.
- [`math\linear\spin`](../../docs/core_catalog/bindings/math.lm2#L49907) — Повернуть существующую матрицу преобразования вокруг собственной заданной оси на заданный угол, независимо от положения.
- [`math\linear\spinned`](../../docs/core_catalog/bindings/math.lm2#L49908) — Повернуть существующую матрицу преобразования вокруг собственной заданной оси на заданный угол, независимо от положения.
- [`math\linear\glmc_euler`](../../docs/core_catalog/bindings/math.lm2#L47953)
- [`math\linear\glmc_euler_angles`](../../docs/core_catalog/bindings/math.lm2#L47954)
- [`math\linear\glmc_euler_by_order`](../../docs/core_catalog/bindings/math.lm2#L47955)
- [`math\linear\glmc_euler_xyz`](../../docs/core_catalog/bindings/math.lm2#L47956)
- [`math\linear\glmc_euler_xzy`](../../docs/core_catalog/bindings/math.lm2#L47958)
- [`math\linear\glmc_euler_yxz`](../../docs/core_catalog/bindings/math.lm2#L47960)
- [`math\linear\glmc_euler_yzx`](../../docs/core_catalog/bindings/math.lm2#L47962)
- [`math\linear\glmc_euler_zxy`](../../docs/core_catalog/bindings/math.lm2#L47964)
- [`math\linear\glmc_euler_zyx`](../../docs/core_catalog/bindings/math.lm2#L47966)
- [`math\linear\glmc_rotate`](../../docs/core_catalog/bindings/math.lm2#L48367)
- [`math\linear\glmc_rotate2d`](../../docs/core_catalog/bindings/math.lm2#L48368)
- [`math\linear\glmc_rotate2d_make`](../../docs/core_catalog/bindings/math.lm2#L48369)
- [`math\linear\glmc_rotate2d_to`](../../docs/core_catalog/bindings/math.lm2#L48370)
- [`math\linear\glmc_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L48371)
- [`math\linear\glmc_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L48372)
- [`math\linear\glmc_rotate_make`](../../docs/core_catalog/bindings/math.lm2#L48373)
- [`math\linear\glmc_rotate_x`](../../docs/core_catalog/bindings/math.lm2#L48374)
- [`math\linear\glmc_rotate_y`](../../docs/core_catalog/bindings/math.lm2#L48375)
- [`math\linear\glmc_rotate_z`](../../docs/core_catalog/bindings/math.lm2#L48376)
- [`math\linear\glmc_rotated`](../../docs/core_catalog/bindings/math.lm2#L48377)
- [`math\linear\glmc_rotated_at`](../../docs/core_catalog/bindings/math.lm2#L48378)
- [`math\linear\glmc_rotated_x`](../../docs/core_catalog/bindings/math.lm2#L48379)
- [`math\linear\glmc_rotated_y`](../../docs/core_catalog/bindings/math.lm2#L48380)
- [`math\linear\glmc_rotated_z`](../../docs/core_catalog/bindings/math.lm2#L48381)
- [`math\linear\glmc_spin`](../../docs/core_catalog/bindings/math.lm2#L48396)
- [`math\linear\glmc_spinned`](../../docs/core_catalog/bindings/math.lm2#L48397)
- [`math\linear\glms_euler_angles`](../../docs/core_catalog/bindings/math.lm2#L48666) — Извлечь углы Эйлера в радианах в порядке xyz.
- [`math\linear\glms_euler_by_order`](../../docs/core_catalog/bindings/math.lm2#L48667) — Построить матрицу вращения из углов Euler.
- [`math\linear\glms_euler_xyz`](../../docs/core_catalog/bindings/math.lm2#L48668) — Построить матрицу вращения из углов Euler.
- [`math\linear\glms_euler_xzy`](../../docs/core_catalog/bindings/math.lm2#L48672) — Построить матрицу вращения из углов Euler.
- [`math\linear\glms_euler_yxz`](../../docs/core_catalog/bindings/math.lm2#L48676) — Построить матрицу вращения из углов Euler.
- [`math\linear\glms_euler_yzx`](../../docs/core_catalog/bindings/math.lm2#L48680) — Построить матрицу вращения из углов Euler.
- [`math\linear\glms_euler_zxy`](../../docs/core_catalog/bindings/math.lm2#L48684) — Построить матрицу вращения из углов Euler.
- [`math\linear\glms_euler_zyx`](../../docs/core_catalog/bindings/math.lm2#L48688) — Построить матрицу вращения из углов Euler.
- [`math\linear\glms_rotate`](../../docs/core_catalog/bindings/math.lm2#L49099) — Повернуть существующую матрицу преобразования вокруг заданной оси на заданный угол.
- [`math\linear\glms_rotate2d`](../../docs/core_catalog/bindings/math.lm2#L49100) — Повернуть существующую матрицу 2D-преобразования вокруг заданной оси на заданный угол.
- [`math\linear\glms_rotate2d_make`](../../docs/core_catalog/bindings/math.lm2#L49101) — Создать матрицу двумерного вращения по углу.
- [`math\linear\glms_rotate2d_to`](../../docs/core_catalog/bindings/math.lm2#L49102) — Повернуть существующую матрицу 2D-преобразования вокруг заданной оси на заданный угол.
- [`math\linear\glms_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L49103) — Повернуть существующее преобразование вокруг заданной оси на заданный угол с указанным центром вращения.
- [`math\linear\glms_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L49104) — Создать матрицу вращения по углу и оси вокруг заданной точки.
- [`math\linear\glms_rotate_make`](../../docs/core_catalog/bindings/math.lm2#L49105) — Создать матрицу вращения по углу и оси.
- [`math\linear\glms_rotate_x`](../../docs/core_catalog/bindings/math.lm2#L49106) — Повернуть существующую матрицу преобразования вокруг оси X на заданный угол и записать результат в `dest`.
- [`math\linear\glms_rotate_y`](../../docs/core_catalog/bindings/math.lm2#L49107) — Повернуть существующую матрицу преобразования вокруг оси Y на заданный угол и записать результат в `dest`.
- [`math\linear\glms_rotate_z`](../../docs/core_catalog/bindings/math.lm2#L49108) — Повернуть существующую матрицу преобразования вокруг оси Z на заданный угол и записать результат в `dest`.
- [`math\linear\glms_rotated`](../../docs/core_catalog/bindings/math.lm2#L49109) — Повернуть существующую матрицу преобразования вокруг заданной оси на заданный угол.
- [`math\linear\glms_rotated_at`](../../docs/core_catalog/bindings/math.lm2#L49110) — Повернуть существующее преобразование вокруг заданной оси на заданный угол с указанным центром вращения.
- [`math\linear\glms_rotated_x`](../../docs/core_catalog/bindings/math.lm2#L49111) — Повернуть существующую матрицу преобразования вокруг оси X на заданный угол и записать результат в `dest`.
- [`math\linear\glms_rotated_y`](../../docs/core_catalog/bindings/math.lm2#L49112) — Повернуть существующую матрицу преобразования вокруг оси Y на заданный угол и записать результат в `dest`.
- [`math\linear\glms_rotated_z`](../../docs/core_catalog/bindings/math.lm2#L49113) — Повернуть существующую матрицу преобразования вокруг оси Z на заданный угол и записать результат в `dest`.
- [`math\linear\glms_spin`](../../docs/core_catalog/bindings/math.lm2#L49126) — Повернуть существующую матрицу преобразования вокруг собственной заданной оси на заданный угол, независимо от положения.
- [`math\linear\glms_spinned`](../../docs/core_catalog/bindings/math.lm2#L49127) — Повернуть существующую матрицу преобразования вокруг собственной заданной оси на заданный угол, независимо от положения.


<a id="family-composition"></a>
### Составление и обращение преобразований

| Аргументы | Назначение и использование |
| --- | --- |
| `m1`, `m2` | Матрицы преобразований 4 × 4, перемножаемые в порядке `m1 × m2`. |
| `dest` | Матрица результата; `glms_*` возвращает структуру значением. |
| `mat`, `m` | Матрица для обращения на месте. Быстрые формы для жёсткого преобразования рассчитаны на поворот и перенос. |

- [`math\linear\inv_tr`](../../docs/core_catalog/bindings/math.lm2#L49381) — Обратить матрицу ортонормального вращения и переноса твёрдого тела.
- [`math\linear\mul`](../../docs/core_catalog/bindings/math.lm2#L49675) — Выполнить умножение, аналогичное `glm_mat4_mul`, с учётом аффинного преобразования.
- [`math\linear\mul_rot`](../../docs/core_catalog/bindings/math.lm2#L49676) — Выполнить умножение, аналогичное `glm_mat4_mul`, с учётом аффинного преобразования.
- [`math\linear\glmc_inv_tr`](../../docs/core_catalog/bindings/math.lm2#L47979)
- [`math\linear\glmc_mul`](../../docs/core_catalog/bindings/math.lm2#L48214)
- [`math\linear\glmc_mul_rot`](../../docs/core_catalog/bindings/math.lm2#L48215)
- [`math\linear\glms_inv_tr`](../../docs/core_catalog/bindings/math.lm2#L48702) — Обратить матрицу ортонормального вращения и переноса твёрдого тела.
- [`math\linear\glms_mul`](../../docs/core_catalog/bindings/math.lm2#L48945) — Выполнить умножение, аналогичное `glms_mat4_mul`, с учётом аффинного преобразования.
- [`math\linear\glms_mul_rot`](../../docs/core_catalog/bindings/math.lm2#L48946) — Выполнить умножение, аналогичное `glm_mat4_mul`, с учётом аффинного преобразования.


<a id="family-scaling"></a>
### Масштаб

| Аргументы | Назначение и использование |
| --- | --- |
| `m` | Матрица преобразования; `scale` меняет её на месте, `scale_make` строит матрицу масштаба. |
| `v`, `s` | `v` задаёт масштаб по осям (два или три компонента), `s` — одинаковый масштаб по всем осям. |
| `dest` | Отдельная матрица результата в формах `_to`; `glms_*` возвращает матрицу значением. |

- [`math\linear\scale`](../../docs/core_catalog/bindings/math.lm2#L49885) — Масштабировать существующую матрицу преобразования вектором `v` на месте.
- [`math\linear\scale2d`](../../docs/core_catalog/bindings/math.lm2#L49886) — Масштабировать существующую матрицу 2D-преобразования вектором `v` на месте.
- [`math\linear\scale2d_make`](../../docs/core_catalog/bindings/math.lm2#L49887) — Создать матрицу двумерного масштабирования по вектору `v`.
- [`math\linear\scale2d_to`](../../docs/core_catalog/bindings/math.lm2#L49888) — Масштабировать существующую матрицу 2D-преобразования вектором `v` и записать результат в `dest`.
- [`math\linear\scale2d_uni`](../../docs/core_catalog/bindings/math.lm2#L49889) — Равномерно масштабировать существующую матрицу двумерного преобразования с `v = [s, s]`, сохранив результат в той же матрице.
- [`math\linear\scale_make`](../../docs/core_catalog/bindings/math.lm2#L49890) — Создать матрицу масштабирования по вектору `v`.
- [`math\linear\scale_to`](../../docs/core_catalog/bindings/math.lm2#L49891) — Масштабировать существующую матрицу преобразования вектором `v` и записать результат в `dest`.
- [`math\linear\scale_uni`](../../docs/core_catalog/bindings/math.lm2#L49892) — Равномерно масштабировать существующую матрицу преобразования с `v = [s, s, s]`, сохранив результат в той же матрице.
- [`math\linear\scaled2d`](../../docs/core_catalog/bindings/math.lm2#L49893) — Масштабировать существующую матрицу 2D-преобразования вектором `v`.
- [`math\linear\scaled2d_uni`](../../docs/core_catalog/bindings/math.lm2#L49894) — Равномерно масштабировать существующую матрицу двумерного преобразования с `v = [s, s]`.
- [`math\linear\uniscaled`](../../docs/core_catalog/bindings/math.lm2#L49930) — Проверить, что матрица масштабирует равномерно.
- [`math\linear\glmc_scale`](../../docs/core_catalog/bindings/math.lm2#L48382)
- [`math\linear\glmc_scale2d`](../../docs/core_catalog/bindings/math.lm2#L48383)
- [`math\linear\glmc_scale2d_make`](../../docs/core_catalog/bindings/math.lm2#L48384)
- [`math\linear\glmc_scale2d_to`](../../docs/core_catalog/bindings/math.lm2#L48385)
- [`math\linear\glmc_scale2d_uni`](../../docs/core_catalog/bindings/math.lm2#L48386)
- [`math\linear\glmc_scale_make`](../../docs/core_catalog/bindings/math.lm2#L48387)
- [`math\linear\glmc_scale_to`](../../docs/core_catalog/bindings/math.lm2#L48388)
- [`math\linear\glmc_scale_uni`](../../docs/core_catalog/bindings/math.lm2#L48389)
- [`math\linear\glmc_uniscaled`](../../docs/core_catalog/bindings/math.lm2#L48414)
- [`math\linear\glms_scale`](../../docs/core_catalog/bindings/math.lm2#L49114) — Масштабировать существующую матрицу преобразования вектором `v` на месте.
- [`math\linear\glms_scale2d`](../../docs/core_catalog/bindings/math.lm2#L49115) — Масштабировать существующую матрицу 2D-преобразования вектором `v` на месте.
- [`math\linear\glms_scale2d_make`](../../docs/core_catalog/bindings/math.lm2#L49116) — Создать матрицу двумерного масштабирования по вектору `v`.
- [`math\linear\glms_scale2d_uni`](../../docs/core_catalog/bindings/math.lm2#L49117) — Равномерно масштабировать матрицу двумерного преобразования и вернуть результат.
- [`math\linear\glms_scale_make`](../../docs/core_catalog/bindings/math.lm2#L49118) — Создать матрицу масштабирования по вектору `v`.
- [`math\linear\glms_scale_uni`](../../docs/core_catalog/bindings/math.lm2#L49119) — Равномерно масштабировать существующую матрицу преобразования с `v = [s, s, s]`, сохранив результат в той же матрице.
- [`math\linear\glms_uniscaled`](../../docs/core_catalog/bindings/math.lm2#L49141) — Проверить, что матрица масштабирует равномерно.


<a id="family-translation"></a>
### Перенос

| Аргументы | Назначение и использование |
| --- | --- |
| `m` | Матрица 4 × 4 (3 × 3 для двухмерных форм), которую дополняют переносом или заполняют в `_make`. |
| `v`, `x`, `y`, `z` | Вектор смещения либо его компонент по указанной оси. |
| `dest`, `to` | Отдельная матрица результата. У форм без назначения меняется `m`; `glms_*` возвращает матрицу значением. |

- [`math\linear\translate`](../../docs/core_catalog/bindings/math.lm2#L49911) — Добавить перенос на вектор `v` к существующей матрице преобразования на месте.
- [`math\linear\translate2d`](../../docs/core_catalog/bindings/math.lm2#L49912) — Добавить перенос на вектор `v` к существующей матрице 2D-преобразования на месте.
- [`math\linear\translate2d_make`](../../docs/core_catalog/bindings/math.lm2#L49913) — Создать матрицу двумерного переноса по вектору `v`.
- [`math\linear\translate2d_to`](../../docs/core_catalog/bindings/math.lm2#L49914) — Добавить перенос на вектор `v` к существующей матрице 2D-преобразования и записать результат в `dest`.
- [`math\linear\translate2d_x`](../../docs/core_catalog/bindings/math.lm2#L49915) — Добавить перенос по x к существующей матрице 2D-преобразования.
- [`math\linear\translate2d_y`](../../docs/core_catalog/bindings/math.lm2#L49916) — Добавить перенос по y к существующей матрице 2D-преобразования.
- [`math\linear\translate_make`](../../docs/core_catalog/bindings/math.lm2#L49917) — Создать матрицу переноса по вектору `v`.
- [`math\linear\translate_to`](../../docs/core_catalog/bindings/math.lm2#L49918) — Добавить перенос на вектор `v` к существующей матрице преобразования и записать результат в `dest`.
- [`math\linear\translate_x`](../../docs/core_catalog/bindings/math.lm2#L49919) — Добавить перенос по x к существующей матрице преобразования.
- [`math\linear\translate_y`](../../docs/core_catalog/bindings/math.lm2#L49920) — Добавить перенос по y к существующей матрице преобразования.
- [`math\linear\translate_z`](../../docs/core_catalog/bindings/math.lm2#L49921) — Добавить перенос по z к существующей матрице преобразования.
- [`math\linear\translated`](../../docs/core_catalog/bindings/math.lm2#L49922) — Добавить перенос на вектор `v` к существующей матрице преобразования на месте.
- [`math\linear\translated2d`](../../docs/core_catalog/bindings/math.lm2#L49923) — Добавить перенос на вектор `v` к существующей матрице преобразования на месте.
- [`math\linear\translated2d_x`](../../docs/core_catalog/bindings/math.lm2#L49924) — Добавить перенос по x к существующей матрице преобразования.
- [`math\linear\translated2d_y`](../../docs/core_catalog/bindings/math.lm2#L49925) — Добавить перенос по y к существующей матрице преобразования.
- [`math\linear\translated_to`](../../docs/core_catalog/bindings/math.lm2#L49926) — Добавить перенос на вектор `v` к существующей матрице преобразования и записать результат в `dest`.
- [`math\linear\translated_x`](../../docs/core_catalog/bindings/math.lm2#L49927) — Добавить перенос по x к существующей матрице преобразования.
- [`math\linear\translated_y`](../../docs/core_catalog/bindings/math.lm2#L49928) — Добавить перенос по y к существующей матрице преобразования.
- [`math\linear\translated_z`](../../docs/core_catalog/bindings/math.lm2#L49929) — Добавить перенос по z к существующей матрице преобразования.
- [`math\linear\glmc_translate`](../../docs/core_catalog/bindings/math.lm2#L48398)
- [`math\linear\glmc_translate2d`](../../docs/core_catalog/bindings/math.lm2#L48399)
- [`math\linear\glmc_translate2d_make`](../../docs/core_catalog/bindings/math.lm2#L48400)
- [`math\linear\glmc_translate2d_to`](../../docs/core_catalog/bindings/math.lm2#L48401)
- [`math\linear\glmc_translate2d_x`](../../docs/core_catalog/bindings/math.lm2#L48402)
- [`math\linear\glmc_translate2d_y`](../../docs/core_catalog/bindings/math.lm2#L48403)
- [`math\linear\glmc_translate_make`](../../docs/core_catalog/bindings/math.lm2#L48404)
- [`math\linear\glmc_translate_to`](../../docs/core_catalog/bindings/math.lm2#L48405)
- [`math\linear\glmc_translate_x`](../../docs/core_catalog/bindings/math.lm2#L48406)
- [`math\linear\glmc_translate_y`](../../docs/core_catalog/bindings/math.lm2#L48407)
- [`math\linear\glmc_translate_z`](../../docs/core_catalog/bindings/math.lm2#L48408)
- [`math\linear\glmc_translated`](../../docs/core_catalog/bindings/math.lm2#L48409)
- [`math\linear\glmc_translated_to`](../../docs/core_catalog/bindings/math.lm2#L48410)
- [`math\linear\glmc_translated_x`](../../docs/core_catalog/bindings/math.lm2#L48411)
- [`math\linear\glmc_translated_y`](../../docs/core_catalog/bindings/math.lm2#L48412)
- [`math\linear\glmc_translated_z`](../../docs/core_catalog/bindings/math.lm2#L48413)
- [`math\linear\glms_translate`](../../docs/core_catalog/bindings/math.lm2#L49128) — Добавить перенос на вектор `v` к существующей матрице преобразования на месте.
- [`math\linear\glms_translate2d`](../../docs/core_catalog/bindings/math.lm2#L49129) — Добавить перенос на вектор `v` к существующей матрице 2D-преобразования на месте.
- [`math\linear\glms_translate2d_make`](../../docs/core_catalog/bindings/math.lm2#L49130) — Создать матрицу двумерного переноса по вектору `v`.
- [`math\linear\glms_translate2d_x`](../../docs/core_catalog/bindings/math.lm2#L49131) — Добавить перенос по x к существующей матрице 2D-преобразования.
- [`math\linear\glms_translate2d_y`](../../docs/core_catalog/bindings/math.lm2#L49132) — Добавить перенос по y к существующей матрице 2D-преобразования.
- [`math\linear\glms_translate_make`](../../docs/core_catalog/bindings/math.lm2#L49133) — Создать матрицу переноса по вектору `v`.
- [`math\linear\glms_translate_x`](../../docs/core_catalog/bindings/math.lm2#L49134) — Добавить перенос по x к существующей матрице преобразования.
- [`math\linear\glms_translate_y`](../../docs/core_catalog/bindings/math.lm2#L49135) — Добавить перенос по y к существующей матрице преобразования.
- [`math\linear\glms_translate_z`](../../docs/core_catalog/bindings/math.lm2#L49136) — Добавить перенос по z к существующей матрице преобразования.
- [`math\linear\glms_translated`](../../docs/core_catalog/bindings/math.lm2#L49137) — Добавить перенос на вектор `v` к существующей матрице преобразования на месте.
- [`math\linear\glms_translated_x`](../../docs/core_catalog/bindings/math.lm2#L49138) — Добавить перенос по x к существующей матрице преобразования.
- [`math\linear\glms_translated_y`](../../docs/core_catalog/bindings/math.lm2#L49139) — Добавить перенос по y к существующей матрице преобразования.
- [`math\linear\glms_translated_z`](../../docs/core_catalog/bindings/math.lm2#L49140) — Добавить перенос по z к существующей матрице преобразования.


[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
