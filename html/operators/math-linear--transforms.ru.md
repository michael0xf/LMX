# Перенос, поворот и масштаб

Перенос, поворот и масштаб — библиотека cglm.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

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

- `math\linear\glm_decompose` — Разложить аффинное преобразование.
- `math\linear\glm_decompose_rs` — Выделить матрицу вращения `mat4` и вектор масштаба `[Sx, Sy, Sz]`; входная матрица должна быть без проекции.
- `math\linear\glm_decompose_scalev`
- `math\linear\glmc_decompose`
- `math\linear\glmc_decompose_rs`
- `math\linear\glmc_decompose_scalev`
- `math\linear\glms_decompose` — Разложить аффинное преобразование.
- `math\linear\glms_decompose_rs` — Выделить матрицу вращения `mat4` и вектор масштаба `[Sx, Sy, Sz]`; входная матрица должна быть без проекции.
- `math\linear\glms_decompose_scalev`


<a id="family-rotation"></a>
### Поворот

- `math\linear\glm_euler` — Построить матрицу вращения из углов Euler.
- `math\linear\glm_euler_angles` — Извлечь углы Эйлера в радианах в порядке xyz.
- `math\linear\glm_euler_by_order` — Построить матрицу вращения из углов Euler.
- `math\linear\glm_euler_order`
- `math\linear\glm_euler_xyz` — Построить матрицу вращения из углов Euler.
- `math\linear\glm_euler_xzy` — Построить матрицу вращения из углов Euler.
- `math\linear\glm_euler_yxz` — Построить матрицу вращения из углов Euler.
- `math\linear\glm_euler_yzx` — Построить матрицу вращения из углов Euler.
- `math\linear\glm_euler_zxy` — Построить матрицу вращения из углов Euler.
- `math\linear\glm_euler_zyx` — Построить матрицу вращения из углов Euler.
- `math\linear\glm_rotate` — Повернуть существующую матрицу преобразования вокруг заданной оси на заданный угол с центром в начале координат (0,0,0).
- `math\linear\glm_rotate2d` — Повернуть существующую матрицу 2D-преобразования вокруг оси Z на заданный угол на месте.
- `math\linear\glm_rotate2d_make` — Создать матрицу вращения на заданный угол вокруг оси Z.
- `math\linear\glm_rotate2d_to` — Повернуть существующую матрицу 2D-преобразования вокруг оси Z на заданный угол и записать результат в `dest`.
- `math\linear\glm_rotate_at` — Повернуть существующее преобразование вокруг заданной оси на заданный угол с указанным центром вращения.
- `math\linear\glm_rotate_atm` — Создать матрицу вращения по углу и оси вокруг заданной точки.
- `math\linear\glm_rotate_make` — Создать матрицу вращения по углу и оси.
- `math\linear\glm_rotate_x` — Повернуть существующую матрицу преобразования вокруг оси X на заданный угол и записать результат в `dest`.
- `math\linear\glm_rotate_y` — Повернуть существующую матрицу преобразования вокруг оси Y на заданный угол и записать результат в `dest`.
- `math\linear\glm_rotate_z` — Повернуть существующую матрицу преобразования вокруг оси Z на заданный угол и записать результат в `dest`.
- `math\linear\glm_rotated` — Повернуть существующую матрицу преобразования вокруг заданной оси на заданный угол.
- `math\linear\glm_rotated2d` — Повернуть существующую матрицу преобразования на заданный угол.
- `math\linear\glm_rotated_at` — Повернуть существующее преобразование вокруг заданной оси на заданный угол с указанным центром вращения.
- `math\linear\glm_rotated_x` — Повернуть существующую матрицу преобразования вокруг оси X на заданный угол и записать результат в `dest`.
- `math\linear\glm_rotated_y` — Повернуть существующую матрицу преобразования вокруг оси Y на заданный угол и записать результат в `dest`.
- `math\linear\glm_rotated_z` — Повернуть существующую матрицу преобразования вокруг оси Z на заданный угол и записать результат в `dest`.
- `math\linear\glm_spin` — Повернуть существующую матрицу преобразования вокруг собственной заданной оси на заданный угол, независимо от положения.
- `math\linear\glm_spinned` — Повернуть существующую матрицу преобразования вокруг собственной заданной оси на заданный угол, независимо от положения.
- `math\linear\glmc_euler`
- `math\linear\glmc_euler_angles`
- `math\linear\glmc_euler_by_order`
- `math\linear\glmc_euler_xyz`
- `math\linear\glmc_euler_xzy`
- `math\linear\glmc_euler_yxz`
- `math\linear\glmc_euler_yzx`
- `math\linear\glmc_euler_zxy`
- `math\linear\glmc_euler_zyx`
- `math\linear\glmc_rotate`
- `math\linear\glmc_rotate2d`
- `math\linear\glmc_rotate2d_make`
- `math\linear\glmc_rotate2d_to`
- `math\linear\glmc_rotate_at`
- `math\linear\glmc_rotate_atm`
- `math\linear\glmc_rotate_make`
- `math\linear\glmc_rotate_x`
- `math\linear\glmc_rotate_y`
- `math\linear\glmc_rotate_z`
- `math\linear\glmc_rotated`
- `math\linear\glmc_rotated_at`
- `math\linear\glmc_rotated_x`
- `math\linear\glmc_rotated_y`
- `math\linear\glmc_rotated_z`
- `math\linear\glmc_spin`
- `math\linear\glmc_spinned`
- `math\linear\glms_euler_angles` — Извлечь углы Эйлера в радианах в порядке xyz.
- `math\linear\glms_euler_by_order` — Построить матрицу вращения из углов Euler.
- `math\linear\glms_euler_xyz` — Построить матрицу вращения из углов Euler.
- `math\linear\glms_euler_xzy` — Построить матрицу вращения из углов Euler.
- `math\linear\glms_euler_yxz` — Построить матрицу вращения из углов Euler.
- `math\linear\glms_euler_yzx` — Построить матрицу вращения из углов Euler.
- `math\linear\glms_euler_zxy` — Построить матрицу вращения из углов Euler.
- `math\linear\glms_euler_zyx` — Построить матрицу вращения из углов Euler.
- `math\linear\glms_rotate` — Повернуть существующую матрицу преобразования вокруг заданной оси на заданный угол.
- `math\linear\glms_rotate2d` — Повернуть существующую матрицу 2D-преобразования вокруг заданной оси на заданный угол.
- `math\linear\glms_rotate2d_make` — Создать матрицу двумерного вращения по углу.
- `math\linear\glms_rotate2d_to` — Повернуть существующую матрицу 2D-преобразования вокруг заданной оси на заданный угол.
- `math\linear\glms_rotate_at` — Повернуть существующее преобразование вокруг заданной оси на заданный угол с указанным центром вращения.
- `math\linear\glms_rotate_atm` — Создать матрицу вращения по углу и оси вокруг заданной точки.
- `math\linear\glms_rotate_make` — Создать матрицу вращения по углу и оси.
- `math\linear\glms_rotate_x` — Повернуть существующую матрицу преобразования вокруг оси X на заданный угол и записать результат в `dest`.
- `math\linear\glms_rotate_y` — Повернуть существующую матрицу преобразования вокруг оси Y на заданный угол и записать результат в `dest`.
- `math\linear\glms_rotate_z` — Повернуть существующую матрицу преобразования вокруг оси Z на заданный угол и записать результат в `dest`.
- `math\linear\glms_rotated` — Повернуть существующую матрицу преобразования вокруг заданной оси на заданный угол.
- `math\linear\glms_rotated_at` — Повернуть существующее преобразование вокруг заданной оси на заданный угол с указанным центром вращения.
- `math\linear\glms_rotated_x` — Повернуть существующую матрицу преобразования вокруг оси X на заданный угол и записать результат в `dest`.
- `math\linear\glms_rotated_y` — Повернуть существующую матрицу преобразования вокруг оси Y на заданный угол и записать результат в `dest`.
- `math\linear\glms_rotated_z` — Повернуть существующую матрицу преобразования вокруг оси Z на заданный угол и записать результат в `dest`.
- `math\linear\glms_spin` — Повернуть существующую матрицу преобразования вокруг собственной заданной оси на заданный угол, независимо от положения.
- `math\linear\glms_spinned` — Повернуть существующую матрицу преобразования вокруг собственной заданной оси на заданный угол, независимо от положения.


