# Перенос, поворот и масштаб

Перенос, поворот и масштаб — библиотека cglm.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\linear`.

Перенос, поворот и масштаб строят или изменяют матрицу преобразования. Операции с суффиксом `_to` записывают результат в отдельное назначение. При составлении преобразований порядок умножения определяет конечное положение точки.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L8117) | Векторы, матрицы, кватернионы и преобразования для графики. |

<a id="purpose-transforms"></a>
## Перенос, поворот и масштаб

Аффинные преобразования и разложение преобразования на перенос, поворот и масштаб.


<a id="family-decompose"></a>
### Параметры готового преобразования

| Аргументы | Назначение и использование |
| --- | --- |
| `m` | Исходная матрица преобразования 4 × 4. |
| `t`, `r`, `s` | Выходные компоненты разложения: перенос, поворот и масштаб; `s` содержит три коэффициента масштаба. |

- [`math\linear\decompose`](../../docs/core_catalog/bindings/math.lm2#L18113) — Разложить аффинное преобразование.
- [`math\linear\decompose_rs`](../../docs/core_catalog/bindings/math.lm2#L18079) — Выделить матрицу вращения `mat4` и вектор масштаба `[Sx, Sy, Sz]`; входная матрица должна быть без проекции.
- [`math\linear\decompose_scalev`](../../docs/core_catalog/bindings/math.lm2#L18095)
- [`math\linear\glmc_decompose`](../../docs/core_catalog/bindings/math.lm2#L18118)
- [`math\linear\glmc_decompose_rs`](../../docs/core_catalog/bindings/math.lm2#L18084)
- [`math\linear\glmc_decompose_scalev`](../../docs/core_catalog/bindings/math.lm2#L18100)
- [`math\linear\glms_decompose`](../../docs/core_catalog/bindings/math.lm2#L13331) — Разложить аффинное преобразование.
- [`math\linear\glms_decompose_rs`](../../docs/core_catalog/bindings/math.lm2#L13344) — Выделить матрицу вращения `mat4` и вектор масштаба `[Sx, Sy, Sz]`; входная матрица должна быть без проекции.
- [`math\linear\glms_decompose_scalev`](../../docs/core_catalog/bindings/math.lm2#L17578)


<a id="family-rotation"></a>
### Поворот

| Аргументы | Назначение и использование |
| --- | --- |
| `m` | Матрица 4 × 4 (для `rotate2d` — 3 × 3). В формах без отдельного назначения поворот меняет её на месте. |
| `angle`, `rad`, `angles` | Угол или три угла Euler в радианах. |
| `axis`, `pivot` | Трёхкомпонентная ось и центр поворота. |
| `ord` | Порядок осей Euler для операции с явным выбором порядка. |
| `dest` | Место для результирующей матрицы; `glms_*` возвращает её значением. |

- [`math\linear\euler`](../../docs/core_catalog/bindings/math.lm2#L16646) — Построить матрицу вращения из углов Euler.
- [`math\linear\euler_angles`](../../docs/core_catalog/bindings/math.lm2#L17962) — Извлечь углы Эйлера в радианах в порядке xyz.
- [`math\linear\euler_by_order`](../../docs/core_catalog/bindings/math.lm2#L16854) — Построить матрицу вращения из углов Euler.
- [`math\linear\euler_order`](../../docs/core_catalog/bindings/math.lm2#L14351)
- [`math\linear\euler_xyz`](../../docs/core_catalog/bindings/math.lm2#L16651) — Построить матрицу вращения из углов Euler.
- [`math\linear\euler_xzy`](../../docs/core_catalog/bindings/math.lm2#L16671) — Построить матрицу вращения из углов Euler.
- [`math\linear\euler_yxz`](../../docs/core_catalog/bindings/math.lm2#L16691) — Построить матрицу вращения из углов Euler.
- [`math\linear\euler_yzx`](../../docs/core_catalog/bindings/math.lm2#L16711) — Построить матрицу вращения из углов Euler.
- [`math\linear\euler_zxy`](../../docs/core_catalog/bindings/math.lm2#L16731) — Построить матрицу вращения из углов Euler.
- [`math\linear\euler_zyx`](../../docs/core_catalog/bindings/math.lm2#L16751) — Построить матрицу вращения из углов Euler.
- [`math\linear\rotate`](../../docs/core_catalog/bindings/math.lm2#L11116) — Повернуть существующую матрицу преобразования вокруг заданной оси на заданный угол с центром в начале координат (0,0,0).
- [`math\linear\rotate2d`](../../docs/core_catalog/bindings/math.lm2#L10113) — Повернуть существующую матрицу 2D-преобразования вокруг оси Z на заданный угол на месте.
- [`math\linear\rotate2d_make`](../../docs/core_catalog/bindings/math.lm2#L10118) — Создать матрицу вращения на заданный угол вокруг оси Z.
- [`math\linear\rotate2d_to`](../../docs/core_catalog/bindings/math.lm2#L11168) — Повернуть существующую матрицу 2D-преобразования вокруг оси Z на заданный угол и записать результат в `dest`.
- [`math\linear\rotate_at`](../../docs/core_catalog/bindings/math.lm2#L12631) — Повернуть существующее преобразование вокруг заданной оси на заданный угол с указанным центром вращения.
- [`math\linear\rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L12636) — Создать матрицу вращения по углу и оси вокруг заданной точки.
- [`math\linear\rotate_make`](../../docs/core_catalog/bindings/math.lm2#L11121) — Создать матрицу вращения по углу и оси.
- [`math\linear\rotate_x`](../../docs/core_catalog/bindings/math.lm2#L11173) — Повернуть существующую матрицу преобразования вокруг оси X на заданный угол и записать результат в `dest`.
- [`math\linear\rotate_y`](../../docs/core_catalog/bindings/math.lm2#L11178) — Повернуть существующую матрицу преобразования вокруг оси Y на заданный угол и записать результат в `dest`.
- [`math\linear\rotate_z`](../../docs/core_catalog/bindings/math.lm2#L11183) — Повернуть существующую матрицу преобразования вокруг оси Z на заданный угол и записать результат в `dest`.
- [`math\linear\rotated`](../../docs/core_catalog/bindings/math.lm2#L11126) — Повернуть существующую матрицу преобразования вокруг заданной оси на заданный угол.
- [`math\linear\rotated2d`](../../docs/core_catalog/bindings/math.lm2#L10123) — Повернуть существующую матрицу преобразования на заданный угол.
- [`math\linear\rotated_at`](../../docs/core_catalog/bindings/math.lm2#L12641) — Повернуть существующее преобразование вокруг заданной оси на заданный угол с указанным центром вращения.
- [`math\linear\rotated_x`](../../docs/core_catalog/bindings/math.lm2#L11188) — Повернуть существующую матрицу преобразования вокруг оси X на заданный угол и записать результат в `dest`.
- [`math\linear\rotated_y`](../../docs/core_catalog/bindings/math.lm2#L11193) — Повернуть существующую матрицу преобразования вокруг оси Y на заданный угол и записать результат в `dest`.
- [`math\linear\rotated_z`](../../docs/core_catalog/bindings/math.lm2#L11198) — Повернуть существующую матрицу преобразования вокруг оси Z на заданный угол и записать результат в `dest`.
- [`math\linear\spin`](../../docs/core_catalog/bindings/math.lm2#L11131) — Повернуть существующую матрицу преобразования вокруг собственной заданной оси на заданный угол, независимо от положения.
- [`math\linear\spinned`](../../docs/core_catalog/bindings/math.lm2#L11136) — Повернуть существующую матрицу преобразования вокруг собственной заданной оси на заданный угол, независимо от положения.
- [`math\linear\glmc_euler`](../../docs/core_catalog/bindings/math.lm2#L16771)
- [`math\linear\glmc_euler_angles`](../../docs/core_catalog/bindings/math.lm2#L17967)
- [`math\linear\glmc_euler_by_order`](../../docs/core_catalog/bindings/math.lm2#L16635)
- [`math\linear\glmc_euler_xyz`](../../docs/core_catalog/bindings/math.lm2#L16776)
- [`math\linear\glmc_euler_xzy`](../../docs/core_catalog/bindings/math.lm2#L16786)
- [`math\linear\glmc_euler_yxz`](../../docs/core_catalog/bindings/math.lm2#L16796)
- [`math\linear\glmc_euler_yzx`](../../docs/core_catalog/bindings/math.lm2#L16806)
- [`math\linear\glmc_euler_zxy`](../../docs/core_catalog/bindings/math.lm2#L16816)
- [`math\linear\glmc_euler_zyx`](../../docs/core_catalog/bindings/math.lm2#L16826)
- [`math\linear\glmc_rotate`](../../docs/core_catalog/bindings/math.lm2#L11071)
- [`math\linear\glmc_rotate2d`](../../docs/core_catalog/bindings/math.lm2#L10063)
- [`math\linear\glmc_rotate2d_make`](../../docs/core_catalog/bindings/math.lm2#L10068)
- [`math\linear\glmc_rotate2d_to`](../../docs/core_catalog/bindings/math.lm2#L11148)
- [`math\linear\glmc_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L12606)
- [`math\linear\glmc_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L12611)
- [`math\linear\glmc_rotate_make`](../../docs/core_catalog/bindings/math.lm2#L11076)
- [`math\linear\glmc_rotate_x`](../../docs/core_catalog/bindings/math.lm2#L11210)
- [`math\linear\glmc_rotate_y`](../../docs/core_catalog/bindings/math.lm2#L11215)
- [`math\linear\glmc_rotate_z`](../../docs/core_catalog/bindings/math.lm2#L11220)
- [`math\linear\glmc_rotated`](../../docs/core_catalog/bindings/math.lm2#L11081)
- [`math\linear\glmc_rotated_at`](../../docs/core_catalog/bindings/math.lm2#L12616)
- [`math\linear\glmc_rotated_x`](../../docs/core_catalog/bindings/math.lm2#L11153)
- [`math\linear\glmc_rotated_y`](../../docs/core_catalog/bindings/math.lm2#L11158)
- [`math\linear\glmc_rotated_z`](../../docs/core_catalog/bindings/math.lm2#L11163)
- [`math\linear\glmc_spin`](../../docs/core_catalog/bindings/math.lm2#L11086)
- [`math\linear\glmc_spinned`](../../docs/core_catalog/bindings/math.lm2#L11091)
- [`math\linear\glms_euler_angles`](../../docs/core_catalog/bindings/math.lm2#L17583) — Извлечь углы Эйлера в радианах в порядке xyz.
- [`math\linear\glms_euler_by_order`](../../docs/core_catalog/bindings/math.lm2#L16842) — Построить матрицу вращения из углов Euler.
- [`math\linear\glms_euler_xyz`](../../docs/core_catalog/bindings/math.lm2#L16508) — Построить матрицу вращения из углов Euler.
- [`math\linear\glms_euler_xzy`](../../docs/core_catalog/bindings/math.lm2#L16528) — Построить матрицу вращения из углов Euler.
- [`math\linear\glms_euler_yxz`](../../docs/core_catalog/bindings/math.lm2#L16548) — Построить матрицу вращения из углов Euler.
- [`math\linear\glms_euler_yzx`](../../docs/core_catalog/bindings/math.lm2#L16568) — Построить матрицу вращения из углов Euler.
- [`math\linear\glms_euler_zxy`](../../docs/core_catalog/bindings/math.lm2#L16588) — Построить матрицу вращения из углов Euler.
- [`math\linear\glms_euler_zyx`](../../docs/core_catalog/bindings/math.lm2#L16608) — Построить матрицу вращения из углов Euler.
- [`math\linear\glms_rotate`](../../docs/core_catalog/bindings/math.lm2#L11096) — Повернуть существующую матрицу преобразования вокруг заданной оси на заданный угол.
- [`math\linear\glms_rotate2d`](../../docs/core_catalog/bindings/math.lm2#L10073) — Повернуть существующую матрицу 2D-преобразования вокруг заданной оси на заданный угол.
- [`math\linear\glms_rotate2d_make`](../../docs/core_catalog/bindings/math.lm2#L8144) — Создать матрицу двумерного вращения по углу.
- [`math\linear\glms_rotate2d_to`](../../docs/core_catalog/bindings/math.lm2#L10078) — Повернуть существующую матрицу 2D-преобразования вокруг заданной оси на заданный угол.
- [`math\linear\glms_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L12621) — Повернуть существующее преобразование вокруг заданной оси на заданный угол с указанным центром вращения.
- [`math\linear\glms_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L11232) — Создать матрицу вращения по углу и оси вокруг заданной точки.
- [`math\linear\glms_rotate_make`](../../docs/core_catalog/bindings/math.lm2#L9143) — Создать матрицу вращения по углу и оси.
- [`math\linear\glms_rotate_x`](../../docs/core_catalog/bindings/math.lm2#L10083) — Повернуть существующую матрицу преобразования вокруг оси X на заданный угол и записать результат в `dest`.
- [`math\linear\glms_rotate_y`](../../docs/core_catalog/bindings/math.lm2#L10088) — Повернуть существующую матрицу преобразования вокруг оси Y на заданный угол и записать результат в `dest`.
- [`math\linear\glms_rotate_z`](../../docs/core_catalog/bindings/math.lm2#L10093) — Повернуть существующую матрицу преобразования вокруг оси Z на заданный угол и записать результат в `dest`.
- [`math\linear\glms_rotated`](../../docs/core_catalog/bindings/math.lm2#L11101) — Повернуть существующую матрицу преобразования вокруг заданной оси на заданный угол.
- [`math\linear\glms_rotated_at`](../../docs/core_catalog/bindings/math.lm2#L12626) — Повернуть существующее преобразование вокруг заданной оси на заданный угол с указанным центром вращения.
- [`math\linear\glms_rotated_x`](../../docs/core_catalog/bindings/math.lm2#L10098) — Повернуть существующую матрицу преобразования вокруг оси X на заданный угол и записать результат в `dest`.
- [`math\linear\glms_rotated_y`](../../docs/core_catalog/bindings/math.lm2#L10103) — Повернуть существующую матрицу преобразования вокруг оси Y на заданный угол и записать результат в `dest`.
- [`math\linear\glms_rotated_z`](../../docs/core_catalog/bindings/math.lm2#L10108) — Повернуть существующую матрицу преобразования вокруг оси Z на заданный угол и записать результат в `dest`.
- [`math\linear\glms_spin`](../../docs/core_catalog/bindings/math.lm2#L11106) — Повернуть существующую матрицу преобразования вокруг собственной заданной оси на заданный угол, независимо от положения.
- [`math\linear\glms_spinned`](../../docs/core_catalog/bindings/math.lm2#L11111) — Повернуть существующую матрицу преобразования вокруг собственной заданной оси на заданный угол, независимо от положения.


<a id="family-composition"></a>
### Составление и обращение преобразований

| Аргументы | Назначение и использование |
| --- | --- |
| `m1`, `m2` | Матрицы преобразований 4 × 4, перемножаемые в порядке `m1 × m2`. |
| `dest` | Матрица результата; `glms_*` возвращает структуру значением. |
| `mat`, `m` | Матрица для обращения на месте. Быстрые формы для жёсткого преобразования рассчитаны на поворот и перенос. |

- [`math\linear\inv_tr`](../../docs/core_catalog/bindings/math.lm2#L18566) — Обратить матрицу ортонормального вращения и переноса твёрдого тела.
- [`math\linear\mul`](../../docs/core_catalog/bindings/math.lm2#L17946) — Выполнить умножение, аналогичное `glm_mat4_mul`, с учётом аффинного преобразования.
- [`math\linear\mul_rot`](../../docs/core_catalog/bindings/math.lm2#L17951) — Выполнить умножение, аналогичное `glm_mat4_mul`, с учётом аффинного преобразования.
- [`math\linear\glmc_inv_tr`](../../docs/core_catalog/bindings/math.lm2#L18481)
- [`math\linear\glmc_mul`](../../docs/core_catalog/bindings/math.lm2#L17891)
- [`math\linear\glmc_mul_rot`](../../docs/core_catalog/bindings/math.lm2#L17896)
- [`math\linear\glms_inv_tr`](../../docs/core_catalog/bindings/math.lm2#L17588) — Обратить матрицу ортонормального вращения и переноса твёрдого тела.
- [`math\linear\glms_mul`](../../docs/core_catalog/bindings/math.lm2#L17829) — Выполнить умножение, аналогичное `glms_mat4_mul`, с учётом аффинного преобразования.
- [`math\linear\glms_mul_rot`](../../docs/core_catalog/bindings/math.lm2#L17834) — Выполнить умножение, аналогичное `glm_mat4_mul`, с учётом аффинного преобразования.


<a id="family-scaling"></a>
### Масштаб

| Аргументы | Назначение и использование |
| --- | --- |
| `m` | Матрица преобразования; `scale` меняет её на месте, `scale_make` строит матрицу масштаба. |
| `v`, `s` | `v` задаёт масштаб по осям (два или три компонента), `s` — одинаковый масштаб по всем осям. |
| `dest` | Отдельная матрица результата в формах `_to`; `glms_*` возвращает матрицу значением. |

- [`math\linear\scale`](../../docs/core_catalog/bindings/math.lm2#L18254) — Масштабировать существующую матрицу преобразования вектором `v` на месте.
- [`math\linear\scale2d`](../../docs/core_catalog/bindings/math.lm2#L18259) — Масштабировать существующую матрицу 2D-преобразования вектором `v` на месте.
- [`math\linear\scale2d_make`](../../docs/core_catalog/bindings/math.lm2#L18264) — Создать матрицу двумерного масштабирования по вектору `v`.
- [`math\linear\scale2d_to`](../../docs/core_catalog/bindings/math.lm2#L18441) — Масштабировать существующую матрицу 2D-преобразования вектором `v` и записать результат в `dest`.
- [`math\linear\scale2d_uni`](../../docs/core_catalog/bindings/math.lm2#L10304) — Равномерно масштабировать существующую матрицу двумерного преобразования с `v = [s, s]`, сохранив результат в той же матрице.
- [`math\linear\scale_make`](../../docs/core_catalog/bindings/math.lm2#L18269) — Создать матрицу масштабирования по вектору `v`.
- [`math\linear\scale_to`](../../docs/core_catalog/bindings/math.lm2#L18446) — Масштабировать существующую матрицу преобразования вектором `v` и записать результат в `dest`.
- [`math\linear\scale_uni`](../../docs/core_catalog/bindings/math.lm2#L10309) — Равномерно масштабировать существующую матрицу преобразования с `v = [s, s, s]`, сохранив результат в той же матрице.
- [`math\linear\scaled2d`](../../docs/core_catalog/bindings/math.lm2#L18274) — Масштабировать существующую матрицу 2D-преобразования вектором `v`.
- [`math\linear\scaled2d_uni`](../../docs/core_catalog/bindings/math.lm2#L10314) — Равномерно масштабировать существующую матрицу двумерного преобразования с `v = [s, s]`.
- [`math\linear\uniscaled`](../../docs/core_catalog/bindings/math.lm2#L17773) — Проверить, что матрица масштабирует равномерно.
- [`math\linear\glmc_scale`](../../docs/core_catalog/bindings/math.lm2#L18129)
- [`math\linear\glmc_scale2d`](../../docs/core_catalog/bindings/math.lm2#L18134)
- [`math\linear\glmc_scale2d_make`](../../docs/core_catalog/bindings/math.lm2#L18139)
- [`math\linear\glmc_scale2d_to`](../../docs/core_catalog/bindings/math.lm2#L18361)
- [`math\linear\glmc_scale2d_uni`](../../docs/core_catalog/bindings/math.lm2#L10184)
- [`math\linear\glmc_scale_make`](../../docs/core_catalog/bindings/math.lm2#L18144)
- [`math\linear\glmc_scale_to`](../../docs/core_catalog/bindings/math.lm2#L18366)
- [`math\linear\glmc_scale_uni`](../../docs/core_catalog/bindings/math.lm2#L10189)
- [`math\linear\glmc_uniscaled`](../../docs/core_catalog/bindings/math.lm2#L17573)
- [`math\linear\glms_scale`](../../docs/core_catalog/bindings/math.lm2#L18219) — Масштабировать существующую матрицу преобразования вектором `v` на месте.
- [`math\linear\glms_scale2d`](../../docs/core_catalog/bindings/math.lm2#L18224) — Масштабировать существующую матрицу 2D-преобразования вектором `v` на месте.
- [`math\linear\glms_scale2d_make`](../../docs/core_catalog/bindings/math.lm2#L20063) — Создать матрицу двумерного масштабирования по вектору `v`.
- [`math\linear\glms_scale2d_uni`](../../docs/core_catalog/bindings/math.lm2#L10244) — Равномерно масштабировать матрицу двумерного преобразования и вернуть результат.
- [`math\linear\glms_scale_make`](../../docs/core_catalog/bindings/math.lm2#L20068) — Создать матрицу масштабирования по вектору `v`.
- [`math\linear\glms_scale_uni`](../../docs/core_catalog/bindings/math.lm2#L10249) — Равномерно масштабировать существующую матрицу преобразования с `v = [s, s, s]`, сохранив результат в той же матрице.
- [`math\linear\glms_uniscaled`](../../docs/core_catalog/bindings/math.lm2#L17678) — Проверить, что матрица масштабирует равномерно.


<a id="family-translation"></a>
### Перенос

| Аргументы | Назначение и использование |
| --- | --- |
| `m` | Матрица 4 × 4 (3 × 3 для двухмерных форм), которую дополняют переносом или заполняют в `_make`. |
| `v`, `x`, `y`, `z` | Вектор смещения либо его компонент по указанной оси. |
| `dest`, `to` | Отдельная матрица результата. У форм без назначения меняется `m`; `glms_*` возвращает матрицу значением. |

- [`math\linear\translate`](../../docs/core_catalog/bindings/math.lm2#L18279) — Добавить перенос на вектор `v` к существующей матрице преобразования на месте.
- [`math\linear\translate2d`](../../docs/core_catalog/bindings/math.lm2#L18284) — Добавить перенос на вектор `v` к существующей матрице 2D-преобразования на месте.
- [`math\linear\translate2d_make`](../../docs/core_catalog/bindings/math.lm2#L18289) — Создать матрицу двумерного переноса по вектору `v`.
- [`math\linear\translate2d_to`](../../docs/core_catalog/bindings/math.lm2#L18451) — Добавить перенос на вектор `v` к существующей матрице 2D-преобразования и записать результат в `dest`.
- [`math\linear\translate2d_x`](../../docs/core_catalog/bindings/math.lm2#L10376) — Добавить перенос по x к существующей матрице 2D-преобразования.
- [`math\linear\translate2d_y`](../../docs/core_catalog/bindings/math.lm2#L10422) — Добавить перенос по y к существующей матрице 2D-преобразования.
- [`math\linear\translate_make`](../../docs/core_catalog/bindings/math.lm2#L18294) — Создать матрицу переноса по вектору `v`.
- [`math\linear\translate_to`](../../docs/core_catalog/bindings/math.lm2#L18456) — Добавить перенос на вектор `v` к существующей матрице преобразования и записать результат в `dest`.
- [`math\linear\translate_x`](../../docs/core_catalog/bindings/math.lm2#L10381) — Добавить перенос по x к существующей матрице преобразования.
- [`math\linear\translate_y`](../../docs/core_catalog/bindings/math.lm2#L10427) — Добавить перенос по y к существующей матрице преобразования.
- [`math\linear\translate_z`](../../docs/core_catalog/bindings/math.lm2#L10463) — Добавить перенос по z к существующей матрице преобразования.
- [`math\linear\translated`](../../docs/core_catalog/bindings/math.lm2#L18299) — Добавить перенос на вектор `v` к существующей матрице преобразования на месте.
- [`math\linear\translated2d`](../../docs/core_catalog/bindings/math.lm2#L18304) — Добавить перенос на вектор `v` к существующей матрице преобразования на месте.
- [`math\linear\translated2d_x`](../../docs/core_catalog/bindings/math.lm2#L10386) — Добавить перенос по x к существующей матрице преобразования.
- [`math\linear\translated2d_y`](../../docs/core_catalog/bindings/math.lm2#L10432) — Добавить перенос по y к существующей матрице преобразования.
- [`math\linear\translated_to`](../../docs/core_catalog/bindings/math.lm2#L18461) — Добавить перенос на вектор `v` к существующей матрице преобразования и записать результат в `dest`.
- [`math\linear\translated_x`](../../docs/core_catalog/bindings/math.lm2#L10391) — Добавить перенос по x к существующей матрице преобразования.
- [`math\linear\translated_y`](../../docs/core_catalog/bindings/math.lm2#L10437) — Добавить перенос по y к существующей матрице преобразования.
- [`math\linear\translated_z`](../../docs/core_catalog/bindings/math.lm2#L10468) — Добавить перенос по z к существующей матрице преобразования.
- [`math\linear\glmc_translate`](../../docs/core_catalog/bindings/math.lm2#L18149)
- [`math\linear\glmc_translate2d`](../../docs/core_catalog/bindings/math.lm2#L18154)
- [`math\linear\glmc_translate2d_make`](../../docs/core_catalog/bindings/math.lm2#L18159)
- [`math\linear\glmc_translate2d_to`](../../docs/core_catalog/bindings/math.lm2#L18371)
- [`math\linear\glmc_translate2d_x`](../../docs/core_catalog/bindings/math.lm2#L10325)
- [`math\linear\glmc_translate2d_y`](../../docs/core_catalog/bindings/math.lm2#L10330)
- [`math\linear\glmc_translate_make`](../../docs/core_catalog/bindings/math.lm2#L18164)
- [`math\linear\glmc_translate_to`](../../docs/core_catalog/bindings/math.lm2#L18376)
- [`math\linear\glmc_translate_x`](../../docs/core_catalog/bindings/math.lm2#L10335)
- [`math\linear\glmc_translate_y`](../../docs/core_catalog/bindings/math.lm2#L10340)
- [`math\linear\glmc_translate_z`](../../docs/core_catalog/bindings/math.lm2#L10345)
- [`math\linear\glmc_translated`](../../docs/core_catalog/bindings/math.lm2#L18169)
- [`math\linear\glmc_translated_to`](../../docs/core_catalog/bindings/math.lm2#L18381)
- [`math\linear\glmc_translated_x`](../../docs/core_catalog/bindings/math.lm2#L10356)
- [`math\linear\glmc_translated_y`](../../docs/core_catalog/bindings/math.lm2#L10402)
- [`math\linear\glmc_translated_z`](../../docs/core_catalog/bindings/math.lm2#L10448)
- [`math\linear\glms_translate`](../../docs/core_catalog/bindings/math.lm2#L18229) — Добавить перенос на вектор `v` к существующей матрице преобразования на месте.
- [`math\linear\glms_translate2d`](../../docs/core_catalog/bindings/math.lm2#L18234) — Добавить перенос на вектор `v` к существующей матрице 2D-преобразования на месте.
- [`math\linear\glms_translate2d_make`](../../docs/core_catalog/bindings/math.lm2#L20073) — Создать матрицу двумерного переноса по вектору `v`.
- [`math\linear\glms_translate2d_x`](../../docs/core_catalog/bindings/math.lm2#L10361) — Добавить перенос по x к существующей матрице 2D-преобразования.
- [`math\linear\glms_translate2d_y`](../../docs/core_catalog/bindings/math.lm2#L10407) — Добавить перенос по y к существующей матрице 2D-преобразования.
- [`math\linear\glms_translate_make`](../../docs/core_catalog/bindings/math.lm2#L20078) — Создать матрицу переноса по вектору `v`.
- [`math\linear\glms_translate_x`](../../docs/core_catalog/bindings/math.lm2#L10366) — Добавить перенос по x к существующей матрице преобразования.
- [`math\linear\glms_translate_y`](../../docs/core_catalog/bindings/math.lm2#L10412) — Добавить перенос по y к существующей матрице преобразования.
- [`math\linear\glms_translate_z`](../../docs/core_catalog/bindings/math.lm2#L10453) — Добавить перенос по z к существующей матрице преобразования.
- [`math\linear\glms_translated`](../../docs/core_catalog/bindings/math.lm2#L18239) — Добавить перенос на вектор `v` к существующей матрице преобразования на месте.
- [`math\linear\glms_translated_x`](../../docs/core_catalog/bindings/math.lm2#L10371) — Добавить перенос по x к существующей матрице преобразования.
- [`math\linear\glms_translated_y`](../../docs/core_catalog/bindings/math.lm2#L10417) — Добавить перенос по y к существующей матрице преобразования.
- [`math\linear\glms_translated_z`](../../docs/core_catalog/bindings/math.lm2#L10458) — Добавить перенос по z к существующей матрице преобразования.


[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
