# Матрицы и системы уравнений — 1

Матрицы и системы уравнений — библиотека cglm.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Группа: `math\linear`.

Размер матрицы выбирается явно. В именах cglm `matCxR` означает C столбцов и R строк; `mat4` — матрицу 4 × 4. Матричное умножение учитывает внутренний размер и порядок множителей; транспонирование меняет местами строки и столбцы.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/extras_cglm.lm3) | Векторы, матрицы, кватернионы и преобразования для графики. |

<a id="purpose-matrices"></a>
## Матрицы и системы уравнений

Построение и преобразование матриц, матричная арифметика и решение линейных систем.


<a id="family-matrix2"></a>
### Матрицы 2 × 2

- `math\linear\glm_mat2_copy` — Скопировать `mat2 mat` в `mat2 dest`.
- `math\linear\glm_mat2_det`
- `math\linear\glm_mat2_identity` — Сделать матрицу `mat2 m` единичной.
- `math\linear\glm_mat2_identity_array` — Сделать единичной каждую матрицу массива `mat2 mats`.
- `math\linear\glm_mat2_inv` — Вычислить обратную матрицу `mat2 mat` и сохранить в `mat2 dest`.
- `math\linear\glm_mat2_make` — Создать `mat2 dest` из данных по указателю `src`.
- `math\linear\glm_mat2_mul` — Умножить `mat2 m1` на `mat2 m2` и сохранить в `mat2 dest`.
- `math\linear\glm_mat2_mulv` — Умножить `mat2 m` на `vec2 v` и сохранить в `vec2 dest`.
- `math\linear\glm_mat2_print`
- `math\linear\glm_mat2_rmc` — Вычислить `R * M * C`, где `R` — вектор-строка, `M` — матрица, `C` — вектор-столбец.
- `math\linear\glm_mat2_scale` — Умножить `mat2 m` на скаляр `s`.
- `math\linear\glm_mat2_swap_col` — Поменять местами два столбца `mat2 mat` в той же матрице.
- `math\linear\glm_mat2_swap_row` — Поменять местами две строки `mat2 mat` в той же матрице.
- `math\linear\glm_mat2_trace` — Получить след матрицы.
- `math\linear\glm_mat2_transpose` — Транспонировать `mat2 m` в той же матрице.
- `math\linear\glm_mat2_transpose_to` — Транспонировать `mat2 mat` в `mat2 dest`.
- `math\linear\glm_mat2_zero` — Обнулить `mat2 m`.
- `math\linear\glmc_mat2_copy`
- `math\linear\glmc_mat2_det`
- `math\linear\glmc_mat2_identity`
- `math\linear\glmc_mat2_identity_array`
- `math\linear\glmc_mat2_inv`
- `math\linear\glmc_mat2_make`
- `math\linear\glmc_mat2_mul`
- `math\linear\glmc_mat2_mulv`
- `math\linear\glmc_mat2_rmc`
- `math\linear\glmc_mat2_scale`
- `math\linear\glmc_mat2_swap_col`
- `math\linear\glmc_mat2_swap_row`
- `math\linear\glmc_mat2_trace`
- `math\linear\glmc_mat2_transpose`
- `math\linear\glmc_mat2_transpose_to`
- `math\linear\glmc_mat2_zero`
- `math\linear\glms_mat2_`
- `math\linear\glms_mat2_det`
- `math\linear\glms_mat2_identity`
- `math\linear\glms_mat2_identity_array`
- `math\linear\glms_mat2_inv`
- `math\linear\glms_mat2_make`
- `math\linear\glms_mat2_mul`
- `math\linear\glms_mat2_mulv`
- `math\linear\glms_mat2_rmc`
- `math\linear\glms_mat2_scale`
- `math\linear\glms_mat2_swap_col`
- `math\linear\glms_mat2_swap_row`
- `math\linear\glms_mat2_trace`
- `math\linear\glms_mat2_transpose`
- `math\linear\glms_mat2_zero`


<a id="family-rectangular"></a>
### Прямоугольные матрицы