<a id="family-composition"></a>
### Составление и обращение преобразований

- `math\linear\glm_inv_tr` — Обратить матрицу ортонормального вращения и переноса твёрдого тела.
- `math\linear\glm_mul` — Выполнить умножение, аналогичное `glm_mat4_mul`, с учётом аффинного преобразования.
- `math\linear\glm_mul_rot` — Выполнить умножение, аналогичное `glm_mat4_mul`, с учётом аффинного преобразования.
- `math\linear\glmc_inv_tr`
- `math\linear\glmc_mul`
- `math\linear\glmc_mul_rot`
- `math\linear\glms_inv_tr` — Обратить матрицу ортонормального вращения и переноса твёрдого тела.
- `math\linear\glms_mul` — Выполнить умножение, аналогичное `glms_mat4_mul`, с учётом аффинного преобразования.
- `math\linear\glms_mul_rot` — Выполнить умножение, аналогичное `glm_mat4_mul`, с учётом аффинного преобразования.


<a id="family-scaling"></a>
### Масштаб

- `math\linear\glm_scale` — Масштабировать существующую матрицу преобразования вектором `v` на месте.
- `math\linear\glm_scale2d` — Масштабировать существующую матрицу 2D-преобразования вектором `v` на месте.
- `math\linear\glm_scale2d_make` — Создать матрицу двумерного масштабирования по вектору `v`.
- `math\linear\glm_scale2d_to` — Масштабировать существующую матрицу 2D-преобразования вектором `v` и записать результат в `dest`.
- `math\linear\glm_scale2d_uni` — Равномерно масштабировать существующую матрицу двумерного преобразования с `v = [s, s]`, сохранив результат в той же матрице.
- `math\linear\glm_scale_make` — Создать матрицу масштабирования по вектору `v`.
- `math\linear\glm_scale_to` — Масштабировать существующую матрицу преобразования вектором `v` и записать результат в `dest`.
- `math\linear\glm_scale_uni` — Равномерно масштабировать существующую матрицу преобразования с `v = [s, s, s]`, сохранив результат в той же матрице.
- `math\linear\glm_scaled2d` — Масштабировать существующую матрицу 2D-преобразования вектором `v`.
- `math\linear\glm_scaled2d_uni` — Равномерно масштабировать существующую матрицу двумерного преобразования с `v = [s, s]`.
- `math\linear\glm_uniscaled` — Проверить, что матрица масштабирует равномерно.
- `math\linear\glmc_scale`
- `math\linear\glmc_scale2d`
- `math\linear\glmc_scale2d_make`
- `math\linear\glmc_scale2d_to`
- `math\linear\glmc_scale2d_uni`
- `math\linear\glmc_scale_make`
- `math\linear\glmc_scale_to`
- `math\linear\glmc_scale_uni`
- `math\linear\glmc_uniscaled`
- `math\linear\glms_scale` — Масштабировать существующую матрицу преобразования вектором `v` на месте.
- `math\linear\glms_scale2d` — Масштабировать существующую матрицу 2D-преобразования вектором `v` на месте.
- `math\linear\glms_scale2d_make` — Создать матрицу двумерного масштабирования по вектору `v`.
- `math\linear\glms_scale2d_uni` — Равномерно масштабировать матрицу двумерного преобразования и вернуть результат.
- `math\linear\glms_scale_make` — Создать матрицу масштабирования по вектору `v`.
- `math\linear\glms_scale_uni` — Равномерно масштабировать существующую матрицу преобразования с `v = [s, s, s]`, сохранив результат в той же матрице.
- `math\linear\glms_uniscaled` — Проверить, что матрица масштабирует равномерно.


