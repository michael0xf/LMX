# Перенос, поворот и масштаб

Перенос, поворот и масштаб — библиотека cglm.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\linear`.

Перенос, поворот и масштаб строят или изменяют матрицу преобразования. Операции с суффиксом `_to` записывают результат в отдельное назначение. При составлении преобразований порядок умножения определяет конечное положение точки.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/extras_cglm.lm3) | Векторы, матрицы, кватернионы и преобразования для графики. |

<a id="purpose-transforms"></a>
## Перенос, поворот и масштаб

Аффинные преобразования и разложение преобразования на перенос, поворот и масштаб.


<a id="family-decompose"></a>
### Параметры готового преобразования

| Аргументы | Назначение и использование |
| --- | --- |
| `m` | Исходная матрица преобразования 4 × 4. |
| `t`, `r`, `s` | Выходные компоненты разложения: перенос, поворот и масштаб; `s` содержит три коэффициента масштаба. |

- [`math\linear\glm_decompose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21489) — Разложить аффинное преобразование.
- [`math\linear\glm_decompose_rs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21504) — Выделить матрицу вращения `mat4` и вектор масштаба `[Sx, Sy, Sz]`; входная матрица должна быть без проекции.
- [`math\linear\glm_decompose_scalev`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21518)
- [`math\linear\glmc_decompose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32724)
- [`math\linear\glmc_decompose_rs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32739)
- [`math\linear\glmc_decompose_scalev`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32753)
- [`math\linear\glms_decompose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42384) — Разложить аффинное преобразование.
- [`math\linear\glms_decompose_rs`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42399) — Выделить матрицу вращения `mat4` и вектор масштаба `[Sx, Sy, Sz]`; входная матрица должна быть без проекции.
- [`math\linear\glms_decompose_scalev`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42413)


<a id="family-rotation"></a>
### Поворот

| Аргументы | Назначение и использование |
| --- | --- |
| `m` | Матрица 4 × 4 (для `rotate2d` — 3 × 3). В формах без отдельного назначения поворот меняет её на месте. |
| `angle`, `rad`, `angles` | Угол или три угла Euler в радианах. |
| `axis`, `pivot` | Трёхкомпонентная ось и центр поворота. |
| `ord` | Порядок осей Euler для операции с явным выбором порядка. |
| `dest` | Место для результирующей матрицы; `glms_*` возвращает её значением. |