- `math\linear\glm_mat2x3_copy` — Скопировать `mat2x3 src` в `mat2x3 dest`.
- `math\linear\glm_mat2x3_make` — Создать `mat2x3 dest` из данных по указателю `src`.
- `math\linear\glm_mat2x3_mul` — Умножить `mat2x3 m1` на `mat3x2 m2` и сохранить в `mat3 dest`.
- `math\linear\glm_mat2x3_mulv` — Умножить `mat2x3 m` на `vec2 v` и сохранить в `vec3 dest`.
- `math\linear\glm_mat2x3_scale` — Умножить `mat2x3 m` на скаляр `s`.
- `math\linear\glm_mat2x3_transpose` — Транспонировать `mat2x3 src` в `mat3x2 dest`.
- `math\linear\glm_mat2x3_zero` — Обнулить `mat2x3 m`.
- `math\linear\glm_mat2x4_copy` — Скопировать `mat2x4 src` в `mat2x4 dest`.
- `math\linear\glm_mat2x4_make` — Создать `mat2x4 dest` из данных по указателю `src`.
- `math\linear\glm_mat2x4_mul` — Умножить `mat2x4 m1` на `mat4x2 m2` и сохранить в `mat4 dest`.
- `math\linear\glm_mat2x4_mulv` — Умножить `mat2x4 m` на `vec2 v` и сохранить в `vec4 dest`.
- `math\linear\glm_mat2x4_scale` — Умножить `mat2x4 m` на скаляр `s`.
- `math\linear\glm_mat2x4_transpose` — Транспонировать `mat2x4 src` в `mat4x2 dest`.
- `math\linear\glm_mat2x4_zero` — Обнулить `mat2x4 m`.
- `math\linear\glm_mat3x2_copy` — Скопировать `mat3x2 src` в `mat3x2 dest`.
- `math\linear\glm_mat3x2_make` — Создать `mat3x2 dest` из данных по указателю `src`.
- `math\linear\glm_mat3x2_mul` — Умножить `mat3x2 m1` на `mat2x3 m2` и сохранить в `mat2 dest`.
- `math\linear\glm_mat3x2_mulv` — Умножить `mat3x2 m` на `vec3 v` и сохранить в `vec2 dest`.
- `math\linear\glm_mat3x2_scale` — Умножить `mat3x2 m` на скаляр `s`.
- `math\linear\glm_mat3x2_transpose` — Транспонировать `mat3x2 src` в `mat2x3 dest`.
- `math\linear\glm_mat3x2_zero` — Обнулить `mat3x2 m`.
- `math\linear\glm_mat3x4_copy` — Скопировать `mat3x4 src` в `mat3x4 dest`.
- `math\linear\glm_mat3x4_make` — Создать `mat3x4 dest` из данных по указателю `src`.
- `math\linear\glm_mat3x4_mul` — Умножить `mat3x4 m1` на `mat4x3 m2` и сохранить в `mat4 dest`.
- `math\linear\glm_mat3x4_mulv` — Умножить `mat3x4 m` на `vec3 v` и сохранить в `vec4 dest`.
- `math\linear\glm_mat3x4_scale` — Умножить `mat3x4 m` на скаляр `s`.
- `math\linear\glm_mat3x4_transpose` — Транспонировать `mat3x4 src` в `mat4x3 dest`.
- `math\linear\glm_mat3x4_zero` — Обнулить `mat3x4 m`.
- `math\linear\glm_mat4x2_copy` — Скопировать `mat4x2 src` в `mat4x2 dest`.
- `math\linear\glm_mat4x2_make` — Создать `mat4x2 dest` из данных по указателю `src`.
- `math\linear\glm_mat4x2_mul` — Умножить `mat4x2 m1` на `mat2x4 m2` и сохранить в `mat2 dest`.
- `math\linear\glm_mat4x2_mulv` — Умножить `mat4x2 m` на `vec4 v` и сохранить в `vec2 dest`.
- `math\linear\glm_mat4x2_scale` — Умножить `mat4x2 m` на скаляр `s`.
- `math\linear\glm_mat4x2_transpose` — Транспонировать `mat4x2 src` в `mat2x4 dest`.
- `math\linear\glm_mat4x2_zero` — Обнулить `mat4x2 m`.
- `math\linear\glm_mat4x3_copy` — Скопировать `mat4x3 src` в `mat4x3 dest`.
- `math\linear\glm_mat4x3_make` — Создать `mat4x3 dest` из данных по указателю `src`.
- `math\linear\glm_mat4x3_mul` — Умножить `mat4x3 m1` на `mat3x4 m2` и сохранить в `mat3 dest`.
- `math\linear\glm_mat4x3_mulv` — Умножить `mat4x3 m` на `vec4 v` и сохранить в `vec3 dest`.
- `math\linear\glm_mat4x3_scale` — Умножить `mat4x3 m` на скаляр `s`.
- `math\linear\glm_mat4x3_transpose` — Транспонировать `mat4x3 src` в `mat3x4 dest`.
- `math\linear\glm_mat4x3_zero` — Обнулить `mat4x3 m`.
- `math\linear\glmc_mat2x3_copy`
- `math\linear\glmc_mat2x3_make`
- `math\linear\glmc_mat2x3_mul`
- `math\linear\glmc_mat2x3_mulv`
- `math\linear\glmc_mat2x3_scale`
- `math\linear\glmc_mat2x3_transpose`
- `math\linear\glmc_mat2x3_zero`
- `math\linear\glmc_mat2x4_copy`
- `math\linear\glmc_mat2x4_make`
- `math\linear\glmc_mat2x4_mul`
- `math\linear\glmc_mat2x4_mulv`
- `math\linear\glmc_mat2x4_scale`
- `math\linear\glmc_mat2x4_transpose`
- `math\linear\glmc_mat2x4_zero`
- `math\linear\glmc_mat3x2_copy`
- `math\linear\glmc_mat3x2_make`
- `math\linear\glmc_mat3x2_mul`
- `math\linear\glmc_mat3x2_mulv`
- `math\linear\glmc_mat3x2_scale`
- `math\linear\glmc_mat3x2_transpose`
- `math\linear\glmc_mat3x2_zero`
- `math\linear\glmc_mat3x4_copy`
- `math\linear\glmc_mat3x4_make`
- `math\linear\glmc_mat3x4_mul`
- `math\linear\glmc_mat3x4_mulv`
- `math\linear\glmc_mat3x4_scale`
- `math\linear\glmc_mat3x4_transpose`
- `math\linear\glmc_mat3x4_zero`
- `math\linear\glmc_mat4x2_copy`
- `math\linear\glmc_mat4x2_make`
- `math\linear\glmc_mat4x2_mul`
- `math\linear\glmc_mat4x2_mulv`
- `math\linear\glmc_mat4x2_scale`
- `math\linear\glmc_mat4x2_transpose`
- `math\linear\glmc_mat4x2_zero`
- `math\linear\glmc_mat4x3_copy`
- `math\linear\glmc_mat4x3_make`
- `math\linear\glmc_mat4x3_mul`
- `math\linear\glmc_mat4x3_mulv`
- `math\linear\glmc_mat4x3_scale`
- `math\linear\glmc_mat4x3_transpose`
- `math\linear\glmc_mat4x3_zero`
- `math\linear\glms_mat2x3_`
- `math\linear\glms_mat2x3_make`
- `math\linear\glms_mat2x3_mul`
- `math\linear\glms_mat2x3_mulv`
- `math\linear\glms_mat2x3_scale`
- `math\linear\glms_mat2x3_transpose`
- `math\linear\glms_mat2x3_zero`
- `math\linear\glms_mat2x4_`
- `math\linear\glms_mat2x4_make`
- `math\linear\glms_mat2x4_mul`
- `math\linear\glms_mat2x4_mulv`
- `math\linear\glms_mat2x4_scale`
- `math\linear\glms_mat2x4_transpose`
- `math\linear\glms_mat2x4_zero`
- `math\linear\glms_mat3x2_`
- `math\linear\glms_mat3x2_make`
- `math\linear\glms_mat3x2_mul`
- `math\linear\glms_mat3x2_mulv`
- `math\linear\glms_mat3x2_scale`
- `math\linear\glms_mat3x2_transpose`
- `math\linear\glms_mat3x2_zero`
- `math\linear\glms_mat3x4_`
- `math\linear\glms_mat3x4_make`
- `math\linear\glms_mat3x4_mul`
- `math\linear\glms_mat3x4_mulv`
- `math\linear\glms_mat3x4_scale`
- `math\linear\glms_mat3x4_transpose`
- `math\linear\glms_mat3x4_zero`