<a id="family-translation"></a>
### Перенос

- `math\linear\glm_translate` — Добавить перенос на вектор `v` к существующей матрице преобразования на месте.
- `math\linear\glm_translate2d` — Добавить перенос на вектор `v` к существующей матрице 2D-преобразования на месте.
- `math\linear\glm_translate2d_make` — Создать матрицу двумерного переноса по вектору `v`.
- `math\linear\glm_translate2d_to` — Добавить перенос на вектор `v` к существующей матрице 2D-преобразования и записать результат в `dest`.
- `math\linear\glm_translate2d_x` — Добавить перенос по x к существующей матрице 2D-преобразования.
- `math\linear\glm_translate2d_y` — Добавить перенос по y к существующей матрице 2D-преобразования.
- `math\linear\glm_translate_make` — Создать матрицу переноса по вектору `v`.
- `math\linear\glm_translate_to` — Добавить перенос на вектор `v` к существующей матрице преобразования и записать результат в `dest`.
- `math\linear\glm_translate_x` — Добавить перенос по x к существующей матрице преобразования.
- `math\linear\glm_translate_y` — Добавить перенос по y к существующей матрице преобразования.
- `math\linear\glm_translate_z` — Добавить перенос по z к существующей матрице преобразования.
- `math\linear\glm_translated` — Добавить перенос на вектор `v` к существующей матрице преобразования на месте.
- `math\linear\glm_translated2d` — Добавить перенос на вектор `v` к существующей матрице преобразования на месте.
- `math\linear\glm_translated2d_x` — Добавить перенос по x к существующей матрице преобразования.
- `math\linear\glm_translated2d_y` — Добавить перенос по y к существующей матрице преобразования.
- `math\linear\glm_translated_to` — Добавить перенос на вектор `v` к существующей матрице преобразования и записать результат в `dest`.
- `math\linear\glm_translated_x` — Добавить перенос по x к существующей матрице преобразования.
- `math\linear\glm_translated_y` — Добавить перенос по y к существующей матрице преобразования.
- `math\linear\glm_translated_z` — Добавить перенос по z к существующей матрице преобразования.
- `math\linear\glmc_translate`
- `math\linear\glmc_translate2d`
- `math\linear\glmc_translate2d_make`
- `math\linear\glmc_translate2d_to`
- `math\linear\glmc_translate2d_x`
- `math\linear\glmc_translate2d_y`
- `math\linear\glmc_translate_make`
- `math\linear\glmc_translate_to`
- `math\linear\glmc_translate_x`
- `math\linear\glmc_translate_y`
- `math\linear\glmc_translate_z`
- `math\linear\glmc_translated`
- `math\linear\glmc_translated_to`
- `math\linear\glmc_translated_x`
- `math\linear\glmc_translated_y`
- `math\linear\glmc_translated_z`
- `math\linear\glms_translate` — Добавить перенос на вектор `v` к существующей матрице преобразования на месте.
- `math\linear\glms_translate2d` — Добавить перенос на вектор `v` к существующей матрице 2D-преобразования на месте.
- `math\linear\glms_translate2d_make` — Создать матрицу двумерного переноса по вектору `v`.
- `math\linear\glms_translate2d_x` — Добавить перенос по x к существующей матрице 2D-преобразования.
- `math\linear\glms_translate2d_y` — Добавить перенос по y к существующей матрице 2D-преобразования.
- `math\linear\glms_translate_make` — Создать матрицу переноса по вектору `v`.
- `math\linear\glms_translate_x` — Добавить перенос по x к существующей матрице преобразования.
- `math\linear\glms_translate_y` — Добавить перенос по y к существующей матрице преобразования.
- `math\linear\glms_translate_z` — Добавить перенос по z к существующей матрице преобразования.
- `math\linear\glms_translated` — Добавить перенос на вектор `v` к существующей матрице преобразования на месте.
- `math\linear\glms_translated_x` — Добавить перенос по x к существующей матрице преобразования.
- `math\linear\glms_translated_y` — Добавить перенос по y к существующей матрице преобразования.
- `math\linear\glms_translated_z` — Добавить перенос по z к существующей матрице преобразования.


[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