- [`math\linear\glm_euler`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21941) — Построить матрицу вращения из углов Euler.
- [`math\linear\glm_euler_angles`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21954) — Извлечь углы Эйлера в радианах в порядке xyz.
- [`math\linear\glm_euler_by_order`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21967) — Построить матрицу вращения из углов Euler.
- [`math\linear\glm_euler_order`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21981)
- [`math\linear\glm_euler_xyz`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21993) — Построить матрицу вращения из углов Euler.
- [`math\linear\glm_euler_xzy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22045) — Построить матрицу вращения из углов Euler.
- [`math\linear\glm_euler_yxz`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22097) — Построить матрицу вращения из углов Euler.
- [`math\linear\glm_euler_yzx`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22149) — Построить матрицу вращения из углов Euler.
- [`math\linear\glm_euler_zxy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22201) — Построить матрицу вращения из углов Euler.
- [`math\linear\glm_euler_zyx`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22253) — Построить матрицу вращения из углов Euler.
- [`math\linear\glm_rotate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28275) — Повернуть существующую матрицу преобразования вокруг заданной оси на заданный угол с центром в начале координат (0,0,0).
- [`math\linear\glm_rotate2d`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28289) — Повернуть существующую матрицу 2D-преобразования вокруг оси Z на заданный угол на месте.
- [`math\linear\glm_rotate2d_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28302) — Создать матрицу вращения на заданный угол вокруг оси Z.
- [`math\linear\glm_rotate2d_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28315) — Повернуть существующую матрицу 2D-преобразования вокруг оси Z на заданный угол и записать результат в `dest`.
- [`math\linear\glm_rotate_at`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28329) — Повернуть существующее преобразование вокруг заданной оси на заданный угол с указанным центром вращения.
- [`math\linear\glm_rotate_atm`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28344) — Создать матрицу вращения по углу и оси вокруг заданной точки.
- [`math\linear\glm_rotate_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28359) — Создать матрицу вращения по углу и оси.
- [`math\linear\glm_rotate_x`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28373) — Повернуть существующую матрицу преобразования вокруг оси X на заданный угол и записать результат в `dest`.
- [`math\linear\glm_rotate_y`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28387) — Повернуть существующую матрицу преобразования вокруг оси Y на заданный угол и записать результат в `dest`.
- [`math\linear\glm_rotate_z`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28401) — Повернуть существующую матрицу преобразования вокруг оси Z на заданный угол и записать результат в `dest`.
- [`math\linear\glm_rotated`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28415) — Повернуть существующую матрицу преобразования вокруг заданной оси на заданный угол.
- [`math\linear\glm_rotated2d`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28429) — Повернуть существующую матрицу преобразования на заданный угол.
- [`math\linear\glm_rotated_at`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28442) — Повернуть существующее преобразование вокруг заданной оси на заданный угол с указанным центром вращения.
- [`math\linear\glm_rotated_x`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28457) — Повернуть существующую матрицу преобразования вокруг оси X на заданный угол и записать результат в `dest`.
- [`math\linear\glm_rotated_y`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28471) — Повернуть существующую матрицу преобразования вокруг оси Y на заданный угол и записать результат в `dest`.
- [`math\linear\glm_rotated_z`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28485) — Повернуть существующую матрицу преобразования вокруг оси Z на заданный угол и записать результат в `dest`.
- [`math\linear\glm_spin`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28789) — Повернуть существующую матрицу преобразования вокруг собственной заданной оси на заданный угол, независимо от положения.
- [`math\linear\glm_spinned`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28803) — Повернуть существующую матрицу преобразования вокруг собственной заданной оси на заданный угол, независимо от положения.
- [`math\linear\glmc_euler`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32766)
- [`math\linear\glmc_euler_angles`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32779)
- [`math\linear\glmc_euler_by_order`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32792)
- [`math\linear\glmc_euler_xyz`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32806)
- [`math\linear\glmc_euler_xzy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32832)
- [`math\linear\glmc_euler_yxz`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32858)
- [`math\linear\glmc_euler_yzx`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32884)
- [`math\linear\glmc_euler_zxy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32910)
- [`math\linear\glmc_euler_zyx`](../../docs/core_catalog/bindings/extras_cglm.lm3#L32936)
- [`math\linear\glmc_rotate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38408)
- [`math\linear\glmc_rotate2d`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38422)
- [`math\linear\glmc_rotate2d_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38435)
- [`math\linear\glmc_rotate2d_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38448)
- [`math\linear\glmc_rotate_at`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38462)
- [`math\linear\glmc_rotate_atm`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38477)
- [`math\linear\glmc_rotate_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38492)
- [`math\linear\glmc_rotate_x`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38506)
- [`math\linear\glmc_rotate_y`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38520)
- [`math\linear\glmc_rotate_z`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38534)
- [`math\linear\glmc_rotated`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38548)
- [`math\linear\glmc_rotated_at`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38562)
- [`math\linear\glmc_rotated_x`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38577)
- [`math\linear\glmc_rotated_y`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38591)
- [`math\linear\glmc_rotated_z`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38605)
- [`math\linear\glmc_spin`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38805)
- [`math\linear\glmc_spinned`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38819)
- [`math\linear\glms_euler_angles`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42438) — Извлечь углы Эйлера в радианах в порядке xyz.
- [`math\linear\glms_euler_by_order`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42450) — Построить матрицу вращения из углов Euler.
- [`math\linear\glms_euler_xyz`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42463) — Построить матрицу вращения из углов Euler.
- [`math\linear\glms_euler_xzy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42511) — Построить матрицу вращения из углов Euler.
- [`math\linear\glms_euler_yxz`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42559) — Построить матрицу вращения из углов Euler.
- [`math\linear\glms_euler_yzx`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42607) — Построить матрицу вращения из углов Euler.
- [`math\linear\glms_euler_zxy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42655) — Построить матрицу вращения из углов Euler.
- [`math\linear\glms_euler_zyx`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42703) — Построить матрицу вращения из углов Euler.
- [`math\linear\glms_rotate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48098) — Повернуть существующую матрицу преобразования вокруг заданной оси на заданный угол.
- [`math\linear\glms_rotate2d`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48112) — Повернуть существующую матрицу 2D-преобразования вокруг заданной оси на заданный угол.
- [`math\linear\glms_rotate2d_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48125) — Создать матрицу двумерного вращения по углу.
- [`math\linear\glms_rotate2d_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48137) — Повернуть существующую матрицу 2D-преобразования вокруг заданной оси на заданный угол.
- [`math\linear\glms_rotate_at`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48150) — Повернуть существующее преобразование вокруг заданной оси на заданный угол с указанным центром вращения.
- [`math\linear\glms_rotate_atm`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48165) — Создать матрицу вращения по углу и оси вокруг заданной точки.
- [`math\linear\glms_rotate_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48179) — Создать матрицу вращения по углу и оси.
- [`math\linear\glms_rotate_x`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48192) — Повернуть существующую матрицу преобразования вокруг оси X на заданный угол и записать результат в `dest`.
- [`math\linear\glms_rotate_y`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48205) — Повернуть существующую матрицу преобразования вокруг оси Y на заданный угол и записать результат в `dest`.
- [`math\linear\glms_rotate_z`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48218) — Повернуть существующую матрицу преобразования вокруг оси Z на заданный угол и записать результат в `dest`.
- [`math\linear\glms_rotated`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48231) — Повернуть существующую матрицу преобразования вокруг заданной оси на заданный угол.
- [`math\linear\glms_rotated_at`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48245) — Повернуть существующее преобразование вокруг заданной оси на заданный угол с указанным центром вращения.
- [`math\linear\glms_rotated_x`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48260) — Повернуть существующую матрицу преобразования вокруг оси X на заданный угол и записать результат в `dest`.
- [`math\linear\glms_rotated_y`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48273) — Повернуть существующую матрицу преобразования вокруг оси Y на заданный угол и записать результат в `dest`.
- [`math\linear\glms_rotated_z`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48286) — Повернуть существующую матрицу преобразования вокруг оси Z на заданный угол и записать результат в `dest`.
- [`math\linear\glms_spin`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48453) — Повернуть существующую матрицу преобразования вокруг собственной заданной оси на заданный угол, независимо от положения.
- [`math\linear\glms_spinned`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48467) — Повернуть существующую матрицу преобразования вокруг собственной заданной оси на заданный угол, независимо от положения.


<a id="family-composition"></a>
### Составление и обращение преобразований

| Аргументы | Назначение и использование |
| --- | --- |
| `m1`, `m2` | Матрицы преобразований 4 × 4, перемножаемые в порядке `m1 × m2`. |
| `dest` | Матрица результата; `glms_*` возвращает структуру значением. |
| `mat`, `m` | Матрица для обращения на месте. Быстрые формы для жёсткого преобразования рассчитаны на поворот и перенос. |

- [`math\linear\glm_inv_tr`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22505) — Обратить матрицу ортонормального вращения и переноса твёрдого тела.
- [`math\linear\glm_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25915) — Выполнить умножение, аналогичное `glm_mat4_mul`, с учётом аффинного преобразования.
- [`math\linear\glm_mul_rot`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25929) — Выполнить умножение, аналогичное `glm_mat4_mul`, с учётом аффинного преобразования.
- [`math\linear\glmc_inv_tr`](../../docs/core_catalog/bindings/extras_cglm.lm3#L33120)
- [`math\linear\glmc_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36289)
- [`math\linear\glmc_mul_rot`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36303)
- [`math\linear\glms_inv_tr`](../../docs/core_catalog/bindings/extras_cglm.lm3#L42903) — Обратить матрицу ортонормального вращения и переноса твёрдого тела.
- [`math\linear\glms_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46050) — Выполнить умножение, аналогичное `glms_mat4_mul`, с учётом аффинного преобразования.
- [`math\linear\glms_mul_rot`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46063) — Выполнить умножение, аналогичное `glm_mat4_mul`, с учётом аффинного преобразования.


<a id="family-scaling"></a>
### Масштаб

| Аргументы | Назначение и использование |
| --- | --- |
| `m` | Матрица преобразования; `scale` меняет её на месте, `scale_make` строит матрицу масштаба. |
| `v`, `s` | `v` задаёт масштаб по осям (два или три компонента), `s` — одинаковый масштаб по всем осям. |
| `dest` | Отдельная матрица результата в формах `_to`; `glms_*` возвращает матрицу значением. |

- [`math\linear\glm_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28499) — Масштабировать существующую матрицу преобразования вектором `v` на месте.
- [`math\linear\glm_scale2d`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28512) — Масштабировать существующую матрицу 2D-преобразования вектором `v` на месте.
- [`math\linear\glm_scale2d_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28525) — Создать матрицу двумерного масштабирования по вектору `v`.
- [`math\linear\glm_scale2d_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28538) — Масштабировать существующую матрицу 2D-преобразования вектором `v` и записать результат в `dest`.
- [`math\linear\glm_scale2d_uni`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28552) — Равномерно масштабировать существующую матрицу двумерного преобразования с `v = [s, s]`, сохранив результат в той же матрице.
- [`math\linear\glm_scale_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28565) — Создать матрицу масштабирования по вектору `v`.
- [`math\linear\glm_scale_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28578) — Масштабировать существующую матрицу преобразования вектором `v` и записать результат в `dest`.
- [`math\linear\glm_scale_uni`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28592) — Равномерно масштабировать существующую матрицу преобразования с `v = [s, s, s]`, сохранив результат в той же матрице.
- [`math\linear\glm_scaled2d`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28605) — Масштабировать существующую матрицу 2D-преобразования вектором `v`.
- [`math\linear\glm_scaled2d_uni`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28618) — Равномерно масштабировать существующую матрицу двумерного преобразования с `v = [s, s]`.
- [`math\linear\glm_uniscaled`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29093) — Проверить, что матрица масштабирует равномерно.
- [`math\linear\glmc_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38619)
- [`math\linear\glmc_scale2d`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38632)
- [`math\linear\glmc_scale2d_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38645)
- [`math\linear\glmc_scale2d_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38658)
- [`math\linear\glmc_scale2d_uni`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38672)
- [`math\linear\glmc_scale_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38685)
- [`math\linear\glmc_scale_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38698)
- [`math\linear\glmc_scale_uni`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38712)
- [`math\linear\glmc_uniscaled`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39044)
- [`math\linear\glms_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48299) — Масштабировать существующую матрицу преобразования вектором `v` на месте.
- [`math\linear\glms_scale2d`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48312) — Масштабировать существующую матрицу 2D-преобразования вектором `v` на месте.
- [`math\linear\glms_scale2d_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48325) — Создать матрицу двумерного масштабирования по вектору `v`.
- [`math\linear\glms_scale2d_uni`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48337) — Равномерно масштабировать матрицу двумерного преобразования и вернуть результат.
- [`math\linear\glms_scale_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48350) — Создать матрицу масштабирования по вектору `v`.
- [`math\linear\glms_scale_uni`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48362) — Равномерно масштабировать существующую матрицу преобразования с `v = [s, s, s]`, сохранив результат в той же матрице.
- [`math\linear\glms_uniscaled`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48648) — Проверить, что матрица масштабирует равномерно.


<a id="family-translation"></a>
### Перенос

| Аргументы | Назначение и использование |
| --- | --- |
| `m` | Матрица 4 × 4 (3 × 3 для двухмерных форм), которую дополняют переносом или заполняют в `_make`. |
| `v`, `x`, `y`, `z` | Вектор смещения либо его компонент по указанной оси. |
| `dest`, `to` | Отдельная матрица результата. У форм без назначения меняется `m`; `glms_*` возвращает матрицу значением. |

- [`math\linear\glm_translate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28843) — Добавить перенос на вектор `v` к существующей матрице преобразования на месте.
- [`math\linear\glm_translate2d`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28856) — Добавить перенос на вектор `v` к существующей матрице 2D-преобразования на месте.
- [`math\linear\glm_translate2d_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28869) — Создать матрицу двумерного переноса по вектору `v`.
- [`math\linear\glm_translate2d_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28882) — Добавить перенос на вектор `v` к существующей матрице 2D-преобразования и записать результат в `dest`.
- [`math\linear\glm_translate2d_x`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28896) — Добавить перенос по x к существующей матрице 2D-преобразования.
- [`math\linear\glm_translate2d_y`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28909) — Добавить перенос по y к существующей матрице 2D-преобразования.
- [`math\linear\glm_translate_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28922) — Создать матрицу переноса по вектору `v`.
- [`math\linear\glm_translate_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28935) — Добавить перенос на вектор `v` к существующей матрице преобразования и записать результат в `dest`.
- [`math\linear\glm_translate_x`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28949) — Добавить перенос по x к существующей матрице преобразования.
- [`math\linear\glm_translate_y`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28962) — Добавить перенос по y к существующей матрице преобразования.
- [`math\linear\glm_translate_z`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28975) — Добавить перенос по z к существующей матрице преобразования.
- [`math\linear\glm_translated`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28988) — Добавить перенос на вектор `v` к существующей матрице преобразования на месте.
- [`math\linear\glm_translated2d`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29001) — Добавить перенос на вектор `v` к существующей матрице преобразования на месте.
- [`math\linear\glm_translated2d_x`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29014) — Добавить перенос по x к существующей матрице преобразования.
- [`math\linear\glm_translated2d_y`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29027) — Добавить перенос по y к существующей матрице преобразования.
- [`math\linear\glm_translated_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29040) — Добавить перенос на вектор `v` к существующей матрице преобразования и записать результат в `dest`.
- [`math\linear\glm_translated_x`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29054) — Добавить перенос по x к существующей матрице преобразования.
- [`math\linear\glm_translated_y`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29067) — Добавить перенос по y к существующей матрице преобразования.
- [`math\linear\glm_translated_z`](../../docs/core_catalog/bindings/extras_cglm.lm3#L29080) — Добавить перенос по z к существующей матрице преобразования.
- [`math\linear\glmc_translate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38833)
- [`math\linear\glmc_translate2d`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38846)
- [`math\linear\glmc_translate2d_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38859)
- [`math\linear\glmc_translate2d_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38872)
- [`math\linear\glmc_translate2d_x`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38886)
- [`math\linear\glmc_translate2d_y`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38899)
- [`math\linear\glmc_translate_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38912)
- [`math\linear\glmc_translate_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38925)
- [`math\linear\glmc_translate_x`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38939)
- [`math\linear\glmc_translate_y`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38952)
- [`math\linear\glmc_translate_z`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38965)
- [`math\linear\glmc_translated`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38978)
- [`math\linear\glmc_translated_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L38991)
- [`math\linear\glmc_translated_x`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39005)
- [`math\linear\glmc_translated_y`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39018)
- [`math\linear\glmc_translated_z`](../../docs/core_catalog/bindings/extras_cglm.lm3#L39031)
- [`math\linear\glms_translate`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48481) — Добавить перенос на вектор `v` к существующей матрице преобразования на месте.
- [`math\linear\glms_translate2d`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48494) — Добавить перенос на вектор `v` к существующей матрице 2D-преобразования на месте.
- [`math\linear\glms_translate2d_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48507) — Создать матрицу двумерного переноса по вектору `v`.
- [`math\linear\glms_translate2d_x`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48519) — Добавить перенос по x к существующей матрице 2D-преобразования.
- [`math\linear\glms_translate2d_y`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48532) — Добавить перенос по y к существующей матрице 2D-преобразования.
- [`math\linear\glms_translate_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48545) — Создать матрицу переноса по вектору `v`.
- [`math\linear\glms_translate_x`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48557) — Добавить перенос по x к существующей матрице преобразования.
- [`math\linear\glms_translate_y`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48570) — Добавить перенос по y к существующей матрице преобразования.
- [`math\linear\glms_translate_z`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48583) — Добавить перенос по z к существующей матрице преобразования.
- [`math\linear\glms_translated`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48596) — Добавить перенос на вектор `v` к существующей матрице преобразования на месте.
- [`math\linear\glms_translated_x`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48609) — Добавить перенос по x к существующей матрице преобразования.
- [`math\linear\glms_translated_y`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48622) — Добавить перенос по y к существующей матрице преобразования.
- [`math\linear\glms_translated_z`](../../docs/core_catalog/bindings/extras_cglm.lm3#L48635) — Добавить перенос по z к существующей матрице преобразования.


[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