<a id="family-matrix3"></a>
### Матрицы 3 × 3

- `math\linear\glm_mat3_applesimd` — Преобразовать `mat3` в тип Apple SIMD `simd_float3x3`.
- `math\linear\glm_mat3_copy` — Скопировать все компоненты `mat` в `dest`.
- `math\linear\glm_mat3_det`
- `math\linear\glm_mat3_identity`
- `math\linear\glm_mat3_identity_array` — Заполнить массив матриц единичными матрицами.
- `math\linear\glm_mat3_inv` — Обратить `mat3` и записать результат в `dest`.
- `math\linear\glm_mat3_make` — Создать матрицу `mat3` из данных по указателю.
- `math\linear\glm_mat3_mul` — Перемножить `m1` и `m2`, записав результат в `dest`.
- `math\linear\glm_mat3_mulv` — Умножить `mat3` на вектор-столбец `vec3` и записать в вектор `dest`.
- `math\linear\glm_mat3_print`
- `math\linear\glm_mat3_rmc` — Вычислить `R * M * C`, где R — вектор-строка, M — матрица, C — вектор-столбец.
- `math\linear\glm_mat3_scale` — Умножить матрицу на скаляр.
- `math\linear\glm_mat3_swap_col` — Поменять местами два столбца матрицы.
- `math\linear\glm_mat3_swap_row` — Поменять местами две строки матрицы.
- `math\linear\glm_mat3_textrans` — Создать матрицу `mat3` из параметров преобразования текстуры.
- `math\linear\glm_mat3_trace`
- `math\linear\glm_mat3_transpose` — Транспонировать `mat3` на месте.
- `math\linear\glm_mat3_transpose_to` — Транспонировать `mat3` и записать результат в `dest`.
- `math\linear\glm_mat3_zero` — Обнулить указанную матрицу.
- `math\linear\glmc_mat3_copy`
- `math\linear\glmc_mat3_det`
- `math\linear\glmc_mat3_identity`
- `math\linear\glmc_mat3_identity_array`
- `math\linear\glmc_mat3_inv`
- `math\linear\glmc_mat3_make`
- `math\linear\glmc_mat3_mul`
- `math\linear\glmc_mat3_mulv`
- `math\linear\glmc_mat3_print`
- `math\linear\glmc_mat3_rmc`
- `math\linear\glmc_mat3_scale`
- `math\linear\glmc_mat3_swap_col`
- `math\linear\glmc_mat3_swap_row`
- `math\linear\glmc_mat3_textrans`
- `math\linear\glmc_mat3_trace`
- `math\linear\glmc_mat3_transpose`
- `math\linear\glmc_mat3_transpose_to`
- `math\linear\glmc_mat3_zero`
- `math\linear\glms_mat3_`
- `math\linear\glms_mat3_copy`
- `math\linear\glms_mat3_det`
- `math\linear\glms_mat3_identity`
- `math\linear\glms_mat3_identity_array`
- `math\linear\glms_mat3_inv`
- `math\linear\glms_mat3_make`
- `math\linear\glms_mat3_mul`
- `math\linear\glms_mat3_mulv`
- `math\linear\glms_mat3_print`
- `math\linear\glms_mat3_rmc`
- `math\linear\glms_mat3_scale`
- `math\linear\glms_mat3_swap_col`
- `math\linear\glms_mat3_swap_row`
- `math\linear\glms_mat3_textrans`
- `math\linear\glms_mat3_trace`
- `math\linear\glms_mat3_transpose`
- `math\linear\glms_mat3_zero`


