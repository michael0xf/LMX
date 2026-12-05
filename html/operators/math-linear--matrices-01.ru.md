# Матрицы и системы уравнений — 1

Матрицы и системы уравнений — библиотека cglm.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\linear`.

Размер матрицы выбирается явно. В именах cglm `matCxR` означает C столбцов и R строк; `mat4` — матрицу 4 × 4. Матричное умножение учитывает внутренний размер и порядок множителей; транспонирование меняет местами строки и столбцы.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L9029) | Векторы, матрицы, кватернионы и преобразования для графики. |

<a id="purpose-matrices"></a>
## Матрицы и системы уравнений

Построение и преобразование матриц, матричная арифметика и решение линейных систем.


<a id="family-matrix2"></a>
### Матрицы 2 × 2

| Аргументы | Назначение и использование |
| --- | --- |
| `m`, `mat`, `src`, `m1`, `m2` | Матрицы cglm хранят столбцы: `matCxR` содержит C столбцов по R элементов. При умножении `m1 × m2` число столбцов первой совпадает с числом строк второй. |
| `dest` | Место для результата соответствующего размера. `glms_*` возвращает матрицу-структуру значением; транспонирование без отдельного назначения меняет исходную квадратную матрицу. |
| `v`, `s` | `v` — входной вектор, `s` — скаляр масштаба; `last` дополняет vec3 четвёртым компонентом при умножении на mat4. |
| `mats`, `count` | Массив матриц и число матриц для пакетной инициализации или последовательного умножения. |
| `col1`, `col2`, `row1`, `row2` | Индексы переставляемых столбцов или строк, начиная с нуля. |
| `r`, `c` | В `rmc` — входные векторы строки и столбца: возвращается скаляр `r × m × c`. |

- [`math\linear\mat2_copy`](../../docs/core_catalog/bindings/math.lm2#L49524) — Скопировать `mat2 mat` в `mat2 dest`.
- [`math\linear\mat2_det`](../../docs/core_catalog/bindings/math.lm2#L49525)
- [`math\linear\mat2_identity`](../../docs/core_catalog/bindings/math.lm2#L49526) — Сделать матрицу `mat2 m` единичной.
- [`math\linear\mat2_identity_array`](../../docs/core_catalog/bindings/math.lm2#L49527) — Сделать единичной каждую матрицу массива `mat2 mats`.
- [`math\linear\mat2_inv`](../../docs/core_catalog/bindings/math.lm2#L49528) — Вычислить обратную матрицу `mat2 mat` и сохранить в `mat2 dest`.
- [`math\linear\mat2_make`](../../docs/core_catalog/bindings/math.lm2#L49529) — Создать `mat2 dest` из данных по указателю `src`.
- [`math\linear\mat2_mul`](../../docs/core_catalog/bindings/math.lm2#L49530) — Умножить `mat2 m1` на `mat2 m2` и сохранить в `mat2 dest`.
- [`math\linear\mat2_mulv`](../../docs/core_catalog/bindings/math.lm2#L49531) — Умножить `mat2 m` на `vec2 v` и сохранить в `vec2 dest`.
- [`math\linear\mat2_print`](../../docs/core_catalog/bindings/math.lm2#L49532)
- [`math\linear\mat2_rmc`](../../docs/core_catalog/bindings/math.lm2#L49533) — Вычислить `R * M * C`, где `R` — вектор-строка, `M` — матрица, `C` — вектор-столбец.
- [`math\linear\mat2_scale`](../../docs/core_catalog/bindings/math.lm2#L49534) — Умножить `mat2 m` на скаляр `s`.
- [`math\linear\mat2_swap_col`](../../docs/core_catalog/bindings/math.lm2#L49535) — Поменять местами два столбца `mat2 mat` в той же матрице.
- [`math\linear\mat2_swap_row`](../../docs/core_catalog/bindings/math.lm2#L49536) — Поменять местами две строки `mat2 mat` в той же матрице.
- [`math\linear\mat2_trace`](../../docs/core_catalog/bindings/math.lm2#L49537) — Получить след матрицы.
- [`math\linear\mat2_transpose`](../../docs/core_catalog/bindings/math.lm2#L49538) — Транспонировать `mat2 m` в той же матрице.
- [`math\linear\mat2_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L49539) — Транспонировать `mat2 mat` в `mat2 dest`.
- [`math\linear\mat2_zero`](../../docs/core_catalog/bindings/math.lm2#L49540) — Обнулить `mat2 m`.
- [`math\linear\glmc_mat2_copy`](../../docs/core_catalog/bindings/math.lm2#L48108)
- [`math\linear\glmc_mat2_det`](../../docs/core_catalog/bindings/math.lm2#L48109)
- [`math\linear\glmc_mat2_identity`](../../docs/core_catalog/bindings/math.lm2#L48110)
- [`math\linear\glmc_mat2_identity_array`](../../docs/core_catalog/bindings/math.lm2#L48111)
- [`math\linear\glmc_mat2_inv`](../../docs/core_catalog/bindings/math.lm2#L48112)
- [`math\linear\glmc_mat2_make`](../../docs/core_catalog/bindings/math.lm2#L48113)
- [`math\linear\glmc_mat2_mul`](../../docs/core_catalog/bindings/math.lm2#L48114)
- [`math\linear\glmc_mat2_mulv`](../../docs/core_catalog/bindings/math.lm2#L48115)
- [`math\linear\glmc_mat2_rmc`](../../docs/core_catalog/bindings/math.lm2#L48116)
- [`math\linear\glmc_mat2_scale`](../../docs/core_catalog/bindings/math.lm2#L48117)
- [`math\linear\glmc_mat2_swap_col`](../../docs/core_catalog/bindings/math.lm2#L48118)
- [`math\linear\glmc_mat2_swap_row`](../../docs/core_catalog/bindings/math.lm2#L48119)
- [`math\linear\glmc_mat2_trace`](../../docs/core_catalog/bindings/math.lm2#L48120)
- [`math\linear\glmc_mat2_transpose`](../../docs/core_catalog/bindings/math.lm2#L48121)
- [`math\linear\glmc_mat2_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L48122)
- [`math\linear\glmc_mat2_zero`](../../docs/core_catalog/bindings/math.lm2#L48123)
- [`math\linear\glms_mat2_`](../../docs/core_catalog/bindings/math.lm2#L48841)
- [`math\linear\glms_mat2_det`](../../docs/core_catalog/bindings/math.lm2#L48842)
- [`math\linear\glms_mat2_identity`](../../docs/core_catalog/bindings/math.lm2#L48843)
- [`math\linear\glms_mat2_identity_array`](../../docs/core_catalog/bindings/math.lm2#L48844)
- [`math\linear\glms_mat2_inv`](../../docs/core_catalog/bindings/math.lm2#L48845)
- [`math\linear\glms_mat2_make`](../../docs/core_catalog/bindings/math.lm2#L48846)
- [`math\linear\glms_mat2_mul`](../../docs/core_catalog/bindings/math.lm2#L48847)
- [`math\linear\glms_mat2_mulv`](../../docs/core_catalog/bindings/math.lm2#L48848)
- [`math\linear\glms_mat2_rmc`](../../docs/core_catalog/bindings/math.lm2#L48849)
- [`math\linear\glms_mat2_scale`](../../docs/core_catalog/bindings/math.lm2#L48850)
- [`math\linear\glms_mat2_swap_col`](../../docs/core_catalog/bindings/math.lm2#L48851)
- [`math\linear\glms_mat2_swap_row`](../../docs/core_catalog/bindings/math.lm2#L48852)
- [`math\linear\glms_mat2_trace`](../../docs/core_catalog/bindings/math.lm2#L48853)
- [`math\linear\glms_mat2_transpose`](../../docs/core_catalog/bindings/math.lm2#L48854)
- [`math\linear\glms_mat2_zero`](../../docs/core_catalog/bindings/math.lm2#L48855)


<a id="family-rectangular"></a>
### Прямоугольные матрицы

| Аргументы | Назначение и использование |
| --- | --- |
| `m`, `src`, `m1`, `m2` | Матрицы cglm хранят столбцы: `matCxR` содержит C столбцов по R элементов. При умножении `m1 × m2` число столбцов первой совпадает с числом строк второй. |
| `dest` | Место для результата соответствующего размера. `glms_*` возвращает матрицу-структуру значением; транспонирование без отдельного назначения меняет исходную квадратную матрицу. |
| `v`, `s` | `v` — входной вектор, `s` — скаляр масштаба; `last` дополняет vec3 четвёртым компонентом при умножении на mat4. |

- [`math\linear\mat2x3_copy`](../../docs/core_catalog/bindings/math.lm2#L49541) — Скопировать `mat2x3 src` в `mat2x3 dest`.
- [`math\linear\mat2x3_make`](../../docs/core_catalog/bindings/math.lm2#L49542) — Создать `mat2x3 dest` из данных по указателю `src`.
- [`math\linear\mat2x3_mul`](../../docs/core_catalog/bindings/math.lm2#L49543) — Умножить `mat2x3 m1` на `mat3x2 m2` и сохранить в `mat3 dest`.
- [`math\linear\mat2x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L49544) — Умножить `mat2x3 m` на `vec2 v` и сохранить в `vec3 dest`.
- [`math\linear\mat2x3_scale`](../../docs/core_catalog/bindings/math.lm2#L49545) — Умножить `mat2x3 m` на скаляр `s`.
- [`math\linear\mat2x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L49546) — Транспонировать `mat2x3 src` в `mat3x2 dest`.
- [`math\linear\mat2x3_zero`](../../docs/core_catalog/bindings/math.lm2#L49547) — Обнулить `mat2x3 m`.
- [`math\linear\mat2x4_copy`](../../docs/core_catalog/bindings/math.lm2#L49548) — Скопировать `mat2x4 src` в `mat2x4 dest`.
- [`math\linear\mat2x4_make`](../../docs/core_catalog/bindings/math.lm2#L49549) — Создать `mat2x4 dest` из данных по указателю `src`.
- [`math\linear\mat2x4_mul`](../../docs/core_catalog/bindings/math.lm2#L49550) — Умножить `mat2x4 m1` на `mat4x2 m2` и сохранить в `mat4 dest`.
- [`math\linear\mat2x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L49551) — Умножить `mat2x4 m` на `vec2 v` и сохранить в `vec4 dest`.
- [`math\linear\mat2x4_scale`](../../docs/core_catalog/bindings/math.lm2#L49552) — Умножить `mat2x4 m` на скаляр `s`.
- [`math\linear\mat2x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L49553) — Транспонировать `mat2x4 src` в `mat4x2 dest`.
- [`math\linear\mat2x4_zero`](../../docs/core_catalog/bindings/math.lm2#L49554) — Обнулить `mat2x4 m`.
- [`math\linear\mat3x2_copy`](../../docs/core_catalog/bindings/math.lm2#L49575) — Скопировать `mat3x2 src` в `mat3x2 dest`.
- [`math\linear\mat3x2_make`](../../docs/core_catalog/bindings/math.lm2#L49576) — Создать `mat3x2 dest` из данных по указателю `src`.
- [`math\linear\mat3x2_mul`](../../docs/core_catalog/bindings/math.lm2#L49577) — Умножить `mat3x2 m1` на `mat2x3 m2` и сохранить в `mat2 dest`.
- [`math\linear\mat3x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L49578) — Умножить `mat3x2 m` на `vec3 v` и сохранить в `vec2 dest`.
- [`math\linear\mat3x2_scale`](../../docs/core_catalog/bindings/math.lm2#L49579) — Умножить `mat3x2 m` на скаляр `s`.
- [`math\linear\mat3x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L49580) — Транспонировать `mat3x2 src` в `mat2x3 dest`.
- [`math\linear\mat3x2_zero`](../../docs/core_catalog/bindings/math.lm2#L49581) — Обнулить `mat3x2 m`.
- [`math\linear\mat3x4_copy`](../../docs/core_catalog/bindings/math.lm2#L49582) — Скопировать `mat3x4 src` в `mat3x4 dest`.
- [`math\linear\mat3x4_make`](../../docs/core_catalog/bindings/math.lm2#L49583) — Создать `mat3x4 dest` из данных по указателю `src`.
- [`math\linear\mat3x4_mul`](../../docs/core_catalog/bindings/math.lm2#L49584) — Умножить `mat3x4 m1` на `mat4x3 m2` и сохранить в `mat4 dest`.
- [`math\linear\mat3x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L49585) — Умножить `mat3x4 m` на `vec3 v` и сохранить в `vec4 dest`.
- [`math\linear\mat3x4_scale`](../../docs/core_catalog/bindings/math.lm2#L49586) — Умножить `mat3x4 m` на скаляр `s`.
- [`math\linear\mat3x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L49587) — Транспонировать `mat3x4 src` в `mat4x3 dest`.
- [`math\linear\mat3x4_zero`](../../docs/core_catalog/bindings/math.lm2#L49588) — Обнулить `mat3x4 m`.
- [`math\linear\mat4x2_copy`](../../docs/core_catalog/bindings/math.lm2#L49618) — Скопировать `mat4x2 src` в `mat4x2 dest`.
- [`math\linear\mat4x2_make`](../../docs/core_catalog/bindings/math.lm2#L49619) — Создать `mat4x2 dest` из данных по указателю `src`.
- [`math\linear\mat4x2_mul`](../../docs/core_catalog/bindings/math.lm2#L49620) — Умножить `mat4x2 m1` на `mat2x4 m2` и сохранить в `mat2 dest`.
- [`math\linear\mat4x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L49621) — Умножить `mat4x2 m` на `vec4 v` и сохранить в `vec2 dest`.
- [`math\linear\mat4x2_scale`](../../docs/core_catalog/bindings/math.lm2#L49622) — Умножить `mat4x2 m` на скаляр `s`.
- [`math\linear\mat4x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L49623) — Транспонировать `mat4x2 src` в `mat2x4 dest`.
- [`math\linear\mat4x2_zero`](../../docs/core_catalog/bindings/math.lm2#L49624) — Обнулить `mat4x2 m`.
- [`math\linear\mat4x3_copy`](../../docs/core_catalog/bindings/math.lm2#L49625) — Скопировать `mat4x3 src` в `mat4x3 dest`.
- [`math\linear\mat4x3_make`](../../docs/core_catalog/bindings/math.lm2#L49626) — Создать `mat4x3 dest` из данных по указателю `src`.
- [`math\linear\mat4x3_mul`](../../docs/core_catalog/bindings/math.lm2#L49627) — Умножить `mat4x3 m1` на `mat3x4 m2` и сохранить в `mat3 dest`.
- [`math\linear\mat4x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L49628) — Умножить `mat4x3 m` на `vec4 v` и сохранить в `vec3 dest`.
- [`math\linear\mat4x3_scale`](../../docs/core_catalog/bindings/math.lm2#L49629) — Умножить `mat4x3 m` на скаляр `s`.
- [`math\linear\mat4x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L49630) — Транспонировать `mat4x3 src` в `mat3x4 dest`.
- [`math\linear\mat4x3_zero`](../../docs/core_catalog/bindings/math.lm2#L49631) — Обнулить `mat4x3 m`.
- [`math\linear\glmc_mat2x3_copy`](../../docs/core_catalog/bindings/math.lm2#L48124)
- [`math\linear\glmc_mat2x3_make`](../../docs/core_catalog/bindings/math.lm2#L48125)
- [`math\linear\glmc_mat2x3_mul`](../../docs/core_catalog/bindings/math.lm2#L48126)
- [`math\linear\glmc_mat2x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L48127)
- [`math\linear\glmc_mat2x3_scale`](../../docs/core_catalog/bindings/math.lm2#L48128)
- [`math\linear\glmc_mat2x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L48129)
- [`math\linear\glmc_mat2x3_zero`](../../docs/core_catalog/bindings/math.lm2#L48130)
- [`math\linear\glmc_mat2x4_copy`](../../docs/core_catalog/bindings/math.lm2#L48131)
- [`math\linear\glmc_mat2x4_make`](../../docs/core_catalog/bindings/math.lm2#L48132)
- [`math\linear\glmc_mat2x4_mul`](../../docs/core_catalog/bindings/math.lm2#L48133)
- [`math\linear\glmc_mat2x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L48134)
- [`math\linear\glmc_mat2x4_scale`](../../docs/core_catalog/bindings/math.lm2#L48135)
- [`math\linear\glmc_mat2x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L48136)
- [`math\linear\glmc_mat2x4_zero`](../../docs/core_catalog/bindings/math.lm2#L48137)
- [`math\linear\glmc_mat3x2_copy`](../../docs/core_catalog/bindings/math.lm2#L48157)
- [`math\linear\glmc_mat3x2_make`](../../docs/core_catalog/bindings/math.lm2#L48158)
- [`math\linear\glmc_mat3x2_mul`](../../docs/core_catalog/bindings/math.lm2#L48159)
- [`math\linear\glmc_mat3x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L48160)
- [`math\linear\glmc_mat3x2_scale`](../../docs/core_catalog/bindings/math.lm2#L48161)
- [`math\linear\glmc_mat3x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L48162)
- [`math\linear\glmc_mat3x2_zero`](../../docs/core_catalog/bindings/math.lm2#L48163)
- [`math\linear\glmc_mat3x4_copy`](../../docs/core_catalog/bindings/math.lm2#L48164)
- [`math\linear\glmc_mat3x4_make`](../../docs/core_catalog/bindings/math.lm2#L48165)
- [`math\linear\glmc_mat3x4_mul`](../../docs/core_catalog/bindings/math.lm2#L48166)
- [`math\linear\glmc_mat3x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L48167)
- [`math\linear\glmc_mat3x4_scale`](../../docs/core_catalog/bindings/math.lm2#L48168)
- [`math\linear\glmc_mat3x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L48169)
- [`math\linear\glmc_mat3x4_zero`](../../docs/core_catalog/bindings/math.lm2#L48170)
- [`math\linear\glmc_mat4x2_copy`](../../docs/core_catalog/bindings/math.lm2#L48200)
- [`math\linear\glmc_mat4x2_make`](../../docs/core_catalog/bindings/math.lm2#L48201)
- [`math\linear\glmc_mat4x2_mul`](../../docs/core_catalog/bindings/math.lm2#L48202)
- [`math\linear\glmc_mat4x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L48203)
- [`math\linear\glmc_mat4x2_scale`](../../docs/core_catalog/bindings/math.lm2#L48204)
- [`math\linear\glmc_mat4x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L48205)
- [`math\linear\glmc_mat4x2_zero`](../../docs/core_catalog/bindings/math.lm2#L48206)
- [`math\linear\glmc_mat4x3_copy`](../../docs/core_catalog/bindings/math.lm2#L48207)
- [`math\linear\glmc_mat4x3_make`](../../docs/core_catalog/bindings/math.lm2#L48208)
- [`math\linear\glmc_mat4x3_mul`](../../docs/core_catalog/bindings/math.lm2#L48209)
- [`math\linear\glmc_mat4x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L48210)
- [`math\linear\glmc_mat4x3_scale`](../../docs/core_catalog/bindings/math.lm2#L48211)
- [`math\linear\glmc_mat4x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L48212)
- [`math\linear\glmc_mat4x3_zero`](../../docs/core_catalog/bindings/math.lm2#L48213)
- [`math\linear\glms_mat2x3_`](../../docs/core_catalog/bindings/math.lm2#L48856)
- [`math\linear\glms_mat2x3_make`](../../docs/core_catalog/bindings/math.lm2#L48857)
- [`math\linear\glms_mat2x3_mul`](../../docs/core_catalog/bindings/math.lm2#L48858)
- [`math\linear\glms_mat2x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L48859)
- [`math\linear\glms_mat2x3_scale`](../../docs/core_catalog/bindings/math.lm2#L48860)
- [`math\linear\glms_mat2x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L48861)
- [`math\linear\glms_mat2x3_zero`](../../docs/core_catalog/bindings/math.lm2#L48862)
- [`math\linear\glms_mat2x4_`](../../docs/core_catalog/bindings/math.lm2#L48863)
- [`math\linear\glms_mat2x4_make`](../../docs/core_catalog/bindings/math.lm2#L48864)
- [`math\linear\glms_mat2x4_mul`](../../docs/core_catalog/bindings/math.lm2#L48865)
- [`math\linear\glms_mat2x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L48866)
- [`math\linear\glms_mat2x4_scale`](../../docs/core_catalog/bindings/math.lm2#L48867)
- [`math\linear\glms_mat2x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L48868)
- [`math\linear\glms_mat2x4_zero`](../../docs/core_catalog/bindings/math.lm2#L48869)
- [`math\linear\glms_mat3x2_`](../../docs/core_catalog/bindings/math.lm2#L48889)
- [`math\linear\glms_mat3x2_make`](../../docs/core_catalog/bindings/math.lm2#L48890)
- [`math\linear\glms_mat3x2_mul`](../../docs/core_catalog/bindings/math.lm2#L48891)
- [`math\linear\glms_mat3x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L48892)
- [`math\linear\glms_mat3x2_scale`](../../docs/core_catalog/bindings/math.lm2#L48893)
- [`math\linear\glms_mat3x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L48894)
- [`math\linear\glms_mat3x2_zero`](../../docs/core_catalog/bindings/math.lm2#L48895)
- [`math\linear\glms_mat3x4_`](../../docs/core_catalog/bindings/math.lm2#L48896)
- [`math\linear\glms_mat3x4_make`](../../docs/core_catalog/bindings/math.lm2#L48897)
- [`math\linear\glms_mat3x4_mul`](../../docs/core_catalog/bindings/math.lm2#L48898)
- [`math\linear\glms_mat3x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L48899)
- [`math\linear\glms_mat3x4_scale`](../../docs/core_catalog/bindings/math.lm2#L48900)
- [`math\linear\glms_mat3x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L48901)
- [`math\linear\glms_mat3x4_zero`](../../docs/core_catalog/bindings/math.lm2#L48902)


<a id="family-matrix3"></a>
### Матрицы 3 × 3

| Аргументы | Назначение и использование |
| --- | --- |
| `m`, `mat`, `src`, `m1`, `m2` | Матрицы cglm хранят столбцы: `matCxR` содержит C столбцов по R элементов. При умножении `m1 × m2` число столбцов первой совпадает с числом строк второй. |
| `dest` | Место для результата соответствующего размера. `glms_*` возвращает матрицу-структуру значением; транспонирование без отдельного назначения меняет исходную квадратную матрицу. |
| `v`, `s` | `v` — входной вектор, `s` — скаляр масштаба; `last` дополняет vec3 четвёртым компонентом при умножении на mat4. |
| `count` | Массив матриц и число матриц для пакетной инициализации или последовательного умножения. |
| `col1`, `col2`, `row1`, `row2` | Индексы переставляемых столбцов или строк, начиная с нуля. |
| `r`, `c` | В `rmc` — входные векторы строки и столбца: возвращается скаляр `r × m × c`. |

- [`math\linear\mat3_applesimd`](../../docs/core_catalog/bindings/math.lm2#L49555) — Преобразовать `mat3` в тип Apple SIMD `simd_float3x3`.
- [`math\linear\mat3_copy`](../../docs/core_catalog/bindings/math.lm2#L49556) — Скопировать все компоненты `mat` в `dest`.
- [`math\linear\mat3_det`](../../docs/core_catalog/bindings/math.lm2#L49557)
- [`math\linear\mat3_identity`](../../docs/core_catalog/bindings/math.lm2#L49558)
- [`math\linear\mat3_identity_array`](../../docs/core_catalog/bindings/math.lm2#L49559) — Заполнить массив матриц единичными матрицами.
- [`math\linear\mat3_inv`](../../docs/core_catalog/bindings/math.lm2#L49560) — Обратить `mat3` и записать результат в `dest`.
- [`math\linear\mat3_make`](../../docs/core_catalog/bindings/math.lm2#L49561) — Создать матрицу `mat3` из данных по указателю.
- [`math\linear\mat3_mul`](../../docs/core_catalog/bindings/math.lm2#L49562) — Перемножить `m1` и `m2`, записав результат в `dest`.
- [`math\linear\mat3_mulv`](../../docs/core_catalog/bindings/math.lm2#L49563) — Умножить `mat3` на вектор-столбец `vec3` и записать в вектор `dest`.
- [`math\linear\mat3_print`](../../docs/core_catalog/bindings/math.lm2#L49564)
- [`math\linear\mat3_rmc`](../../docs/core_catalog/bindings/math.lm2#L49566) — Вычислить `R * M * C`, где R — вектор-строка, M — матрица, C — вектор-столбец.
- [`math\linear\mat3_scale`](../../docs/core_catalog/bindings/math.lm2#L49567) — Умножить матрицу на скаляр.
- [`math\linear\mat3_swap_col`](../../docs/core_catalog/bindings/math.lm2#L49568) — Поменять местами два столбца матрицы.
- [`math\linear\mat3_swap_row`](../../docs/core_catalog/bindings/math.lm2#L49569) — Поменять местами две строки матрицы.
- [`math\linear\mat3_textrans`](../../docs/core_catalog/bindings/math.lm2#L49570) — Создать матрицу `mat3` из параметров преобразования текстуры.
- [`math\linear\mat3_trace`](../../docs/core_catalog/bindings/math.lm2#L49571)
- [`math\linear\mat3_transpose`](../../docs/core_catalog/bindings/math.lm2#L49572) — Транспонировать `mat3` на месте.
- [`math\linear\mat3_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L49573) — Транспонировать `mat3` и записать результат в `dest`.
- [`math\linear\mat3_zero`](../../docs/core_catalog/bindings/math.lm2#L49574) — Обнулить указанную матрицу.
- [`math\linear\glmc_mat3_copy`](../../docs/core_catalog/bindings/math.lm2#L48138)
- [`math\linear\glmc_mat3_det`](../../docs/core_catalog/bindings/math.lm2#L48139)
- [`math\linear\glmc_mat3_identity`](../../docs/core_catalog/bindings/math.lm2#L48140)
- [`math\linear\glmc_mat3_identity_array`](../../docs/core_catalog/bindings/math.lm2#L48141)
- [`math\linear\glmc_mat3_inv`](../../docs/core_catalog/bindings/math.lm2#L48142)
- [`math\linear\glmc_mat3_make`](../../docs/core_catalog/bindings/math.lm2#L48143)
- [`math\linear\glmc_mat3_mul`](../../docs/core_catalog/bindings/math.lm2#L48144)
- [`math\linear\glmc_mat3_mulv`](../../docs/core_catalog/bindings/math.lm2#L48145)
- [`math\linear\glmc_mat3_print`](../../docs/core_catalog/bindings/math.lm2#L48146)
- [`math\linear\glmc_mat3_rmc`](../../docs/core_catalog/bindings/math.lm2#L48148)
- [`math\linear\glmc_mat3_scale`](../../docs/core_catalog/bindings/math.lm2#L48149)
- [`math\linear\glmc_mat3_swap_col`](../../docs/core_catalog/bindings/math.lm2#L48150)
- [`math\linear\glmc_mat3_swap_row`](../../docs/core_catalog/bindings/math.lm2#L48151)
- [`math\linear\glmc_mat3_textrans`](../../docs/core_catalog/bindings/math.lm2#L48152)
- [`math\linear\glmc_mat3_trace`](../../docs/core_catalog/bindings/math.lm2#L48153)
- [`math\linear\glmc_mat3_transpose`](../../docs/core_catalog/bindings/math.lm2#L48154)
- [`math\linear\glmc_mat3_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L48155)
- [`math\linear\glmc_mat3_zero`](../../docs/core_catalog/bindings/math.lm2#L48156)
- [`math\linear\glms_mat3_`](../../docs/core_catalog/bindings/math.lm2#L48870)
- [`math\linear\glms_mat3_copy`](../../docs/core_catalog/bindings/math.lm2#L48871)
- [`math\linear\glms_mat3_det`](../../docs/core_catalog/bindings/math.lm2#L48872)
- [`math\linear\glms_mat3_identity`](../../docs/core_catalog/bindings/math.lm2#L48873)
- [`math\linear\glms_mat3_identity_array`](../../docs/core_catalog/bindings/math.lm2#L48874)
- [`math\linear\glms_mat3_inv`](../../docs/core_catalog/bindings/math.lm2#L48875)
- [`math\linear\glms_mat3_make`](../../docs/core_catalog/bindings/math.lm2#L48876)
- [`math\linear\glms_mat3_mul`](../../docs/core_catalog/bindings/math.lm2#L48877)
- [`math\linear\glms_mat3_mulv`](../../docs/core_catalog/bindings/math.lm2#L48878)
- [`math\linear\glms_mat3_print`](../../docs/core_catalog/bindings/math.lm2#L48879)
- [`math\linear\glms_mat3_rmc`](../../docs/core_catalog/bindings/math.lm2#L48881)
- [`math\linear\glms_mat3_scale`](../../docs/core_catalog/bindings/math.lm2#L48882)
- [`math\linear\glms_mat3_swap_col`](../../docs/core_catalog/bindings/math.lm2#L48883)
- [`math\linear\glms_mat3_swap_row`](../../docs/core_catalog/bindings/math.lm2#L48884)
- [`math\linear\glms_mat3_textrans`](../../docs/core_catalog/bindings/math.lm2#L48885)
- [`math\linear\glms_mat3_trace`](../../docs/core_catalog/bindings/math.lm2#L48886)
- [`math\linear\glms_mat3_transpose`](../../docs/core_catalog/bindings/math.lm2#L48887)
- [`math\linear\glms_mat3_zero`](../../docs/core_catalog/bindings/math.lm2#L48888)


<a id="family-matrix4"></a>
### Матрицы 4 × 4

| Аргументы | Назначение и использование |
| --- | --- |
| `m`, `mat`, `src`, `m1`, `m2` | Матрицы cglm хранят столбцы: `matCxR` содержит C столбцов по R элементов. При умножении `m1 × m2` число столбцов первой совпадает с числом строк второй. |
| `dest` | Место для результата соответствующего размера. `glms_*` возвращает матрицу-структуру значением; транспонирование без отдельного назначения меняет исходную квадратную матрицу. |
| `v`, `s`, `last` | `v` — входной вектор, `s` — скаляр масштаба; `last` дополняет vec3 четвёртым компонентом при умножении на mat4. |
| `matrices`, `count`, `len` | Массив матриц и число матриц для пакетной инициализации или последовательного умножения. |
| `col1`, `col2`, `row1`, `row2` | Индексы переставляемых столбцов или строк, начиная с нуля. |
| `r`, `c` | В `rmc` — входные векторы строки и столбца: возвращается скаляр `r × m × c`. |

- [`math\linear\mat4_applesimd`](../../docs/core_catalog/bindings/math.lm2#L49589) — Преобразовать `mat4` в тип Apple SIMD `simd_float4x4`.
- [`math\linear\mat4_copy`](../../docs/core_catalog/bindings/math.lm2#L49590) — Скопировать все компоненты `mat` в `dest`.
- [`math\linear\mat4_det`](../../docs/core_catalog/bindings/math.lm2#L49591)
- [`math\linear\mat4_identity`](../../docs/core_catalog/bindings/math.lm2#L49592)
- [`math\linear\mat4_identity_array`](../../docs/core_catalog/bindings/math.lm2#L49593) — Заполнить массив матриц единичными матрицами.
- [`math\linear\mat4_ins3`](../../docs/core_catalog/bindings/math.lm2#L49594) — Скопировать `mat3` в верхнюю левую часть `mat4`.
- [`math\linear\mat4_inv`](../../docs/core_catalog/bindings/math.lm2#L49595) — Обратить `mat4` и записать результат в `dest`.
- [`math\linear\mat4_inv_fast`](../../docs/core_catalog/bindings/math.lm2#L49596) — Обратить `mat4` и записать результат в `dest`.
- [`math\linear\mat4_make`](../../docs/core_catalog/bindings/math.lm2#L49597) — Создать матрицу `mat4` из данных по указателю.
- [`math\linear\mat4_mul`](../../docs/core_catalog/bindings/math.lm2#L49598) — Перемножить `m1` и `m2`, записав результат в `dest`.
- [`math\linear\mat4_mulN`](../../docs/core_catalog/bindings/math.lm2#L49599) — Перемножить N матриц `mat4` и записать результат в `dest`.
- [`math\linear\mat4_mulv`](../../docs/core_catalog/bindings/math.lm2#L49600) — Умножить `mat4` на вектор-столбец `vec4` и записать в вектор `dest`.
- [`math\linear\mat4_mulv3`](../../docs/core_catalog/bindings/math.lm2#L49601) — Умножить вектор на `mat4`.
- [`math\linear\mat4_pick3`](../../docs/core_catalog/bindings/math.lm2#L49602) — Скопировать верхнюю левую часть `mat4` в `mat3`.
- [`math\linear\mat4_pick3t`](../../docs/core_catalog/bindings/math.lm2#L49603) — Скопировать верхнюю левую часть `mat4` в `mat3` с транспонированием.
- [`math\linear\mat4_print`](../../docs/core_catalog/bindings/math.lm2#L49604)
- [`math\linear\mat4_rmc`](../../docs/core_catalog/bindings/math.lm2#L49606) — Вычислить `R * M * C`, где R — вектор-строка, M — матрица, C — вектор-столбец.
- [`math\linear\mat4_scale`](../../docs/core_catalog/bindings/math.lm2#L49607) — Умножить матрицу на скаляр.
- [`math\linear\mat4_scale_p`](../../docs/core_catalog/bindings/math.lm2#L49608) — Умножить матрицу на скаляр без SIMD-оптимизации.
- [`math\linear\mat4_swap_col`](../../docs/core_catalog/bindings/math.lm2#L49609) — Поменять местами два столбца матрицы.
- [`math\linear\mat4_swap_row`](../../docs/core_catalog/bindings/math.lm2#L49610) — Поменять местами две строки матрицы.
- [`math\linear\mat4_textrans`](../../docs/core_catalog/bindings/math.lm2#L49611) — Создать матрицу `mat4` из параметров преобразования текстуры.
- [`math\linear\mat4_trace`](../../docs/core_catalog/bindings/math.lm2#L49612)
- [`math\linear\mat4_trace3`](../../docs/core_catalog/bindings/math.lm2#L49613) — След вращательной части матрицы.
- [`math\linear\mat4_transpose`](../../docs/core_catalog/bindings/math.lm2#L49614) — Транспонировать `mat4` на месте.
- [`math\linear\mat4_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L49615) — Транспонировать `mat4` и записать результат в `dest`.
- [`math\linear\mat4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L49616) — Скопировать все компоненты `mat` в `dest`.
- [`math\linear\mat4_zero`](../../docs/core_catalog/bindings/math.lm2#L49617) — Обнулить указанную матрицу.
- [`math\linear\pickmatrix`](../../docs/core_catalog/bindings/math.lm2#L49794) — Задать область выбора.
- [`math\linear\glmc_mat4_copy`](../../docs/core_catalog/bindings/math.lm2#L48171)
- [`math\linear\glmc_mat4_det`](../../docs/core_catalog/bindings/math.lm2#L48172)
- [`math\linear\glmc_mat4_identity`](../../docs/core_catalog/bindings/math.lm2#L48173)
- [`math\linear\glmc_mat4_identity_array`](../../docs/core_catalog/bindings/math.lm2#L48174)
- [`math\linear\glmc_mat4_ins3`](../../docs/core_catalog/bindings/math.lm2#L48175)
- [`math\linear\glmc_mat4_inv`](../../docs/core_catalog/bindings/math.lm2#L48176)
- [`math\linear\glmc_mat4_inv_fast`](../../docs/core_catalog/bindings/math.lm2#L48177)
- [`math\linear\glmc_mat4_inv_precise`](../../docs/core_catalog/bindings/math.lm2#L48178)
- [`math\linear\glmc_mat4_make`](../../docs/core_catalog/bindings/math.lm2#L48179)
- [`math\linear\glmc_mat4_mul`](../../docs/core_catalog/bindings/math.lm2#L48180)
- [`math\linear\glmc_mat4_mulN`](../../docs/core_catalog/bindings/math.lm2#L48181)
- [`math\linear\glmc_mat4_mulv`](../../docs/core_catalog/bindings/math.lm2#L48182)
- [`math\linear\glmc_mat4_mulv3`](../../docs/core_catalog/bindings/math.lm2#L48183)
- [`math\linear\glmc_mat4_pick3`](../../docs/core_catalog/bindings/math.lm2#L48184)
- [`math\linear\glmc_mat4_pick3t`](../../docs/core_catalog/bindings/math.lm2#L48185)
- [`math\linear\glmc_mat4_print`](../../docs/core_catalog/bindings/math.lm2#L48186)
- [`math\linear\glmc_mat4_rmc`](../../docs/core_catalog/bindings/math.lm2#L48188)
- [`math\linear\glmc_mat4_scale`](../../docs/core_catalog/bindings/math.lm2#L48189)
- [`math\linear\glmc_mat4_scale_p`](../../docs/core_catalog/bindings/math.lm2#L48190)
- [`math\linear\glmc_mat4_swap_col`](../../docs/core_catalog/bindings/math.lm2#L48191)
- [`math\linear\glmc_mat4_swap_row`](../../docs/core_catalog/bindings/math.lm2#L48192)
- [`math\linear\glmc_mat4_textrans`](../../docs/core_catalog/bindings/math.lm2#L48193)
- [`math\linear\glmc_mat4_trace`](../../docs/core_catalog/bindings/math.lm2#L48194)
- [`math\linear\glmc_mat4_trace3`](../../docs/core_catalog/bindings/math.lm2#L48195)
- [`math\linear\glmc_mat4_transpose`](../../docs/core_catalog/bindings/math.lm2#L48196)
- [`math\linear\glmc_mat4_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L48197)
- [`math\linear\glmc_mat4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L48198)
- [`math\linear\glmc_mat4_zero`](../../docs/core_catalog/bindings/math.lm2#L48199)
- [`math\linear\glmc_pickmatrix`](../../docs/core_catalog/bindings/math.lm2#L48317)
- [`math\linear\glms_mat4_`](../../docs/core_catalog/bindings/math.lm2#L48903)
- [`math\linear\glms_mat4_copy`](../../docs/core_catalog/bindings/math.lm2#L48904)
- [`math\linear\glms_mat4_det`](../../docs/core_catalog/bindings/math.lm2#L48905)
- [`math\linear\glms_mat4_identity`](../../docs/core_catalog/bindings/math.lm2#L48906)
- [`math\linear\glms_mat4_identity_array`](../../docs/core_catalog/bindings/math.lm2#L48907)
- [`math\linear\glms_mat4_ins3`](../../docs/core_catalog/bindings/math.lm2#L48908)
- [`math\linear\glms_mat4_inv`](../../docs/core_catalog/bindings/math.lm2#L48909)
- [`math\linear\glms_mat4_inv_fast`](../../docs/core_catalog/bindings/math.lm2#L48910)
- [`math\linear\glms_mat4_make`](../../docs/core_catalog/bindings/math.lm2#L48911)
- [`math\linear\glms_mat4_mul`](../../docs/core_catalog/bindings/math.lm2#L48912)
- [`math\linear\glms_mat4_mulN`](../../docs/core_catalog/bindings/math.lm2#L48913)
- [`math\linear\glms_mat4_mulv`](../../docs/core_catalog/bindings/math.lm2#L48914)
- [`math\linear\glms_mat4_mulv3`](../../docs/core_catalog/bindings/math.lm2#L48915)
- [`math\linear\glms_mat4_pick3`](../../docs/core_catalog/bindings/math.lm2#L48916)
- [`math\linear\glms_mat4_pick3t`](../../docs/core_catalog/bindings/math.lm2#L48917)
- [`math\linear\glms_mat4_print`](../../docs/core_catalog/bindings/math.lm2#L48918)
- [`math\linear\glms_mat4_rmc`](../../docs/core_catalog/bindings/math.lm2#L48920)
- [`math\linear\glms_mat4_scale`](../../docs/core_catalog/bindings/math.lm2#L48921)
- [`math\linear\glms_mat4_scale_p`](../../docs/core_catalog/bindings/math.lm2#L48922)
- [`math\linear\glms_mat4_swap_col`](../../docs/core_catalog/bindings/math.lm2#L48923)
- [`math\linear\glms_mat4_swap_row`](../../docs/core_catalog/bindings/math.lm2#L48924)
- [`math\linear\glms_mat4_textrans`](../../docs/core_catalog/bindings/math.lm2#L48925)
- [`math\linear\glms_mat4_trace`](../../docs/core_catalog/bindings/math.lm2#L48926)
- [`math\linear\glms_mat4_trace3`](../../docs/core_catalog/bindings/math.lm2#L48927)
- [`math\linear\glms_mat4_transpose`](../../docs/core_catalog/bindings/math.lm2#L48928)
- [`math\linear\glms_mat4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L48929)
- [`math\linear\glms_mat4_zero`](../../docs/core_catalog/bindings/math.lm2#L48930)


[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