<a id="family-matrix4"></a>
### Матрицы 4 × 4

- `math\linear\glm_mat4_applesimd` — Преобразовать `mat4` в тип Apple SIMD `simd_float4x4`.
- `math\linear\glm_mat4_copy` — Скопировать все компоненты `mat` в `dest`.
- `math\linear\glm_mat4_det`
- `math\linear\glm_mat4_identity`
- `math\linear\glm_mat4_identity_array` — Заполнить массив матриц единичными матрицами.
- `math\linear\glm_mat4_ins3` — Скопировать `mat3` в верхнюю левую часть `mat4`.
- `math\linear\glm_mat4_inv` — Обратить `mat4` и записать результат в `dest`.
- `math\linear\glm_mat4_inv_fast` — Обратить `mat4` и записать результат в `dest`.
- `math\linear\glm_mat4_make` — Создать матрицу `mat4` из данных по указателю.
- `math\linear\glm_mat4_mul` — Перемножить `m1` и `m2`, записав результат в `dest`.
- `math\linear\glm_mat4_mulN` — Перемножить N матриц `mat4` и записать результат в `dest`.
- `math\linear\glm_mat4_mulv` — Умножить `mat4` на вектор-столбец `vec4` и записать в вектор `dest`.
- `math\linear\glm_mat4_mulv3` — Умножить вектор на `mat4`.
- `math\linear\glm_mat4_pick3` — Скопировать верхнюю левую часть `mat4` в `mat3`.
- `math\linear\glm_mat4_pick3t` — Скопировать верхнюю левую часть `mat4` в `mat3` с транспонированием.
- `math\linear\glm_mat4_print`
- `math\linear\glm_mat4_rmc` — Вычислить `R * M * C`, где R — вектор-строка, M — матрица, C — вектор-столбец.
- `math\linear\glm_mat4_scale` — Умножить матрицу на скаляр.
- `math\linear\glm_mat4_scale_p` — Умножить матрицу на скаляр без SIMD-оптимизации.
- `math\linear\glm_mat4_swap_col` — Поменять местами два столбца матрицы.
- `math\linear\glm_mat4_swap_row` — Поменять местами две строки матрицы.
- `math\linear\glm_mat4_textrans` — Создать матрицу `mat4` из параметров преобразования текстуры.
- `math\linear\glm_mat4_trace`
- `math\linear\glm_mat4_trace3` — След вращательной части матрицы.
- `math\linear\glm_mat4_transpose` — Транспонировать `mat4` на месте.
- `math\linear\glm_mat4_transpose_to` — Транспонировать `mat4` и записать результат в `dest`.
- `math\linear\glm_mat4_ucopy` — Скопировать все компоненты `mat` в `dest`.
- `math\linear\glm_mat4_zero` — Обнулить указанную матрицу.
- `math\linear\glm_pickmatrix` — Задать область выбора.
- `math\linear\glmc_mat4_copy`
- `math\linear\glmc_mat4_det`
- `math\linear\glmc_mat4_identity`
- `math\linear\glmc_mat4_identity_array`
- `math\linear\glmc_mat4_ins3`
- `math\linear\glmc_mat4_inv`
- `math\linear\glmc_mat4_inv_fast`
- `math\linear\glmc_mat4_inv_precise`
- `math\linear\glmc_mat4_make`
- `math\linear\glmc_mat4_mul`
- `math\linear\glmc_mat4_mulN`
- `math\linear\glmc_mat4_mulv`
- `math\linear\glmc_mat4_mulv3`
- `math\linear\glmc_mat4_pick3`
- `math\linear\glmc_mat4_pick3t`
- `math\linear\glmc_mat4_print`
- `math\linear\glmc_mat4_rmc`
- `math\linear\glmc_mat4_scale`
- `math\linear\glmc_mat4_scale_p`
- `math\linear\glmc_mat4_swap_col`
- `math\linear\glmc_mat4_swap_row`
- `math\linear\glmc_mat4_textrans`
- `math\linear\glmc_mat4_trace`
- `math\linear\glmc_mat4_trace3`
- `math\linear\glmc_mat4_transpose`
- `math\linear\glmc_mat4_transpose_to`
- `math\linear\glmc_mat4_ucopy`
- `math\linear\glmc_mat4_zero`
- `math\linear\glmc_pickmatrix`
- `math\linear\glms_mat4_`
- `math\linear\glms_mat4_copy`
- `math\linear\glms_mat4_det`
- `math\linear\glms_mat4_identity`
- `math\linear\glms_mat4_identity_array`
- `math\linear\glms_mat4_ins3`
- `math\linear\glms_mat4_inv`
- `math\linear\glms_mat4_inv_fast`
- `math\linear\glms_mat4_make`
- `math\linear\glms_mat4_mul`
- `math\linear\glms_mat4_mulN`
- `math\linear\glms_mat4_mulv`
- `math\linear\glms_mat4_mulv3`
- `math\linear\glms_mat4_pick3`
- `math\linear\glms_mat4_pick3t`
- `math\linear\glms_mat4_print`
- `math\linear\glms_mat4_rmc`
- `math\linear\glms_mat4_scale`
- `math\linear\glms_mat4_scale_p`
- `math\linear\glms_mat4_swap_col`
- `math\linear\glms_mat4_swap_row`
- `math\linear\glms_mat4_textrans`
- `math\linear\glms_mat4_trace`
- `math\linear\glms_mat4_trace3`
- `math\linear\glms_mat4_transpose`
- `math\linear\glms_mat4_ucopy`
- `math\linear\glms_mat4_zero`


[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
